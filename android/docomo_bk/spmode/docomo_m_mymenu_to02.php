<?php
//セッション
        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//docomo サーバへのコールストリング(商用)(都度)
$docomo_call_str = "https://payment1.spmode.ne.jp/smph/payment/gabapa11.srv";
$docomo_call_str_jis = "https://payment1.spmode.ne.jp/smph/payment/gabapa41.srv";

$SC="mymenu_to02";

//$testflg=1;  //テスト
$testflg=0;  //本番


//サブ
require_once("./mainsub.php");

?>
