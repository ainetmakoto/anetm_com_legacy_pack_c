<?php
//sc=dsp_devicespec
//メッセージ取得

//$x[] = "2010-12-31 23:59:59の1秒後 " . date("Y-m-d H:i:s", strtotime("2010-12-31 23:59:59 +1 sec")); 

//$x[] =  date("Y-m-d H:i:s", strtotime("2010-12-31 23:59:59 +420 sec")); 

//日付と時刻の取得
$Hizuke = date ("H:i:s Y/m/d w");

$year = substr($Hizuke,9,4);
$mon = substr($Hizuke,14,2);
$mday = substr($Hizuke,17,2);
$hour = substr($Hizuke,0,2);
$min = substr($Hizuke,3,2);
$sec = substr($Hizuke,6,2);
$wday = substr($Hizuke,20,1);

$Hizuke = date("H:i:s Y-m-d", strtotime("$hour:$min:$sec $year-$mon-$mday +420 sec")); 

$year = substr($Hizuke,9,4);
$mon = substr($Hizuke,14,2);
$mday = substr($Hizuke,17,2);
$hour = substr($Hizuke,0,2);
$min = substr($Hizuke,3,2);
$sec = substr($Hizuke,6,2);
//$wday = substr($Hizuke,20,1);

$Trkymd = $year.$mon.$mday.$hour.$min;

$htmlbody .= "<data>";

if ($usernum === '0002' ){

$htmlbody .= "<ret>ok</ret>";

}else if ($usernum === '0001' ){


$htmlbody .= "<ret>ok</ret>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>101</messageid>";
$htmlbody .= "<attr>1</attr>";
$htmlbody .= "<subject>isi向け通常メッセージ01</subject>";
$htmlbody .= "<body>通常メッセージ01です。既読にするボタンで消してください</body>";
$htmlbody .= "<contentnum></contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>102</messageid>";
$htmlbody .= "<attr>1</attr>";
$htmlbody .= "<subject>isi向け通常メッセージ02</subject>";
$htmlbody .= "<body>通常メッセージ02です。有効期限までそのままにしてください</body>";
$htmlbody .= "<contentnum></contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>103</messageid>";
$htmlbody .= "<attr>2</attr>";
$htmlbody .= "<subject>isi向け常に表示メッセージ03</subject>";
$htmlbody .= "<body>常に表示のメッセージ03です。有効期限までそのままです</body>";
$htmlbody .= "<contentnum></contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>104</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>isi向けアプリ7更新メッセージ04</subject>";
$htmlbody .= "<body>アプリ7更新メッセージ04です。既読にするボタンで消してください</body>";
$htmlbody .= "<contentnum>07</contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>105</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>isi向けアプリ9更新メッセージ05</subject>";
$htmlbody .= "<body>アプリ9更新メッセージ05です。有効期限までそのままにしてください</body>";
$htmlbody .= "<contentnum>09</contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>106</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>isi向けアプリ11更新メッセージ06</subject>";
$htmlbody .= "<body>アプリ11更新メッセージ06です。ダウンロード指示してください</body>";
$htmlbody .= "<contentnum>11</contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
}



//指示書を追加
//$htmlbody .= "<order>";
//$htmlbody .= "<command>upapplist</command>";
//$htmlbody .= "<object1></object1>";
//$htmlbody .= "<object2></object2>";
//$htmlbody .= "<from></from>";
//$htmlbody .= "<to></to>";
//$htmlbody .= "<span></span>";
//$htmlbody .= "<freq></freq>";
//$htmlbody .= "</order>";



$htmlbody .= "</data>";



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
