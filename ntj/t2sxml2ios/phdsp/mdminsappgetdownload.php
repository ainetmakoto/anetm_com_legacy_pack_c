<?php
//sc=dsp_usernameupd
//アプリ処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS8010.php");

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6011.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7010.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7011.php");

$htmlbody='';
$htmlbodylist='';

//新たにデバイストークンを引数でもらいます。
//$iosdevicetorkn

//該当するアプリ識別子をキーに、プロビジョニングプロファイルをのパスを取得します。
$mdmserver_url='https://www.anetm.com/davtest/m.php';

//プロビジョニングファイルをインストールするMDMを発行します。
//cURL セッションを初期化
$curl = curl_init("$mdmserver_url");

//設定する HTTP ヘッダフィールドの配列
//curl_setopt($curl, CURLOPT_HTTPHEADER, array('Content-type: application/json'));
//curl_setopt($curl, CURLOPT_HTTPHEADER, array('Content-type: text/html'));
//curl_setopt($curl, CURLOPT_HTTPHEADER, array('Content-type: MIME-Type'));
// HTTPヘッダを出力しない 
curl_setopt($ch, CURLOPT_HEADER, FALSE); 

//HTTP POST をするように設定
curl_setopt($curl, CURLOPT_POST, 1);

//POSTで送信するすべてのデータ
//$iosdevicetorkn （デバイストークンの名前でファイルを作成します）
//MDM用のAPNsデバイストークンと 通常APNsのデバイストークンは異なる
//なので、端末から通常APNs用のデバイストークンは、MDMでは使えない。
//デバイスIDから、トークンを限定するしかけが必要です。

//通常APNsデバイストークン、もしくは端末ＩＤからMDM用のデバイストークンを検索して、セットします。

//$iosdevicetorkn = '22043ba782b6698a7990c084654a433e256c5def23e3d6269e666b12ab0879c6'; //テスト機の端末
//$iosdevicetorkn = 'dc58a130e8e99c0e7d45f37ac622d9fb1016c7198b1dddbbaced31b5a29abca3'; //鶴丸の端末

//curl_setopt($curl, CURLOPT_POSTFIELDS, "SC=mdm_prpmake&cmdno=5&contentnum=$contentnum&iosdevicetorkn=$iosdevicetorkn");
curl_setopt($curl, CURLOPT_POSTFIELDS, "SC=mdm_prpmake&cmdno=5&identifier=$identifier&udid=$udid");

//curl_exec() の返り値を 文字列で返すように設定
curl_setopt($curl, CURLOPT_RETURNTRANSFER, 1);

//cURL セッションを実行(レスポンスを文字列で取得)
$res = curl_exec($curl);

//cURL セッションを閉じる
curl_close($curl);

//echo $res;

			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ok</ret>";
			$htmlbody .= $htmlbodylist;
			$htmlbody .= "</data>";


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
