<?php

require_once "OpenIdVelify.php";
require_once "SpModuleException.php";
try{
        //モジュール呼出
        $res = doVerify();
}catch(SpModuleException $e) {
        //エラー発生時の処理
        //サンプルではエラー画面にエラーコードとエラーメッセージを表示
        print "<html>";
        print "<head>";
        print "  <meta http-equiv='Content-Type' content='text/html; charset=UTF-8' />";
        print "  <title>doVerify() エラー画面</title></head>";
        print "<body>";
        print "ERR_CODE=[". $e->getErrCode() ."]<br>";
        print "ERR_MSG=[". $e->getMessage() ."]<br>";
        print "</body>";
        print "</html>";
        exit(0);
}
//以下は正常時の処理
//サンプルでは取得したユーザ情報を画面に表示
$htmldatas = '';


//セッション
//        require_once("Common.php");
        session_start();
//セッション

$RETURN_MAINURL = $_SESSION['RETURN_MAINURL'];
$SUID = $res['SUID'];
$GUID = $res['GUID'];

$_SESSION['SUID'] = $SUID;
$_SESSION['GUID'] = $GUID;

$Membsts=10;
$SuID=$SUID;
$GuID=$GUID;


//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");
//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//$testflg=1;  //テスト
$testflg=0;  //本番


// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

//購入ログを追加で登録しておきます。
	$PistrSUID="$SUID";
	$Hname="お客";
	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	if ($intRet ==0){
		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}else{
		$ref = mysql_fetch_array($sth);
		$Hname = $ref['HNAME'];
		//SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}

$Hname=COV_TAGSTR($Hname);

//名前を記憶します。
$_SESSION['HNAME'] = $Hname;


$htmldatas .= "<html>\n";
$htmldatas .= "<head>\n";
$htmldatas .= "        <meta http-equiv=\"Content-Type\" content=\"text/html; charset=UTF-8\" />\n";
$htmldatas .= "	<meta http-equiv=\"refresh\" content=\"3;URL=$RETURN_MAINURL\">\n";
$htmldatas .= "        <title>Ainetmakoto. Android Applications Thanks!</title>\n";
$htmldatas .= "</head>\n";
$htmldatas .= "<body>\n";

//SUID をもとに、ユーザーデータを検索します。
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "$Hname さん<br />\n";
$htmldatas .= "３秒後に切り替わります。切り替わらない場合は、<a href=\"$RETURN_MAINURL\">こちらをタップします<br /></a><br />\n";

$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";

//$htmldatas .= "t1=".$_SESSION['RETURN_MAINURL']."<br />\n";
//$htmldatas .= "t2=".$_SESSION['SUID']."<br />\n";
//$htmldatas .= "t3=".$SUID."<br />\n";
//$htmldatas .= "t4=".$GUID."<br />\n";


$htmldatas .= "</body>\n";
$htmldatas .= "</html>\n";


echo $htmldatas;

//データベース接続を切断
dbdiscon(&$PiobjDCMDB_Database);
dbdiscon(&$PiobjALLDB_Database);

	$fileDatanam="Maypagedel";
		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

//		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "w");
		flock($pointer, LOCK_EX);
//		fputs($pointer, $htmlbody);
		fputs($pointer, $res['SUID']);
		fflush($pointer);
		fclose($pointer);


?>
