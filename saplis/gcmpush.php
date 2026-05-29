<?php
require_once "HTTP/Request.php";

//$Dvtknmsg = 'Saplisテスト中!Do you read?';
$Dvtknmsg = 'Saplis!Do you read?';
//$Devtkns = 'APA91bH-vZXRBdewMlhxwm8AMCNSHqgYkmUh23ac06YNX_vVWpA64wR63-oS8wWJwcUxoO4KwSLCZKPOmASL69u1gfPTa4rkKiVjafS8tZWpqFNvjgfCnPybhulN3zNvYvH0l9vNHj_x';
//$Devtkns = 'APA91bGPxVqa-Fc6hk6XlNSTvKGARHR5q1LBPZMJNyMojC3Aiy86lOfIKG1fU7M-_-d6LaDifQuy7co0UDnp2zuSfE4xz74jaj258Oixry1_oRJ1Mkz41Cb9UCTFbwFtPM_EaGlVwRad';
$Devtkns = 'dxvJND_inVo:APA91bEbIEmRNV08YbSJ3GwutN81DTQrI_RfJm3I7MhJLSN31eZg3HufdVVl8puD5q_XtX0JGoonQCsIOtvVkb3ti-CgDh-vNc4hVqcif_6Fa0Xz6HUEafSvTgUB78ntx6AY0JAqKMCq';



$Dvtknmsg = mb_convert_encoding($Dvtknmsg, "UTF-8", "auto");

//$flg=GCMPushs($fp,$Devtkns,$message,"","");  //一度に1000台まで
$flg=GCMPush($fp,$Devtkns,$message,"","");  //

function GCMPushConnect(){



	// Put your alert message here:

	$message = $Dvtknmsg; //'Seven Bingo Push!';






	echo 'Connected to APNS' . PHP_EOL;


	return $fp;

}



//複数の端末の時
function GCMPushs($fp,$registration_ids,$message,$ticker,$title){

//サーバーから送信する場合は、他のアプリで使用しているＡＰＩＫＥＹでＯＫ！
//デバイストークンは、同じ端末でもアプリごとに異なるからだ！
//アプリ側のintent-filter でしっかり仕分けされる仕組みである

                   
//	$apikey = "AIzaSyCCkt7LywuAUY3mZTDv0QSCLtibMkWMeYg"; // API Key
	$apikey = "AAAAYemXaVo:APA91bEORVid3a6PsHy9nymoFHU9eFhk4RmED0PMknmRP-apbRFN6VuXYKrkW0RAMc59HzQHbmbTwYbSwqh0ydIAolsiQrhv0zOuzysIvcv8QL3U2yxL9P8RDvCRO-H17T9mIomPCP73"; // API Key


	//データサイズを加算します。


	$payload = array();
        $payload["data"] = array("message" => $message);


        $payload["registration_ids"] = array();
        foreach( $registration_ids as $id )
        {
            array_push( $payload["registration_ids"], $id );
        }

	$payload = json_encode($payload);



//	$rq = new HTTP_Request("https://android.googleapis.com/gcm/send");
	$rq = new HTTP_Request("https://fcm.googleapis.com/fcm/send");
	$rq->setMethod(HTTP_REQUEST_METHOD_POST);
	//$rq->addHeader("Content-Type", "application/x-www-form-urlencoded;charset=UTF-8");
	$rq->addHeader("Content-Type", "application/json");
	$rq->addHeader("Authorization", "key=".$apikey);

	$rq->addRawPostData($payload); //一台の端末の時

 
	if (!PEAR::isError($rq->sendRequest())) {
		print "\n" . $rq->getResponseBody();
		return 1;
	} else {
		print "\nError has occurred";
		return 0;
	}

}


/////////////////////////////////////////////////////
//一台の端末の時
function GCMPush($fp,$deviceToken,$message,$ticker,$title){


//サーバーから送信する場合は、他のアプリで使用しているＡＰＩＫＥＹでＯＫ！
//デバイストークンは、同じ端末でもアプリごとに異なるからだ！
//アプリ側のintent-filter でしっかり仕分けされる仕組みである


//	$apikey = "AIzaSyCCkt7LywuAUY3mZTDv0QSCLtibMkWMeYg"; // API Key
	$apikey = "AAAAYemXaVo:APA91bEORVid3a6PsHy9nymoFHU9eFhk4RmED0PMknmRP-apbRFN6VuXYKrkW0RAMc59HzQHbmbTwYbSwqh0ydIAolsiQrhv0zOuzysIvcv8QL3U2yxL9P8RDvCRO-H17T9mIomPCP73"; // API Key


	//データサイズを加算します。
	$GLOBALS['msgsize'] = $GLOBALS['msgsize'] + strlen($message);


//	$rq = new HTTP_Request("https://android.googleapis.com/gcm/send");
	$rq = new HTTP_Request("https://fcm.googleapis.com/fcm/send");
	$rq->setMethod(HTTP_REQUEST_METHOD_POST);
	//$rq->addHeader("Content-Type", "application/x-www-form-urlencoded;charset=UTF-8");
	$rq->addHeader("Content-Type", "application/x-www-form-urlencoded;charset=SJIS");
	$rq->addHeader("Authorization", "key=".$apikey);

	$rq->addPostData("registration_id", $deviceToken); //一台の端末の時

	$rq->addPostData("collapse_key", "1");
	$rq->addPostData("data.message", $message);
 
	if (!PEAR::isError($rq->sendRequest())) {
		print "\n" . $rq->getResponseBody();
		return 1;
	} else {
		print "\nError has occurred";
		return 0;
	}

}

// UTF-8文字列をUnicodeエスケープする。ただし英数字と記号はエスケープしない。
function unicode_decode($str) {
  return preg_replace_callback("/((?:[^\x09\x0A\x0D\x20-\x7E]{3})+)/", "decode_callback", $str);
}

function decode_callback($matches) {
  $char = mb_convert_encoding($matches[1], "UTF-16", "UTF-8");
  $escaped = "";
  for ($i = 0, $l = strlen($char); $i < $l; $i += 2) {
    $escaped .=  "\u" . sprintf("%02x%02x", ord($char[$i]), ord($char[$i+1]));
  }
  return $escaped;
}

// Unicodeエスケープされた文字列をUTF-8文字列に戻す
function unicode_encode($str) {
  return preg_replace_callback("/\\\\u([0-9a-zA-Z]{4})/", "encode_callback", $str);
}

function encode_callback($matches) {
  $char = mb_convert_encoding(pack("H*", $matches[1]), "UTF-8", "UTF-16");
  return $char;
}




?>
