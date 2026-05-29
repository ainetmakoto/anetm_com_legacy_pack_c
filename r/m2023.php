<?php
//セッション
//20190525        require_once("Common.php");
        session_start();
//セッション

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

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "$PCSSL_10/m.php";

//データベースへの接続
$PiobjRDB_Database=dbcon($PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//
//
//$_SESSION['HNAME']  = $Hname;
//$_SESSION['MEMBID'] = $MembID;
//$_SESSION['XNYMD']  = $XNkyymd;
//$_SESSION['XNTIM']   =$XNkytim;

$_SESSION['MEMBID'] = $as;
$_SESSION['XNYMD']  = $nymd;
$_SESSION['XNTIM']   =$ntim;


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
//20190525 dbdiscon(&$PiobjRDB_Database);
//20190525 dbdiscon(&$PiobjALLDB_Database);
//PHP Fatal error:  Call-time pass-by-reference has been removed in /home/homepage/public_html/r/m.php on line 129

?>
