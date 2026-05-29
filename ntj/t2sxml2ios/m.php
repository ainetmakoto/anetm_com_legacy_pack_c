<?php

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");
//define("CHARSET", "UTF-8");

$debug_sql='';


//$testflg=1;  //テスト
$testflg=0;  //本番

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");
//mb_internal_encoding ("UTF-8");

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "$PCSSL_10/m.php";

//データベースへの接続
$PiobjT2SDB_Database=dbcon($PC_strT2SDB_Database,$PC_strT2SDB_hostname,$PC_strT2SDB_User,$PC_strT2SDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);



///////// Smarty を使う場合は、下記Smarty.class.php を require_onceすればいい
//$PC_SmatyOnflg が利用するときのみ
if ($PC_SmatyOnflg){
	require_once("Smarty.class.php");
	// create object
	$smarty = new Smarty;
	// template, cache, configuration files
	$smarty->template_dir = "$PCMOJPATH/tpl/";
	$smarty->compile_dir  = "$PCMOJPATH/tmpc/";
	$smarty->config_dir   = "$PCMOJPATH/configs/";
	// $smarty->cache_dir = "$PCMOJPATH/cache/";
}

// IPアドレスを取得して変数にセットする
$ipAddress = $_SERVER["REMOTE_ADDR"];
//$fileDatanam='';
//$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sTerkn=$sterkn sSpcd=$sspcd sSpoppr=$sspspp sCdno=$scdno Dumy=end \r\n";
//$fileDatanam=$SC;

$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC \r\n";
$logdatastr .= "----------------------------------------- \r\n";
if ($_SERVER["REQUEST_METHOD"]  == "POST") {
	foreach($_POST as $varname => $varnamevalue) { 
		$logdatastr .= "$varname = $varnamevalue \r\n";
	}
}else{
	foreach($_GET as $varname => $varnamevalue) { 
		$logdatastr .= "$varname = $varnamevalue \r\n";
	}
}
$logdatastr .= "----------------------------------------- \r\n";
		
//一括したデータ記述
$Fnam2="MB_apache".$Trkymd.".txt";

$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
flock($pointer2, LOCK_EX);
fputs($pointer2, $logdatastr);
fflush($pointer2);
fclose($pointer2);

if (strlen($sc)){
	$SC=$sc;
}

//コールするサブルーチン（画面）
//require("./phdsp/dsp_test.php");
//実際は、外部より参照画面IDを受け取り振り分ける
if (strlen($SC)){



	require("./phdsp/".$SC.".php");

	//$PC_SmatyOnflg が利用するときのみ
	if ($PC_SmatyOnflg){
		///////// Smarty を使う場合は、.tpl ファイルへ変数を記述すればいい
		///////// Smarty を使う場合は、 display で表示を行う
		// display it
		//$smarty->display("$PCMOJPATH/tpl/".$SC.".tpl");
		$smarty->display($SC.".tpl");
	}


}else{
	echo "エラーが発生しました。(not found dsppage.)<br />\n";

	//$PC_SmatyOnflg が利用するときのみ
	if ($PC_SmatyOnflg){
		///////// Smarty を使う場合は、err.tpl ファイルへ変数を記述すればいい
		///////// Smarty を使う場合は、 display で表示を行う
	}

}


//データベース接続を切断
dbdiscon(&$PiobjT2SDB_Database);
dbdiscon(&$PiobjALLDB_Database);

?>
