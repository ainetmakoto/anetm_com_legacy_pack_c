<?php
//sc=dsp_usernameupd
//’[––ID

$Devid = $Trkymd.$hour.$min.$sec;;

$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";
$htmlbody .= "<devicenum>t2sid001</devicenum>";
//$htmlbody .= "<devicenum>$Devid</devicenum>";
$htmlbody .= "</data>";



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//o—Í

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
