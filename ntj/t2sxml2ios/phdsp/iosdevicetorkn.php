<?php

//端末からのデバイストークンを取得します。

$htmlbody='';
$htmlbodylist='';

$htmlbodylist="<devicetorkn>$devicetorkn</devicetorkn>";

$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";
$htmlbody .= $htmlbodylist;
$htmlbody .= "</data>";

///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;

?>
