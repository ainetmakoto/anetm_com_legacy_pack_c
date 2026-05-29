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
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";

$fontname='AmericanTypewriter-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";

$fontname='';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//AppleGothic
$fontname='AppleGothic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//ArialMT
$fontname='ArialMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Arial-BoldMT
$fontname='Arial-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Arial-ItalicMT
$fontname='Arial-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Arial-BoldItalicMT
$fontname='Arial-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//ArialRoundedMTBold
$fontname='ArialRoundedMTBold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//ArialUnicodeMS
$fontname='ArialUnicodeMS';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Courier
$fontname='Courier';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Courier-Bold
$fontname='Courier-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Courier-Oblique
$fontname='Courier-Oblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Courier-BoldOblique
$fontname='Courier-BoldOblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//CourierNewPSMT
$fontname='CourierNewPSMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//CourierNewPS-BoldMT
$fontname='CourierNewPS-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//CourierNewPS-ItalicMT
$fontname='CourierNewPS-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//CourierNewPS-BoldItalicMT
$fontname='CourierNewPS-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//DBLCDTEmpBlack
$fontname='DBLCDTEmpBlack';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Georgia
$fontname='Georgia';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Georgia-Bold
$fontname='Georgia-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Georgia-Italic
$fontname='Georgia-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Georgia-BoldItalic
$fontname='Georgia-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Helvetica
$fontname='Helvetica';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Helvetica-Bold
$fontname='Helvetica-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Helvetica-Oblique
$fontname='Helvetica-Oblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Helvetica-BoldOblique
$fontname='Helvetica-BoldOblique';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//HelveticaNeue
$fontname='HelveticaNeue';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//HelveticaNeue-Bold
$fontname='HelveticaNeue-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//HiraKakuProN-W3
$fontname='HiraKakuProN-W3';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//HiraKakuProN-W6
$fontname='HiraKakuProN-W6';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//MarkerFelt-Thin
$fontname='MarkerFelt-Thin';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiJ-Light
$fontname='STHeitiJ-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiJ-Medium
$fontname='STHeitiJ-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiK-Light
$fontname='STHeitiK-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiK-Medium
$fontname='STHeitiK-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiSC-Light
$fontname='STHeitiSC-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiSC-Medium
$fontname='STHeitiSC-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiTC-Light
$fontname='STHeitiTC-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//STHeitiTC-Medium
$fontname='STHeitiTC-Medium';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TimesNewRomanPSMT
$fontname='TimesNewRomanPSMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TimesNewRomanPS-BoldMT
$fontname='TimesNewRomanPS-BoldMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TimesNewRomanPS-ItalicMT
$fontname='TimesNewRomanPS-ItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TimesNewRomanPS-BoldItalicMT
$fontname='TimesNewRomanPS-BoldItalicMT';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TrebuchetMS
$fontname='TrebuchetMS';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TrebuchetMS-Bold
$fontname='TrebuchetMS-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TrebuchetMS-Italic
$fontname='TrebuchetMS-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//TrebuchetMS-BoldItalic
$fontname='TrebuchetMS-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Verdana
$fontname='Verdana';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Verdana-Bold
$fontname='Verdana-Bold';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Verdana-Italic
$fontname='Verdana-Italic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Verdana-BoldItalic
$fontname='Verdana-BoldItalic';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//Zapfino
$fontname='Zapfino';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//LockClock-Light
$fontname='LockClock-Light';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
//PhonepadTwo
$fontname='PhonepadTwo';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";

//Osaka－等幅
$fontname='Osaka－等幅';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";

// "Courier", monospace
$fontname='"Courier", Helvetica , monospace';
$htmlbody .= "●$fontname<br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■■■■■■■■■</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">abcdefghijklmnopqr</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　■━　■　━</pre><br>";
$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━  ■━  ■  ━ </pre><br>";


//$fontname='';
//$htmlbody .= "●$fontname<br>";
//$htmlbody .= "<pre style=\"font-family:$fontname;font-size:8px;\">■━　┛12 ┏ ■┃</pre><br>";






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
