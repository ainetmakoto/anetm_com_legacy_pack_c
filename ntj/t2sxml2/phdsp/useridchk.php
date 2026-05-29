<?php
//sc=dsp_usernameupd
//ÉÜÅ[ÉUìoò^

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6010.php");
$htmlbody='';

if (strlen($userid)<3){
	$htmlbody .= "<data>";
	$htmlbody .= "<ret>shortageuserid</ret>";
	$htmlbody .= "</data>";
}else{

	$PistrKENSAK="";
	$PistrKENSAK .= " LOGINID = '$userid'";
	SQL_CHK_TSS6010_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){


		//Ç†ÇÍÇŒÅA

		$htmlbody .= "<data>";
		$htmlbody .= "<ret>dup</ret>";
		$htmlbody .= "</data>";

	}else{

		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ok</ret>";
//		$htmlbody .= "<usernum>t2sid001</usernum>";
//		$htmlbody .= "<usernum>t2sid001</usernum>";
		$htmlbody .= "</data>";



	}




}



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//èoóÕ

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
