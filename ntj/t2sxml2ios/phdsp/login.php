<?php
//sc=dsp_usernameupd
//ログイン処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6010.php");

$htmlbody='';

//if (strlen($SUID)>=29){

	//$PistrLOGINID="$LOGINID";
	//$PistrLOGINPASS="$LOGINPASS";
	$PistrKENSAK="";
	$PistrKENSAK .= " LOGINID = '$userid'";
	$PistrKENSAK .= " and LOGINPASS='$pass' ";
	SQL_CHK_TSS6010_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){

		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ng</ret>";
		$htmlbody .= "</data>";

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
		$htmlbody .= "<username>$Hname</username>";
//		$htmlbody .= "<username>Ishikawa</username>";

		if ($userid == 'isi2' ){
			$htmlbody .= "<usernum>0002</usernum>";
		}else if ($userid == 'isi' ){
			$htmlbody .= "<usernum>0001</usernum>";
		}else{
			$htmlbody .= "<usernum>0003</usernum>";
		}



		$htmlbody .= "<token>user20120217140400_5</token>";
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

if ($userid=='ili'){
	$htmlbody = "<data>";
	$htmlbody .= "<ret>illegal user</ret>";
	$htmlbody .= "</data>";
}else{
}

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
