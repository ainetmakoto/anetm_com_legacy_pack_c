<?php
//sc=chk_logindata
//ログイン時のデータ

require_once "HTTP/Request.php";

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6050.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6066.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM7011.php");

/////////////



//試験
/*
//$Dvtknticker="七福神のメールでビンゴ！の新着";
//$Dvtkntitle="七福神のメールでビンゴ！";

$Dvtknmsg="七福神のメールでビンゴ！からのお知らせです";
//$Dvtknmsg="test";

	//$Dvtkntitle = mb_convert_encoding($Dvtkntitle, "UTF-8", "auto");
	//$Dvtknticker = mb_convert_encoding($Dvtknticker, "UTF-8", "auto");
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


//$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg,$Dvtknticker,$Dvtkntitle);  //一度に1000台まで
$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg);  //一度に1000台まで

exit;
*/
//試験




	$msgsize=0;

	//$Devtkns='';
	$Devtknscnt=0;

        $Devtkns = array();

	$PistrKENSAK=" DVTKNTYPE = '2'";  //Android
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	SQL_CHK_RGM7011_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	$sthu = $sth;
	if ($intRet == 0){
	}else{

		//$fp=ApnsPushConnect();


		while($ref = mysql_fetch_array($sthu)) {
		       	$Dvtkn = $ref['DVTKN'];
		       	$Dvtkntype = $ref['DVTKNTYPE'];
		       	$Dvtknmsg = $ref['DVTKNMSG'];



			//$Dvtknticker="七福神のメールでビンゴ！の新着";
			//$Dvtkntitle="七福神のメールでビンゴ！";


			//$Dvtknmsg = unicode_decode($Dvtknmsg);
			//$Dvtknmsg = unicode_encode($Dvtknmsg);

			//$Dvtknmsg = "七福神のメールでビンゴ！からのお知らせです。";
			//$Dvtknmsg = unicode_encode("七福神のメールでビンゴ！からのお知らせです。");
			//$Dvtknmsg = unicode_decode("七福神のメールでビンゴ！からのお知らせです。");
			//$Dvtknmsg = '%E4%B8%83%E7%A6%8F%E7%A5%9E%E3%81%AE%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%A7%E3%83%93%E3%83%B3%E3%82%B4%EF%BC%81%E3%81%8B%E3%82%89%E3%81%AE%E3%81%8A%E7%9F%A5%E3%82%89%E3%81%9B%E3%81%A7%E3%81%99%E3%80%82';

			//$Dvtknmsg = '\u4e03\u798f\u795e\u306e\u30e1\u30fc\u30eb\u3067\u30d3\u30f3\u30b4\uff01\u304b\u3089\u306e\u304a\u77e5\u3089\u305b\u3067\u3059\u3002';

			//$Dvtknmsg = "PUSHメッセージ送信します";

			$Dvtknmsg = mb_convert_encoding($Dvtknmsg, "UTF-8", "auto");
			//$Dvtkntitle = mb_convert_encoding($Dvtkntitle, "UTF-8", "auto");
			//$Dvtknticker = mb_convert_encoding($Dvtknticker, "UTF-8", "auto");


//			echo "$Dvtkntype $Dvtkn $Dvtknmsg\n";
//			echo "$Dvtkntype $Dvtkn ";

			//$Dvtknmsg='SevenBingo Push!!';


                        // 1回の通信で1000台までされるので再接続
//			if ($msgsize>5000){
//				//再接続
//20140224	                        sleep(1);
//20140224				$fp=GCMPushConnect();
//				$msgsize=0;
//			}

                        // 1回の通信で1000台までされるので再接続
//			if ($msgsize>5000){
//				//再接続
//20140224	                        sleep(1);
//20140224				$fp=GCMPushConnect();
//				$msgsize=0;
//			}


			if ($Dvtkntype == 1){
			//iOS

			}
			if ($Dvtkntype == 2){
			//Android

				//if (strlen($Devtkns)>0){
				//	$Devtkns .= ",";
				//}
				//$Devtkns .= '"'.$Devtkn.'"';


			        array_push( $Devtkns, $Dvtkn );

				$Devtknscnt++;
//				if ($Devtknscnt>900){
				if ($Devtknscnt>0){  //メッセージが人によって違うので、一人ひとり送付する

					//$flg=GCMPush($fp,$Dvtkn,$Dvtknmsg);
					//$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg,$Dvtknticker,$Dvtkntitle);  //一度に1000台まで
					$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg);  //一度に1000台まで

					//$Devtkns='';
					$Devtknscnt=0;
				        $Devtkns = array();


				}


	
	
				//if ($flg){
				//成功すると、１件分のトークンを終了させて次のトークンへ進みます。
					$PistrDVTKN=$Dvtkn;
					$PistrDVTKNTYPE=$Dvtkntype;
					SQL_DEL_RGM7011_DVTKNDVTKNTYPE($PiobjRDB_Database);
				//}else{
				//失敗すると一旦中断します。
				//	exit;
				//}

			}


//			echo "msgsize = ".$msgsize."\n";
		
		}


		if ($Devtknscnt >0){
			//$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg,$Dvtknticker,$Dvtkntitle);  //一度に1000台まで
			$flg=GCMPushs($fp,$Devtkns,$Dvtknmsg);  //一度に1000台まで
		}


	}

