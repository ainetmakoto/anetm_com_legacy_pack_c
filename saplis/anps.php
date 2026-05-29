<?php

// Put your device token here (without spaces):
//$deviceToken = '0f744707bebcf74f9b7c25d48e3358945f6aa01da5ddb387462c7eaf61bbad78';
//$deviceToken = 'bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234';
//$deviceToken = '949399414811a01f204a9548549e1054519026f1f7d1777fadb5270a1c564210';
//$deviceToken = '4f536e66d9685b25e61aad5068cc83f0c40eb6284593ef222cac51ebf050105b';

//nakashima
//$deviceToken = '3760be3d52ea4f1a539922fd01fc0ffe3332663c4bdfcc4b4629bf85bb96665d';

//tsurumaru iphone7Plus
//$deviceToken = '210ccac9add641cb17054348530434f30155dfcd7b96468476623ebbc30529da';
//tsurumaru iphone6Plus
$deviceToken = '0498070658722fc96eefadb14e1a6e0bd82aec888d37f259881d61034e3d8c5f';


//iPhone5C Y (ainetmakoto)20160710
//$deviceToken = '7a321a7a51a37285aa42995ba0cfae0a94afe197609c55d64b7bc1a99254df94';  //開発版のアプリ

// Put your private key's passphrase here:
//$passphrase = 'pushchat';
//$passphrase = '1234';
$passphrase = '1234satellite';

// Put your alert message here:
$message = 'Saplisテスト中!Do you read?';

////////////////////////////////////////////////////////////////////////////////

$ctx = stream_context_create();

//stream_context_set_option($ctx, 'ssl', 'local_cert', 'apns-dev.pem');
//stream_context_set_option($ctx, 'ssl', 'local_cert', 'apns/apns-dist.pem');

stream_context_set_option($ctx, 'ssl', 'local_cert', 'saplis_apns-dist.pem');  //AdHoc または 製品版のアプリの場合
//stream_context_set_option($ctx, 'ssl', 'local_cert', 'saplis_apns-dev.pem');  //開発版のアプリの場合

stream_context_set_option($ctx, 'ssl', 'passphrase', $passphrase);

 //開発版のアプリの場合
// Open a connection to the APNS server
//$fp = stream_socket_client(
//	'ssl://gateway.sandbox.push.apple.com:2195', $err,
//	$errstr, 60, STREAM_CLIENT_CONNECT|STREAM_CLIENT_PERSISTENT, $ctx);

//AdHoc または 製品版のアプリの場合
$fp = stream_socket_client(
	'ssl://gateway.push.apple.com:2195', $err,
	$errstr, 60, STREAM_CLIENT_CONNECT|STREAM_CLIENT_PERSISTENT, $ctx);


if (!$fp)
	exit("Failed to connect: $err $errstr" . PHP_EOL);

echo 'Connected to APNS' . PHP_EOL;

// Create the payload body
$body['aps'] = array(
	'alert' => $message,
	'sound' => 'default'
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

