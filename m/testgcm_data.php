<?php
require_once "HTTP/Request.php";


$Dvtknticker="七福神のメールでビンゴ！の新着";
$Dvtkntitle="七福神のメールでビンゴ！";

$Dvtknmsg="七福神のメールでビンゴ！からのお知らせです";
//$Dvtknmsg="test";


//$Dvtknticker="test1";
//$Dvtkntitle="test2";

//$Dvtknmsg="test3";

	$Dvtkntitle = mb_convert_encoding($Dvtkntitle, "UTF-8", "auto");
	$Dvtknticker = mb_convert_encoding($Dvtknticker, "UTF-8", "auto");
	$Dvtknmsg = mb_convert_encoding($Dvtknmsg, "UTF-8", "auto");

        $Devtkns = array();
	$msgsize=0;

//$Dvtkn ="APA91bFvwCQ2_OlhXIuwstD2uLeLVDk7zMGDkTEUD9RHwlg6GsVFInSuAlxSpMXJkYPY3I032hi1buUJH4sDH7AvJWPItujEJjqxT4OO7l4y0XALi_Q21PARr7bksAkrwUpW6fjW55c8NIA3cE4H0IW20Zwcgk__Xz26sulkimrXbq-DKxzX8Xw";
//        array_push( $Devtkns, $Dvtkn );

//$Dvtkn ="APA91bGDmGkcyIdTcewL-NcOsUK55qNbg9K9JSOMciIVPGLb144HpSh68K8gE6JgD33wPxVrKAK6gSGGt4uNAhx5IX2Dlu99se0jYIfDjqWdkhU_9UlcwcXu6DKb73xWMg2FG1dP4pOOLyjq9lGVv7-w6LQ9KCzMmw";
//        array_push( $Devtkns, $Dvtkn );

//$Dvtkn ="APA91bHsRLvgsg9StLQGV5IzcXyC-wZRQRJUbdGJ3qoRnzJFz1WvW_aQN3wqykGnIk7klOIsamu9i6M8vRZEd7lUDnLS79fXMTOJx_biX9olsL_3HMrKWPrfr5BjISc8EiAzcGIJZyQWCfnvL5T-BHMnpbsEG10RkpBeWN_3FwkpsamYJ2PiI5k";
//        array_push( $Devtkns, $Dvtkn );

$Dvtkn ="APA91bFISUWu-iZQ5lvJvSZgaAGqjP0VNxscCLyE9Y2iVHqykK98ApWBc8cj5Be00MO2i5DaBodUPbFO6lavf95eK4HtfhDH7a6kHY3ik4SbXb7ivdsC3sBMiHZmw4K6FGLT-h2e9IbmmoSeFyzXsjmNKczDOwk1SVv9VsGfgvdgZtVKe67YonQ";
        array_push( $Devtkns, $Dvtkn );


$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg,$Dvtknticker,$Dvtkntitle);  //一度に1000台まで



//複数の端末の時
function GCMPushs($fp,$registration_ids,$message,$ticker,$title){

//サーバーから送信する場合は、他のアプリで使用しているＡＰＩＫＥＹでＯＫ！
//デバイストークンは、同じ端末でもアプリごとに異なるからだ！
//アプリ側のintent-filter でしっかり仕分けされる仕組みである


	$apikey = "AIzaSyDT4JEK2Ksj25YHkdO61FrhD6W0PdJ5arc"; // API Key

//echo $message;

	$payload = array();
//        $payload["data"] = $this->extracts;
        $payload["data"] = array("message" => $message);

//        $payload["data"] = array("title" => $title,"message" => $message,"ticker" => $ticker);

//        $payload["data"] = array("title" => $title);
//        $payload["data"] = array("message" => $message);
//        $payload["data"] = array("ticker" => $ticker);

        $payload["registration_ids"] = array();
        foreach( $registration_ids as $id )
        {
            array_push( $payload["registration_ids"], $id );
        }

	$payload = json_encode($payload);



echo $payload;



	$rq = new HTTP_Request("https://android.googleapis.com/gcm/send");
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
