<?php
//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

$year='2011';
$mon='03';
$mday='20';
$hour='08';
$min='20';
$sec='00';


$year1='2011';
$mon1='03';
$mday1='20';
$hour1='08';
$min1='15';
$sec1='00';


		$regist1 = mktime($hour1,$min1,$sec1,$mon1,$mday1,$year1);
		$regist2 = mktime($hour,$min,$sec,$mon,$mday,$year);

		$time_difference = $regist2-$regist1;
//		$time_difference2 = $time_difference/3600; //分に直します
		$time_difference2 = $time_difference/60; //分に直します
		$time_difference2 = round($time_difference2);  //切捨て


echo "$regist1 => ".$regist1."<br />\n";
echo "$regist2 => ".$regist2."<br />\n";
echo "$time_difference => ".$time_difference."<br />\n";
echo "$time_difference2 => ".$time_difference2."<br />\n";

?>
