<?php
//sc=dsp_devicespec
//サーバー設定


$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";
$htmlbody .= "<item>";
$htmlbody .= "<key>gestureretrycount</key>";
$htmlbody .= "<value>3</value>";
$htmlbody .= "</item>";
$htmlbody .= "<item>";
$htmlbody .= "<key>messagefreq</key>";
$htmlbody .= "<value>2</value>";
$htmlbody .= "</item>";
$htmlbody .= "</data>";



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
