<?php
//sc=dsp_usernameupd
//ƒ†[ƒU“o˜^

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6010.php");
$htmlbody='';

if (strlen($userid)<3){
	$htmlbody .= "<data>";
	$htmlbody .= "<ret>shortageuserid</ret>";
	$htmlbody .= "</data>";
}else if (strlen($pass)<3){
	$htmlbody .= "<data>";
	$htmlbody .= "<ret>shortagepasswd</ret>";
	$htmlbody .= "</data>";
}else{

	if ($userid == 'isi2' ){
		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ok</ret>";
		$htmlbody .= "<usernum>t2sid002</usernum>";
		$htmlbody .= "</data>";	
	}else if ($userid == 'isi' ){
		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ok</ret>";
		$htmlbody .= "<usernum>t2sid001</usernum>";
		$htmlbody .= "</data>";	
	}else{

		$htmlbody .= "<data>";
		$htmlbody .= "<ret>dup</ret>";
		$htmlbody .= "</data>";
	}
}





$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//o—Í

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
