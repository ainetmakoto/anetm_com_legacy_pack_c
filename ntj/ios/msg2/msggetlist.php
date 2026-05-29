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
$htmlbody .= "<messageid>7</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>isi向けアプリ9更新メッセージ07</subject>";
$htmlbody .= "<body>アプリ9更新メッセージ07です。自動更新されます。必須です。</body>";
$htmlbody .= "<contentnum>07</contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>8</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>isi向けアプリ11更新メッセージ08</subject>";
$htmlbody .= "<body>アプリ11更新メッセージ08です。自動更新されます。自動更新です。</body>";
$htmlbody .= "<contentnum>11</contentnum>";
$htmlbody .= "<limit>$Trkymd</limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>9</messageid>";
$htmlbody .= "<attr>2</attr>";
$htmlbody .= "<subject>isi向け常に表示メッセージ09</subject>";
$htmlbody .= "<body>常に表示のメッセージ09です。ずっと残るメッセージです</body>";
$htmlbody .= "<contentnum></contentnum>";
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
