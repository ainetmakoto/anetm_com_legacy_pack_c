<?php

echo "No .2 <br />";

// Put your device token here (without spaces):
//$deviceToken = 'd6e00f775a60523eb1dbd97e7fef88ea8283d87e4000e910456e1f57b870774e'; //#4
$deviceToken = 'bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234'; //#4


// Put your private key's passphrase here:
$passphrase = 'nishitele';

// Put your alert message here:
$message = 'haro-';

////////////////////////////////////////////////////////////////////////////////

$ctx = stream_context_create();
//stream_context_set_option($ctx, 'ssl', 'local_cert', 'ck.pem');

stream_context_set_option($ctx, 'ssl', 'cert', 'nj_apns-dev.pem');  //まずはPush 通知から試してみっか！
stream_context_set_option($ctx, 'ssl', 'key', 'nj_apns-dev-key-noenc.pem');  //まずはPush 通知から試してみっか！
stream_context_set_option($ctx, 'ssl', 'passphrase', $passphrase);

// Open a connection to the APNS server
$fp = stream_socket_client(
    'ssl://gateway.sandbox.push.apple.com:2195', $err,
    $errstr, 60, STREAM_CLIENT_CONNECT|STREAM_CLIENT_PERSISTENT, $ctx);

if (!$fp)
    exit("Failed to connect: $err $errstr" . PHP_EOL);

echo 'Connected to APNS' . PHP_EOL;

// Create the payload body
$body['aps'] = array(
    'alert' => $message,
    'sound' => 'default',
    'content-available' => 1 
    );  

// Encode the payload as JSON
$payload = json_encode($body);

// Build the binary notification
$msg = chr(0) . pack('n', 32) . pack('H*', $deviceToken) . pack('n', strlen($payload)) . $payload;
    
// Send it to the server
$result = fwrite($fp, $msg, strlen($msg));
    
if (!$result)
    echo 'Message not delivered' . PHP_EOL;
else
    echo 'Message successfully delivered' . PHP_EOL;

// Close the connection to the server
fclose($fp);


?>