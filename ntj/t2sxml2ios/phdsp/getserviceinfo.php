<?php
//sc=dsp_usernameupd
//端末ID


$Devid = $Trkymd.$hour.$min.$sec;

$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";
//$htmlbody .= "<devicenum>t2sid001</devicenum>";
$htmlbody .= "<devicenum>$Devid</devicenum>";
$htmlbody .= "</data>";

if ($devinfo){
}else{
	$devinfo="$Devid";
}


$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;

?>
