<?php



// Put your device token here (without spaces):

//$deviceToken = '0f744707bebcf74f9b7c25d48e3358945f6aa01da5ddb387462c7eaf61bbad78';

//$deviceToken = 'bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234';

//$deviceToken = '949399414811a01f204a9548549e1054519026f1f7d1777fadb5270a1c564210';

  
$deviceToken = '4f536e66d9685b25e61aad5068cc83f0c40eb6284593ef222cac51ebf050105b';


// Put your private key's passphrase here:

//$passphrase = 'pushchat';

$passphrase = 'ainetmakoto';



// Put your alert message here:

$message = 'Seven Bingo Push!';



////////////////////////////////////////////////////////////////////////////////



$ctx = stream_context_create();

//stream_context_set_option($ctx, 'ssl', 'local_cert', 'ck.pem');

//stream_context_set_option($ctx, 'ssl', 'passphrase', $passphrase);

//stream_context_set_option($ctx, 'ssl', 'local_cert', 'dev_sevenbingo_cer.pem');

stream_context_set_option($ctx, 'ssl', 'local_cert', 'apns-dev.pem');

//stream_context_set_option($ctx, 'ssl', 'local_cert', 'nj_apns-dev-key-noenc.pem');

//stream_context_set_option($ctx, 'ssl', 'local_cert', 'nj_apns-dev-cert.pem');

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

