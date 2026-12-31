<?php

use App\Models\ActivityLog;
use App\Models\Column;
use Illuminate\Support\Facades\DB;
use Symfony\Component\Process\Process;

require __DIR__.'/mysql-bootstrap.php';

verify(DB::connection()->getDatabaseName() === 'kanbanflow_ci_concurrency', 'Wrong concurrency schema.');
verify(DB::table('users')->count() === 0, 'Concurrency test expects an initially empty disposable schema.');

$owner = account('Contention owner');
$tokens = [$owner->createToken('worker-one')->plainTextToken, $owner->createToken('worker-two')->plainTextToken];
echo 'MySQL '.DB::selectOne('SELECT VERSION() AS version')->version."\n";

/**
 * Establish genuine contention: an independent connection holds the common row
 * until MySQL confirms both request sessions are blocked. No arbitrary sleeps or
 * simulated responses establish the result. A bounded deadline fails the test.
 */
function compete(Column $commonColumn, Process $one, Process $two, string $label): array
{
    DB::beginTransaction();
    try {
        DB::table('columns')->where('id', $commonColumn->id)->lockForUpdate()->first();
        $one->start();
        $two->start();
        $deadline = microtime(true) + 15;
        $waiting = 0;
        while (microtime(true) < $deadline) {
            $ids = [];
            foreach ([$one, $two] as $process) {
                if (preg_match('/^Connection: (\d+)/', $process->getOutput(), $matches)) {
                    $ids[] = (int) $matches[1];
                }
            }
            if (count($ids) === 2) {
                $waiting = (int) DB::selectOne(
                    'SELECT COUNT(DISTINCT w.REQUESTING_THREAD_ID) AS waiting '
                    .'FROM performance_schema.data_lock_waits w '
                    .'JOIN performance_schema.threads t ON t.THREAD_ID = w.REQUESTING_THREAD_ID '
                    .'WHERE t.PROCESSLIST_ID IN (?, ?)',
                    $ids
                )->waiting;
                if ($waiting === 2) {
                    break;
                }
            }
            if (! $one->isRunning() || ! $two->isRunning()) {
                break;
            }
            usleep(50_000);
        }
        verify($waiting === 2, "$label: did not observe two real MySQL lock waiters.");
    } finally {
        DB::rollBack();
    }

    $responses = [output($one), output($two)];
    echo "$label: observed 2 lock waiters; HTTP statuses ".implode(', ', array_column($responses, 'status'))."\n";

    return $responses;
}

function statuses(array $responses, array $expected): void
{
    $actual = array_column($responses, 'status');
    sort($actual);
    sort($expected);
    verify($actual === $expected, 'Unexpected competing responses: '.json_encode($actual));
    foreach ($responses as $response) {
        if ($response['status'] === 422) {
            verify(isset($response['body']['errors']['column_id']), 'Rejected operation did not report WIP validation.');
        }
    }
}

function checkActiveCount(Column $column, int $expected): void
{
    verify($column->tasks()->whereNull('completed_at')->count() === $expected, 'Unexpected active WIP count.');
    orderedTasks($column);
}

function assertLogCount(int $workspaceId, string $action, int $expected): void
{
    verify(ActivityLog::query()->where('workspace_id', $workspaceId)->where('action', $action)->count() === $expected,
        'Committed activity count did not match accepted operations.');
}

[$workspace, $board, $url] = boardFixture($owner, 'Two creates');
$target = columnFixture($board, 'Target', 1, 1);
$endpoint = "$url/{$target->id}/tasks";
$responses = compete($target,
    worker($tokens[0], 'POST', $endpoint, ['title' => 'Create A', 'priority' => 'medium']),
    worker($tokens[1], 'POST', $endpoint, ['title' => 'Create B', 'priority' => 'medium']), 'WIP: create/create');
statuses($responses, [201, 422]);
checkActiveCount($target, 1);
assertLogCount($workspace->id, 'created', 1);

[$workspace, $board, $url] = boardFixture($owner, 'Two moves');
$sourceA = columnFixture($board, 'Source A', 1);
$sourceB = columnFixture($board, 'Source B', 2);
$target = columnFixture($board, 'Target', 3, 1);
$a = taskFixture($owner, $sourceA, 'Move A', 1);
$b = taskFixture($owner, $sourceB, 'Move B', 1);
$responses = compete($target,
    worker($tokens[0], 'PATCH', "$url/{$sourceA->id}/tasks/{$a->id}/move", ['column_id' => $target->id, 'position' => 1]),
    worker($tokens[1], 'PATCH', "$url/{$sourceB->id}/tasks/{$b->id}/move", ['column_id' => $target->id, 'position' => 1]),
    'WIP: move/move');