function GCMPushConnect(){



	// Put your alert message here:

	$message = $Dvtknmsg; //'Seven Bingo Push!';






	echo 'Connected to APNS' . PHP_EOL;


	return $fp;

}



//複数の端末の時
function GCMPushs($fp,$registration_ids,$message,$ticker,$title){

//API key 	AIzaSyBK3bpSgetAd8DOoIVMK3cK-_mVMMPtJB8
//Android applications 	
//
//    5A:5A:14:3C:40:3C:12:F0:F9:42:98:14:71:1F:3E:6F:27:45:59:51;com.anetm.www.sevenbingo


//API key 	AIzaSyCshCodtPAc9px57bKHVU-maX1DX-3DJPs
//Android applications 	
//
//    02:B8:3D:23:EA:6D:6E:7D:E5:F5:BD:64:B4:F0:96:90:C7:F2:E4:B8;com.anetm.www.sevenbingo


//サーバーから送信する場合は、他のアプリで使用しているＡＰＩＫＥＹでＯＫ！
//デバイストークンは、同じ端末でもアプリごとに異なるからだ！
//アプリ側のintent-filter でしっかり仕分けされる仕組みである


	$apikey = "AIzaSyDT4JEK2Ksj25YHkdO61FrhD6W0PdJ5arc"; // API Key


	//データサイズを加算します。
//	$GLOBALS['msgsize'] = $GLOBALS['msgsize'] + strlen($message);


	$payload = array();
//        $payload["data"] = $this->extracts;
        $payload["data"] = array("message" => $message);
//        $payload["data"] = array("title" => $title,"message" => $message,"ticker" => $ticker);


        $payload["registration_ids"] = array();
        foreach( $registration_ids as $id )
        {
            array_push( $payload["registration_ids"], $id );
        }

	$payload = json_encode($payload);



/*
{ \"collapse_key\": \"score_update\",
  \"time_to_live\": 108,
  \"delay_while_idle\": true,
  \"data\": {
    \"score\": \"4x8\",
    \"time\": \"15:16.2342\"
  },
  \"registration_ids\":["4", "8", "15", "16", "23", "42"]
}
*/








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


/////////////////////////////////////////////////////
//一台の端末の時
function GCMPush($fp,$deviceToken,$message,$ticker,$title){

//API key 	AIzaSyBK3bpSgetAd8DOoIVMK3cK-_mVMMPtJB8
//Android applications 	
//
//    5A:5A:14:3C:40:3C:12:F0:F9:42:98:14:71:1F:3E:6F:27:45:59:51;com.anetm.www.sevenbingo


//API key 	AIzaSyCshCodtPAc9px57bKHVU-maX1DX-3DJPs
//Android applications 	
//
//    02:B8:3D:23:EA:6D:6E:7D:E5:F5:BD:64:B4:F0:96:90:C7:F2:E4:B8;com.anetm.www.sevenbingo


//サーバーから送信する場合は、他のアプリで使用しているＡＰＩＫＥＹでＯＫ！
//デバイストークンは、同じ端末でもアプリごとに異なるからだ！
//アプリ側のintent-filter でしっかり仕分けされる仕組みである


	$apikey = "AIzaSyDT4JEK2Ksj25YHkdO61FrhD6W0PdJ5arc"; // API Key


	//データサイズを加算します。
	$GLOBALS['msgsize'] = $GLOBALS['msgsize'] + strlen($message);


	$rq = new HTTP_Request("https://android.googleapis.com/gcm/send");
	$rq->setMethod(HTTP_REQUEST_METHOD_POST);
	//$rq->addHeader("Content-Type", "application/x-www-form-urlencoded;charset=UTF-8");
	$rq->addHeader("Content-Type", "application/x-www-form-urlencoded;charset=SJIS");
	$rq->addHeader("Authorization", "key=".$apikey);

	$rq->addPostData("registration_id", $deviceToken); //一台の端末の時

	$rq->addPostData("collapse_key", "1");
//	$rq->addPostData("data.title", $title);
	$rq->addPostData("data.message", $message);
//	$rq->addPostData("data.ticker", $ticker);
 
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


// 使用例
//$str = "東京";

// ユニコードエスケープする
//$decoded = unicode_decode($str);
//echo "$decoded\n"; // 「\u6771\u4eac」が出力される

// UTF-8に戻す
//$encoded = unicode_encode($decoded);
//echo "$encoded\n"; // 「東京」が出力される


?>
