<?php

use App\Models\Board;
use App\Models\Column;
use App\Models\Project;
use App\Models\Task;
use App\Models\User;
use App\Models\Workspace;
use Illuminate\Contracts\Console\Kernel;
use Illuminate\Support\Facades\DB;
use Symfony\Component\Process\Process;

require_once __DIR__.'/../../vendor/autoload.php';

$app = require __DIR__.'/../../bootstrap/app.php';
$app->make(Kernel::class)->bootstrap();

// Deliberately fail closed: this harness must never target a real installation.
$allowedDatabases = ['kanbanflow_ci_concurrency', 'kanbanflow_ci_backup_source', 'kanbanflow_ci_backup_restored'];
if (! $app->environment('testing')
    || config('database.default') !== 'mysql'
    || config('database.connections.mysql.host') !== '127.0.0.1'
    || ! in_array(config('database.connections.mysql.database'), $allowedDatabases, true)
    || (string) config('database.connections.mysql.url') !== '') {
    throw new RuntimeException('Run only against the dedicated local MySQL test schemas in the isolated CI workflow.');
}

function verify(bool $condition, string $message): void
{
    if (! $condition) {
        throw new RuntimeException($message);
    }
}

function worker(string $token, string $method, string $url, array $data = []): Process
{
    $process = new Process([PHP_BINARY, __DIR__.'/mysql-request.php']);
    $process->setInput(json_encode(compact('token', 'method', 'url', 'data'), JSON_THROW_ON_ERROR));
    $process->setTimeout(45);

    return $process;
}

function output(Process $process): array
{
    $process->wait();
    verify($process->isSuccessful(), 'Isolated request process failed: '.$process->getErrorOutput());
    $lines = explode("\n", trim($process->getOutput()));
    verify(count($lines) === 2 && str_starts_with($lines[0], 'Connection: '), 'Unexpected worker output.');

    return json_decode($lines[1], true, flags: JSON_THROW_ON_ERROR);
}

function runRequest(string $token, string $method, string $url, array $data = []): array
{
    $process = worker($token, $method, $url, $data);
    $process->start();

    return output($process);
}

function account(string $label): User
{
    return User::factory()->create([
        'name' => $label,
        'email' => strtolower(str_replace(' ', '-', $label)).'@example.test',
    ]);
}

function boardFixture(User $owner, string $label): array
{
    $workspace = Workspace::factory()->create([
        'owner_id' => $owner->id, 'name' => $label, 'visibility' => 'private',
    ]);
    $workspace->members()->attach($owner->id, ['role' => 'owner']);
    $project = Project::factory()->create([
        'workspace_id' => $workspace->id, 'created_by' => $owner->id, 'status' => 'active',
    ]);
    $board = Board::factory()->create([
        'project_id' => $project->id, 'created_by' => $owner->id, 'visibility' => 'private', 'position' => 1,
    ]);
    $prefix = "/api/workspaces/{$workspace->id}/projects/{$project->id}/boards/{$board->id}/columns";

    return [$workspace, $board, $prefix];
}

function columnFixture(Board $board, string $label, int $position, ?int $wip = null): Column
{
    return Column::factory()->create([
        'board_id' => $board->id, 'name' => $label, 'position' => $position, 'wip_limit' => $wip,
    ]);
}

function taskFixture(User $owner, Column $column, string $title, int $position): Task
{
    return Task::factory()->create([
        'created_by' => $owner->id, 'column_id' => $column->id, 'title' => $title, 'position' => $position,
    ]);
}

function orderedTasks(Column $column): array
{
    $rows = $column->tasks()->orderBy('position')->get(['id', 'title', 'position', 'completed_at']);
    verify($rows->pluck('position')->all() === range(1, max(1, $rows->count())) || $rows->isEmpty(),
        'Task positions were not contiguous and unique in column '.$column->id);

    return $rows->pluck('title')->all();
}
