<?php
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

//Osaka－等幅

$htmlbody='';

$fontname='AmericanTypewriter';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";

$fontname='AmericanTypewriter-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";

$fontname='';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//AppleGothic
$fontname='AppleGothic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//ArialMT
$fontname='ArialMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Arial-BoldMT
$fontname='Arial-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Arial-ItalicMT
$fontname='Arial-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Arial-BoldItalicMT
$fontname='Arial-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//ArialRoundedMTBold
$fontname='ArialRoundedMTBold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//ArialUnicodeMS
$fontname='ArialUnicodeMS';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Courier
$fontname='Courier';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Courier-Bold
$fontname='Courier-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Courier-Oblique
$fontname='Courier-Oblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Courier-BoldOblique
$fontname='Courier-BoldOblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//CourierNewPSMT
$fontname='CourierNewPSMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//CourierNewPS-BoldMT
$fontname='CourierNewPS-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//CourierNewPS-ItalicMT
$fontname='CourierNewPS-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//CourierNewPS-BoldItalicMT
$fontname='CourierNewPS-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//DBLCDTEmpBlack
$fontname='DBLCDTEmpBlack';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Georgia
$fontname='Georgia';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Georgia-Bold
$fontname='Georgia-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Georgia-Italic
$fontname='Georgia-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Georgia-BoldItalic
$fontname='Georgia-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Helvetica
$fontname='Helvetica';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Helvetica-Bold
$fontname='Helvetica-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Helvetica-Oblique
$fontname='Helvetica-Oblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Helvetica-BoldOblique
$fontname='Helvetica-BoldOblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//HelveticaNeue
$fontname='HelveticaNeue';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//HelveticaNeue-Bold
$fontname='HelveticaNeue-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//HiraKakuProN-W3
$fontname='HiraKakuProN-W3';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//HiraKakuProN-W6
$fontname='HiraKakuProN-W6';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//MarkerFelt-Thin
$fontname='MarkerFelt-Thin';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiJ-Light
$fontname='STHeitiJ-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiJ-Medium
$fontname='STHeitiJ-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiK-Light
$fontname='STHeitiK-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiK-Medium
$fontname='STHeitiK-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiSC-Light
$fontname='STHeitiSC-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiSC-Medium
$fontname='STHeitiSC-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiTC-Light
$fontname='STHeitiTC-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//STHeitiTC-Medium
$fontname='STHeitiTC-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TimesNewRomanPSMT
$fontname='TimesNewRomanPSMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TimesNewRomanPS-BoldMT
$fontname='TimesNewRomanPS-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TimesNewRomanPS-ItalicMT
$fontname='TimesNewRomanPS-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TimesNewRomanPS-BoldItalicMT
$fontname='TimesNewRomanPS-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TrebuchetMS
$fontname='TrebuchetMS';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TrebuchetMS-Bold
$fontname='TrebuchetMS-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TrebuchetMS-Italic
$fontname='TrebuchetMS-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//TrebuchetMS-BoldItalic
$fontname='TrebuchetMS-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Verdana
$fontname='Verdana';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Verdana-Bold
$fontname='Verdana-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Verdana-Italic
$fontname='Verdana-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Verdana-BoldItalic
$fontname='Verdana-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//Zapfino
$fontname='Zapfino';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//LockClock-Light
$fontname='LockClock-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";
//PhonepadTwo
$fontname='PhonepadTwo';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";

//Osaka－等幅
$fontname='Osaka－等幅';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</font><br>";
$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </font><br>";

//$fontname='';
//$htmlbody .= "●$fontname<br>";
//$htmlbody .= "<font style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</font><br>";






///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("/home/homepage/public_html/r/phdsp/mbuserhead.php");
require("/home/homepage/public_html/r/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;



?>
