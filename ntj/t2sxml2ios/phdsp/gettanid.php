<?php
//sc=dsp_usernameupd
//’[––ID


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
//o—Í

$htmldatas .= $htmlbody;
echo $htmldatas ;

$fp2 = fopen("/home/homepage/public_html/mdmroid2/dvtkn/$Devid", "w");
  fwrite($fp2, $devinfo);
fclose($fp2);
chmod("/home/homepage/public_html/mdmroid2/dvtkn/$Devid",0777);


?>
