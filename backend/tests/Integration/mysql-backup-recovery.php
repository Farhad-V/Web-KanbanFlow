<?php

use App\Models\Task;
use Illuminate\Support\Facades\DB;

require __DIR__.'/mysql-bootstrap.php';

verify($argc === 3 && in_array($argv[1], ['seed', 'advance-source', 'restore-check'], true), 'Expected mode and private state path.');
[, $mode, $file] = $argv;
$expectedSchema = $mode === 'restore-check' ? 'kanbanflow_ci_backup_restored' : 'kanbanflow_ci_backup_source';
verify(DB::connection()->getDatabaseName() === $expectedSchema, 'Unexpected recovery database.');

function databaseSnapshot(): array
{
    $tables = DB::select("SELECT TABLE_NAME AS table_name FROM information_schema.tables WHERE TABLE_SCHEMA = DATABASE() AND TABLE_TYPE = 'BASE TABLE' ORDER BY TABLE_NAME");
    $snapshot = [];
    foreach ($tables as $table) {
        $name = $table->table_name;
        $rows = DB::table($name)->get()->map(function ($row): string {
            $fields = (array) $row;
            ksort($fields);

            return json_encode($fields, JSON_THROW_ON_ERROR);
        })->all();
        sort($rows, SORT_STRING);
        $snapshot[$name] = ['count' => count($rows), 'sha256' => hash('sha256', json_encode($rows, JSON_THROW_ON_ERROR))];
    }

    return $snapshot;
}

function expectStatus(array $result, int $status, string $label): array
{
    verify($result['status'] === $status, "$label: expected HTTP $status, got ".$result['status']);

    return $result['body'];
}

function checkJourneys(array $state): void
{
    $task = $state['task'];
    $tasks = $state['destinationTasksUrl'];
    $detail = "$tasks/$task";
    $owner = $state['ownerToken'];
    $manager = $state['managerToken'];
    $member = $state['memberToken'];
    $outsider = $state['outsiderToken'];

    $data = expectStatus(runRequest($owner, 'GET', $tasks), 200, 'Owner board task list')['data'];
    verify(count($data) === 1 && $data[0]['title'] === 'Recovered assigned task'
        && (int) $data[0]['id'] === $task && (int) $data[0]['position'] === 1
        && (int) $data[0]['assigned_to'] === $state['managerId'], 'Restored task state mismatch.');
    expectStatus(runRequest($manager, 'GET', $detail), 200, 'Manager private task');
    expectStatus(runRequest($member, 'GET', $detail), 403, 'Ordinary member private task denial');
    expectStatus(runRequest($outsider, 'GET', $detail), 403, 'Outsider private task denial');
    expectStatus(runRequest('', 'GET', $detail), 401, 'Anonymous task denial');

    $comments = expectStatus(runRequest($owner, 'GET', "$detail/comments"), 200, 'Owner task comments')['data'];
    verify(count($comments) === 1 && $comments[0]['body'] === 'Synthetic recovery marker', 'Restored comment mismatch.');
    $activities = expectStatus(runRequest($owner, 'GET', "/api/workspaces/{$state['workspaceId']}/activities"), 200, 'Owner activity list')['data'];
    $actions = array_column(array_filter($activities, fn ($row) => (int) $row['subject_id'] === $task), 'action');
    verify(in_array('created', $actions, true) && in_array('moved', $actions, true), 'Restored activity records missing.');
    $notifications = expectStatus(runRequest($manager, 'GET', '/api/notifications'), 200, 'Manager notification list')['data'];
    verify(count($notifications) === 1 && (int) $notifications[0]['data']['task_id'] === $task, 'Restored notification mismatch.');
}

