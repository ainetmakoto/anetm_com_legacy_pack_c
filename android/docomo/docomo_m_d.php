<?php
//セッション
//        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//docomo サーバへのコールストリング(商用)(都度)
$docomo_call_str = "https://payment1.spmode.ne.jp/smph/payment/gabapa11.srv";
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
//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//新インターフェースフラグを読み込みます
$newif=$_SESSION['NEWIF'];

//SUIDが取得できていない場合は、DOCOMO ID 取得へ切り替えさせる
if (strlen($SUID) >=29){
}else{

	//戻り先を登録します。
	$_SESSION['RETURN_MAINURL'] = $PCSSL_10."/docomo_m_d.php?SC=$SC";

	$htmldatas .= "<html>\n";
	$htmldatas .= "<head>\n";
	$htmldatas .= "        <meta http-equiv=\"Content-Type\" content=\"text/html; charset=UTF-8\" />\n";
//	$htmldatas .= "	<meta http-equiv=\"refresh\" content=\"3;URL=../call_doAuth.php\">\n";
	$htmldatas .= "	<meta http-equiv=\"refresh\" content=\"3;URL=./doauthopcn.php\">\n";
	$htmldatas .= "        <title>Ainetmakoto. Android Applications Thanks!</title>\n";
	$htmldatas .= "</head>\n";
	$htmldatas .= "<body>\n";

	//SUID をもとに、ユーザーデータを検索します。
	$htmldatas .= "<br />\n";
	$htmldatas .= "<br />\n";
//	$htmldatas .= "<a href=\"../call_doAuth.php\">docomo ID でログインする必要があります。<br />docomo ID でログインします。<br />自動で切り替わらない場合は、<br />こちらをクリックしてください！</a>\n";
	$htmldatas .= "<a href=\"./doauthopcn.php\">docomo ID でログインする必要があります。<br />docomo ID でログインします。<br />自動で切り替わらない場合は、<br />こちらをクリックしてください！</a>\n";

	$htmldatas .= "<br />\n";
	$htmldatas .= "<br />\n";

	//$htmldatas .= "t1=".$_SESSION['RETURN_MAINURL']."<br />\n";
	//$htmldatas .= "t2=".$_SESSION['SUID']."<br />\n";
	//$htmldatas .= "t3=".$SUID."<br />\n";
	//$htmldatas .= "t4=".$GUID."<br />\n";


	$htmldatas .= "</body>\n";
	$htmldatas .= "</html>\n";


	echo $htmldatas;

	exit;


}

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
//dbdiscon(&$PiobjDCMDB_Database);
//dbdiscon(&$PiobjALLDB_Database);

?>
