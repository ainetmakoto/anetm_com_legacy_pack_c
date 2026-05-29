<?php
//sc=chk_logindata
//ログイン時のデータ

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6050.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6066.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM7011.php");

/////////////


	$msgsize=0;

	$PistrKENSAK=" DVTKNTYPE = '1'";  //iOS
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

		$fp=ApnsPushConnect();


		while($ref = mysql_fetch_array($sthu)) {
		       	$Dvtkn = $ref['DVTKN'];
		       	$Dvtkntype = $ref['DVTKNTYPE'];
		       	$Dvtknmsg = $ref['DVTKNMSG'];

			//$Dvtknmsg = unicode_decode($Dvtknmsg);
			//$Dvtknmsg = unicode_encode($Dvtknmsg);

			//$Dvtknmsg = "七福神のメールでビンゴ！からのお知らせです。";
			//$Dvtknmsg = unicode_encode("七福神のメールでビンゴ！からのお知らせです。");
			//$Dvtknmsg = unicode_decode("七福神のメールでビンゴ！からのお知らせです。");
			//$Dvtknmsg = '%E4%B8%83%E7%A6%8F%E7%A5%9E%E3%81%AE%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%A7%E3%83%93%E3%83%B3%E3%82%B4%EF%BC%81%E3%81%8B%E3%82%89%E3%81%AE%E3%81%8A%E7%9F%A5%E3%82%89%E3%81%9B%E3%81%A7%E3%81%99%E3%80%82';

			//$Dvtknmsg = '\u4e03\u798f\u795e\u306e\u30e1\u30fc\u30eb\u3067\u30d3\u30f3\u30b4\uff01\u304b\u3089\u306e\u304a\u77e5\u3089\u305b\u3067\u3059\u3002';

			//$Dvtknmsg = "PUSHメッセージ送信します";

			$Dvtknmsg = mb_convert_encoding($Dvtknmsg, "UTF-8", "auto");


//			echo "$Dvtkntype $Dvtkn $Dvtknmsg\n";
//			echo "$Dvtkntype $Dvtkn ";

			//$Dvtknmsg='SevenBingo Push!!';


                        // 1回の通信で全パケットが5000?7000バイトを超えるとAPNSから切断されるので再接続
			if ($msgsize>5000){
				//再接続
	                        sleep(1);
				$fp=ApnsPushConnect();
				$msgsize=0;
			}

			if ($Dvtkntype == 1){
			//iOS

	                        //sleep(1);
				$flg=ApnsPush($fp,$Dvtkn,$Dvtknmsg);

				if ($flg){
				//成功すると、１件分のトークンを終了させて次のトークンへ進みます。
					$PistrDVTKN=$Dvtkn;
					$PistrDVTKNTYPE=$Dvtkntype;
					SQL_DEL_RGM7011_DVTKNDVTKNTYPE($PiobjRDB_Database);
				}else{
				//失敗すると一旦中断します。
					//クローズします。
					fclose($fp);

					exit;
				}

			}
			if ($Dvtkntype == 2){
			//Android
			}


//			echo "msgsize = ".$msgsize."\n";
		
		}

		//クローズします。
		fclose($fp);

	}

function ApnsPushConnect(){

	// Put your private key's passphrase here:

	//$passphrase = 'pushchat';

	$passphrase = 'ainetmakoto';



	// Put your alert message here:

	$message = $Dvtknmsg; //'Seven Bingo Push!';



	////////////////////////////////////////////////////////////////////////////////



	$ctx = stream_context_create();

//	stream_context_set_option($ctx, 'ssl', 'local_cert', 'apns-dev.pem');

	stream_context_set_option($ctx, 'ssl', 'local_cert', 'sevenbingo_apns-dist.pem');

	stream_context_set_option($ctx, 'ssl', 'passphrase', $passphrase);


//ホスト名はgateway.push.apple.com（開発用プッ. シュ通知環境ではgateway.sandbox.push.apple.com


	// Open a connection to the APNS server

//	$fp = stream_socket_client(

//		'ssl://gateway.sandbox.push.apple.com:2195', $err,

//		$errstr, 60, STREAM_CLIENT_CONNECT|STREAM_CLIENT_PERSISTENT, $ctx);


	$fp = stream_socket_client(

		'ssl://gateway.push.apple.com:2195', $err,

		$errstr, 60, STREAM_CLIENT_CONNECT|STREAM_CLIENT_PERSISTENT, $ctx);



	if (!$fp)

		exit("Failed to connect: $err $errstr" . PHP_EOL);


		//if (!$flg){
		//	// 接続エラーになったので1秒後再接続を試みます
		//	sleep(1);
		//}



	echo 'Connected to APNS' . PHP_EOL;


	return $fp;

}

function ApnsPush($fp,$deviceToken,$message){




	// Create the payload body

	$body['aps'] = array(

		'alert' => $message,

		'sound' => 'default'

		);



	// Encode the payload as JSON

	$payload = json_encode($body);

//	$payload = unicode_encode(json_encode($body));




	//データサイズを加算します。
	$GLOBALS['msgsize'] = $GLOBALS['msgsize'] + strlen($payload);



	// Build the binary notification

	$msg = chr(0) . pack('n', 32) . pack('H*', $deviceToken) . pack('n', strlen($payload)) . $payload;



	// Send it to the server

	$result = fwrite($fp, $msg, strlen($msg));



	if (!$result){

		echo 'Message not delivered' . PHP_EOL;
		// Close the connection to the server

//		fclose($fp);
//毎回クローズすると連続した配信が行えない
		return 0;


	}else{

		echo 'Message successfully delivered' . PHP_EOL;

	}


	// Close the connection to the server

//	fclose($fp);
//毎回クローズすると連続した配信が行えない

	return 1;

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