if ($mode === 'seed') {
    verify(DB::table('users')->count() === 0, 'Seed requires an empty disposable source schema.');
    $owner = account('Recovery owner');
    $manager = account('Recovery manager');
    $member = account('Recovery member');
    $outsider = account('Recovery outsider');
    [$workspace, $board, $prefix] = boardFixture($owner, 'Recovery exercise');
    $workspace->members()->attach($manager->id, ['role' => 'manager']);
    $workspace->members()->attach($member->id, ['role' => 'member']);
    $source = columnFixture($board, 'To Do', 1);
    $destination = columnFixture($board, 'In Progress', 2, 1);
    $sourceTasksUrl = "$prefix/{$source->id}/tasks";
    $destinationTasksUrl = "$prefix/{$destination->id}/tasks";
    $ownerToken = $owner->createToken('recovery-only')->plainTextToken;
    $managerToken = $manager->createToken('recovery-only')->plainTextToken;
    $memberToken = $member->createToken('recovery-only')->plainTextToken;
    $outsiderToken = $outsider->createToken('recovery-only')->plainTextToken;

    $result = expectStatus(runRequest($ownerToken, 'POST', $sourceTasksUrl, [
        'title' => 'Recovered assigned task', 'priority' => 'high', 'assigned_to' => $manager->id,
    ]), 201, 'Create recovery fixture task');
    $task = (int) $result['data']['id'];
    expectStatus(runRequest($ownerToken, 'PATCH', "$sourceTasksUrl/$task/move", [
        'column_id' => $destination->id, 'position' => 1,
    ]), 200, 'Move recovery fixture task');
    expectStatus(runRequest($managerToken, 'POST', "$destinationTasksUrl/$task/comments", [
        'body' => 'Synthetic recovery marker',
    ]), 201, 'Create recovery fixture comment');

    $state = [
        'ownerToken' => $ownerToken,
        'managerToken' => $managerToken,
        'memberToken' => $memberToken,
        'outsiderToken' => $outsiderToken,
        'workspaceId' => $workspace->id,
        'managerId' => $manager->id,
        'task' => $task,
        'sourceTasksUrl' => $sourceTasksUrl,
        'destinationTasksUrl' => $destinationTasksUrl,
    ];
    checkJourneys($state);
    $state['snapshot'] = databaseSnapshot();
    // Only the disposable runner may read this state. Do not retain it as an artifact.
    umask(0077);
    verify(file_put_contents($file, json_encode($state, JSON_THROW_ON_ERROR), LOCK_EX) !== false, 'Could not write private fixture state.');
    verify(chmod($file, 0600), 'Could not protect fixture state.');
    echo 'PASS: source application journeys; captured row counts and canonical digests for '.count($state['snapshot'])." tables.\n";
    exit;
}

$state = json_decode(file_get_contents($file), true, flags: JSON_THROW_ON_ERROR);
if ($mode === 'advance-source') {
    expectStatus(runRequest($state['ownerToken'], 'POST', $state['sourceTasksUrl'], [
        'title' => 'Post-backup change', 'priority' => 'medium',
    ]), 201, 'Advance live synthetic source after dump');
    echo "PASS: synthetic source has a newer change outside the recorded recovery point.\n";
    exit;
}

// Compare the entire restored relational dataset BEFORE requests update token metadata.
verify(databaseSnapshot() === $state['snapshot'], 'Restored table counts or canonical row digests differ from the captured recovery point.');
verify(! Task::query()->where('title', 'Post-backup change')->exists(), 'Restore included data committed after the backup.');
echo 'PASS: '.count($state['snapshot'])." tables match the captured recovery point exactly.\n";
checkJourneys($state);

$owner = $state['ownerToken'];
$destination = $state['destinationTasksUrl'];
$task = $state['task'];
expectStatus(runRequest($owner, 'POST', $destination, ['title' => 'WIP overflow', 'priority' => 'medium']), 422, 'Restored WIP rejection');
verify(! Task::query()->where('title', 'WIP overflow')->exists(), 'WIP rejection persisted a task.');
expectStatus(runRequest($owner, 'PATCH', "$destination/$task", ['title' => 'Post-restore edit']), 200, 'Restored authorized mutation');
verify(Task::query()->findOrFail($task)->title === 'Post-restore edit', 'Post-restore edit was not persisted.');
echo "PASS: restored authenticated task/comment/activity/notification journeys, private access denials, WIP rejection and successful persisted edit.\n";
