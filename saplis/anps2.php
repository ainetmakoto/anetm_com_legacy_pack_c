<?php

/*
curl -d '{"aps":{"alert":"hi","sound":"default"}}' \ 
--cert <your-certificate.pem>:<certificate-password> \ 
-H "apns-topic: <your-app-bundle-id>" \ 
--http2  \ 
https://api.development.Push.Apple.com/3/device/<device-token>
*/


// Put your device token here (without spaces):

//$deviceToken = '0f744707bebcf74f9b7c25d48e3358945f6aa01da5ddb387462c7eaf61bbad78';

//$deviceToken = 'bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234';

//$deviceToken = '949399414811a01f204a9548549e1054519026f1f7d1777fadb5270a1c564210';

  
//$deviceToken = '4f536e66d9685b25e61aad5068cc83f0c40eb6284593ef222cac51ebf050105b';

//$deviceToken = '87a419986b3d5a97767e4350a8264a8d937cdc41ad0f2763973daf9c42395dd2';

//$deviceToken = 'd0c1b31986461cc21e531dbbc4ac55df7bceee07f405ae1ae2caa9cfbecc93e7'; //BYEBYE APP makorin iphone7 Plus

$deviceToken = 'a4b8b7b10375e59a5366890b16ab874d42cdda78a982e8d8d15bcc7b0e1d2225'; //BYEBYE APP makorin iphone12


$deviceToken = 'c19c68ef1d103b069f080a48e13bc1cc4cb9ae22fcfa0c30814414ddc5180e99'; //BYEBYE APP makorin iphone12


//$deviceToken = '40d3e5d1bc9d7a2c7d1e60925b1d4351dc36a614ce14ceb851f0d366c614f921'; //SAPLIS APP makorin iphone12


$deviceToken = '19ef13e6645af3050a243bec3a9954f23b9a4bfc5e7f55252fe64a7767fe28a1'; //Chisan-NET APP makorin iphone12



// Put your private key's passphrase here:

//$passphrase = 'pushchat';

//$passphrase = 'ainetmakoto';

$passphrase = 'chisannet2021';


// Put your alert message here:

//$message = '唐津くんち！曳山ナビ！ お知らせ!';

//$message = 'YamaNaviPush!';

//$message = 'BYE BYE Push!';
$message = '新しいお知らせが届きました';
$message = '新しいお知らせが届きました';

$message = 'new 2021';

////////////////////////////////////////////////////////////////////////////////
if (!defined('CURL_HTTP_VERSION_2_0')) {
    define('CURL_HTTP_VERSION_2_0', CURL_HTTP_VERSION_1_1 + 1);
}


if(defined('CURL_HTTP_VERSION_2_0')){
//if(defined('CURL_HTTP_VERSION_2TLS')){


echo "CURL_HTTP_VERSION_2_0 \n";

    $device_token   = $deviceToken; //'...';
//    $pem_file       = 'apns-dev.pem'; //'path to your pem file';

//製品版 20211019
//    $pem_file       = 'distdev_chisannet_apns-dist.pem'; //'path to your pem file';
//開発版 20211019
    $pem_file       = 'dev2_chisannet_apns-dist.pem'; //'path to your pem file';


//    $pem_secret     = $passphrase; //'your pem secret';
//    $apns_topic     = 'your apns topic. Can be your app bundle ID';
//    $apns_topic     = 'jp.co.chisannet.chisannetapp';
    $apns_topic     = 'com.chisannet.app2';
// "content_available" : true
// "content-available" = 1


//    $sample_alert = '{"aps":{"alert":"'.$message.'","sound":"default"}}';
//    $sample_alert = '{"aps":{"alert":"'.$message.'","sound":"default","content-available" : 1}}';
//    $sample_alert = '{"aps":{"alert":"'.$message.'","sound":"default", "badge":1}}';
    $sample_alert = '{"aps":{"alert":"'.$message.'","sound":"default", "badge":1,"content-available" : 1}}';
//    $url = "https://api.development.Push.Apple.com/3/device/$device_token";

//    $url = "ssl://gateway.sandbox.push.apple.com:2195";
//    $url = "https://gateway.sandbox.push.apple.com:2195";
//$url = "https://api.push.apple.com/3/device/$device_token";


//製品版 20211019
//$url = "https://api.push.apple.com/3/device/$device_token";
//開発版 20211019
$url = "https://api.sandbox.push.apple.com/3/device/$deviceToken";

    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_POSTFIELDS, $sample_alert);
    curl_setopt($ch, CURLOPT_HTTP_VERSION, CURL_HTTP_VERSION_2_0);
//    curl_setopt($ch, CURLOPT_HTTP_VERSION, CURL_HTTP_VERSION_2TLS);
    curl_setopt($ch, CURLOPT_HTTPHEADER, array("apns-topic: $apns_topic"));
    curl_setopt($ch, CURLOPT_SSLCERT, $pem_file);
//    curl_setopt($ch, CURLOPT_SSLCERTPASSWD, $pem_secret);
    $response = curl_exec($ch);
    $httpcode = curl_getinfo($ch, CURLINFO_HTTP_CODE);

    //On successful response you should get true in the response and a status code of 200
    //A list of responses and status codes is available at 
    //https://developer.Apple.com/library/ios/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/Chapters/TheNotificationPayload.html#//Apple_ref/doc/uid/TP40008194-CH107-SW1

    var_dump($response);
    var_dump($httpcode);

}

echo "OK \n";


?>

