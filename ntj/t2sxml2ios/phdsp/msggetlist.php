<?php
//sc=dsp_devicespec
//メッセージ取得


$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";

//指示書を追加
$htmlbody .= "<order>";
$htmlbody .= "<command>remoteunlock</command>";
$htmlbody .= "<object1>remoteunlock</object1>";
$htmlbody .= "<object2></object2>";
$htmlbody .= "<from></from>";
$htmlbody .= "<to></to>";
$htmlbody .= "<span></span>";
$htmlbody .= "<freq></freq>";
$htmlbody .= "</order>";



$htmlbody .= "</data>";



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
