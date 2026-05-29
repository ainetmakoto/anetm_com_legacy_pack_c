<?php
//sc=dsp_usernameupd
//ログイン処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6010.php");

$htmlbody='';

//if (strlen($SUID)>=29){

	//$PistrLOGINID="$LOGINID";
	//$PistrLOGINPASS="$LOGINPASS";
	$PistrKENSAK="";
	$PistrKENSAK .= " LOGINID = '$loginid'";
	$PistrKENSAK .= " and LOGINPASS='$loginpass' ";
	SQL_CHK_TSS6010_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){
		$htmlbody .="ret=ng\n";
		$htmlbody .= "tanid=\n";
	}else{

		//あれば、

		$ref = mysql_fetch_array($sth);
		$Hname = $ref['HNAME'];
		$TanID = $ref['TANID'];
		//$Hname=COV_TAGSTR($Hname);
		//$Hname=COV_TAGSTR($Hname);
		$Hname=htmlspecialchars($Hname);
		//SQL_UPD_T2S6010_UNIQKEY($PiobjT2SDB_Database);

		//sjis->utf8 へ変換
		//mb_convert_encoding($Hname, 'utf8', 'sjis');
		//mb_convert_encoding($Hname, 'utf8', 'sjis-win');
		//mb_convert_encoding($Hname, 'utf8', 'sjis-win');



		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ok</ret>";
		$htmlbody .= "<tanid>$TanID</tanid>";
		$htmlbody .= "<hname>$Hname</hname>";
		$htmlbody .= "<usrid>0001</usrid>";
		$htmlbody .= "<tkn>user20120217140400_5</tkn>";
		$htmlbody .= "</data>";

	}

//}else{

	//エラー
//	exit;

//}


$htmldatas = '';


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