statuses($responses, [200, 422]);
checkActiveCount($target, 1);
verify((int) $a->fresh()->column_id === ($responses[0]['status'] === 200 ? $target->id : $sourceA->id), 'Move A persistence mismatch.');
verify((int) $b->fresh()->column_id === ($responses[1]['status'] === 200 ? $target->id : $sourceB->id), 'Move B persistence mismatch.');
verify(count(orderedTasks($sourceA)) + count(orderedTasks($sourceB)) === 1, 'Rejected task was lost.');
assertLogCount($workspace->id, 'moved', 1);

[$workspace, $board, $url] = boardFixture($owner, 'Move and create');
$source = columnFixture($board, 'Source', 1);
$target = columnFixture($board, 'Target', 2, 1);
$moving = taskFixture($owner, $source, 'Moving task', 1);
$responses = compete($target,
    worker($tokens[0], 'PATCH', "$url/{$source->id}/tasks/{$moving->id}/move", ['column_id' => $target->id, 'position' => 1]),
    worker($tokens[1], 'POST', "$url/{$target->id}/tasks", ['title' => 'Competing create', 'priority' => 'medium']),
    'WIP: move/create');
verify(array_column($responses, 'status') === [200, 422] || array_column($responses, 'status') === [422, 201], 'Move/create did not resolve with one success and one WIP rejection.');
statuses($responses, $responses[0]['status'] === 200 ? [200, 422] : [201, 422]);
checkActiveCount($target, 1);
verify((int) $moving->fresh()->column_id === ($responses[0]['status'] === 200 ? $target->id : $source->id), 'Rejected move changed persisted location.');
orderedTasks($source);
assertLogCount($workspace->id, 'moved', $responses[0]['status'] === 200 ? 1 : 0);
assertLogCount($workspace->id, 'created', $responses[1]['status'] === 201 ? 1 : 0);

[$workspace, $board, $url] = boardFixture($owner, 'Position allocation');
$target = columnFixture($board, 'Target', 1);
taskFixture($owner, $target, 'Existing', 1);
$endpoint = "$url/{$target->id}/tasks";
$responses = compete($target,
    worker($tokens[0], 'POST', $endpoint, ['title' => 'Create A', 'priority' => 'medium']),
    worker($tokens[1], 'POST', $endpoint, ['title' => 'Create B', 'priority' => 'medium']), 'Position: create/create');
statuses($responses, [201, 201]);
$ordered = orderedTasks($target);
verify($ordered === ['Existing', 'Create A', 'Create B'] || $ordered === ['Existing', 'Create B', 'Create A'], 'Concurrent appends lost a task or reordered existing data.');
assertLogCount($workspace->id, 'created', 2);

[$workspace, $board, $url] = boardFixture($owner, 'Two reorders');
$target = columnFixture($board, 'Same', 1, 3);
$a = taskFixture($owner, $target, 'A', 1);
$b = taskFixture($owner, $target, 'B', 2);
taskFixture($owner, $target, 'C', 3);
$responses = compete($target,
    worker($tokens[0], 'PATCH', "$url/{$target->id}/tasks/{$a->id}/move", ['column_id' => $target->id, 'position' => 2]),
    worker($tokens[1], 'PATCH', "$url/{$target->id}/tasks/{$b->id}/move", ['column_id' => $target->id, 'position' => 3]),
    'Position: reorder/reorder at full WIP');
statuses($responses, [200, 200]);
$ordered = orderedTasks($target);
verify($ordered === ['A', 'C', 'B'] || $ordered === ['C', 'A', 'B'], 'Reordering outcome does not match either serial schedule.');
checkActiveCount($target, 3);
assertLogCount($workspace->id, 'moved', 2);

[$workspace, $board, $url] = boardFixture($owner, 'Reorder and append');
$target = columnFixture($board, 'Same', 1, 3);
$a = taskFixture($owner, $target, 'A', 1);
taskFixture($owner, $target, 'B', 2);
$responses = compete($target,
    worker($tokens[0], 'PATCH', "$url/{$target->id}/tasks/{$a->id}/move", ['column_id' => $target->id, 'position' => 2]),
    worker($tokens[1], 'POST', "$url/{$target->id}/tasks", ['title' => 'C', 'priority' => 'medium']), 'Position: reorder/create');
statuses($responses, [200, 201]);
verify(orderedTasks($target) === ['B', 'A', 'C'], 'Reorder/append lost a task or position.');
checkActiveCount($target, 3);
assertLogCount($workspace->id, 'created', 1);
assertLogCount($workspace->id, 'moved', 1);

echo "PASS: six competing request schedules maintained persisted ordering, WIP and rejection/commit invariants.\n";
