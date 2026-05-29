<?php
//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

$nextpagrfile = 'voicemusic';
$Sspnm = "20110322113719CBc0Bc";

//クッキーの書き込み
$cok_ret=0;
$cok_name = $nextpagrfile."sspnm";

//time()+60*60*24*30 はクッキーの有効期限を 30 日後にセットします。
$cok_rimit=time()+60*60*24*360;

//$cok_ret = setcookie ($cok_name,"$Sspnm",$cok_rimit,"/android/","www.anetm.com");
$cok_ret = setcookie ($cok_name,"$Sspnm",$cok_rimit,"/android/",".anetm.com");


echo "set cok ok cok_ret=> ".$cok_ret."<br />\n";

?>
