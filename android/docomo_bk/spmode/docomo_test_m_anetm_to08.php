<?php
//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "https://payment1.spmode.ne.jp/smph/payment/gabapg03.srv";

$SC="anetm_to08";

$testflg=1;  //テスト
//$testflg=0;  //本番


//サブ
require_once("./mainsub.php");

?>
