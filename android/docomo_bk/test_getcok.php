<?php
//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

//クッキーの読み込み

$spnnm = 'nodata';

if (isset($_COOKIE["voicemusicsspnm"])){
	$spnnm = $_COOKIE["voicemusicsspnm"];
}

//$spnnm = $_COOKIE["voicemusicsspnm"];

echo "set cok ok spnnm=> ".$spnnm."<br />\n";

?>
