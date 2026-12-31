<?php

use Illuminate\Contracts\Http\Kernel;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

require __DIR__.'/mysql-bootstrap.php';

$input = json_decode(stream_get_contents(STDIN), true, flags: JSON_THROW_ON_ERROR);
// Report only the connection identifier, not credentials or token.
DB::statement('SET SESSION innodb_lock_wait_timeout = 25');
echo 'Connection: '.DB::selectOne('SELECT CONNECTION_ID() AS id')->id."\n";
fflush(STDOUT);

$incoming = Request::create(
    $input['url'],
    $input['method'],
    [],
    [],
    [],
    [
        'HTTP_ACCEPT' => 'application/json',
        'HTTP_AUTHORIZATION' => 'Bearer '.$input['token'],
        'CONTENT_TYPE' => 'application/json',
    ],
    json_encode($input['data'], JSON_THROW_ON_ERROR)
);
$kernel = $app->make(Kernel::class);
$response = $kernel->handle($incoming);
$kernel->terminate($incoming, $response);
echo json_encode([
    'status' => $response->getStatusCode(),
    'body' => json_decode($response->getContent(), true),
], JSON_THROW_ON_ERROR)."\n";
