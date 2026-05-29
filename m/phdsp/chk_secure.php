<?php
//sc=dsp_secure
//セキュリティチェック

/////////////

$Hname = $_SESSION['HNAME'];
$MembID = $_SESSION['MEMBID'];
$XNkyymd = $_SESSION['XNYMD'];
$XNkytim = $_SESSION['XNTIM'];

$Applino = $_SESSION['APPLINO'];


	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  

//echo "_SESSION['HNAME']=".$_SESSION['HNAME']."<br>\n";
//echo "_SESSION['MEMBSTS']=".$_SESSION['MEMBID']."<br>\n";
//echo "_SESSION['NKYYMD']=".$_SESSION['XNYMD']."<br>\n";
//echo "_SESSION['NKYTIM']=".$_SESSION['XNTIM']."<br>\n";

//チェック

	CHK_ANMMEMB($PiobjRDB_Database);

$ref = mysql_fetch_array($sth);

$Email=$ref['EMAIL'];
$Hname=$ref['HNAME'];
$Login=$ref['LOGIN'];
$Membsts=$ref['MEMBSTS'];
$Gp=$ref['GP'];
$Vp=$ref['VP'];
$Imode=$ref['IMODE'];
$Zenrank=$ref['ZENRANK'];
$Zengp=$ref['ZENGP'];
$Oldrank=$ref['OLDRANK'];
$Oldgp=$ref['OLDGP'];
$Nowrank=$ref['NOWRANK'];
$Nowgp=$ref['NOWGP'];
$Regkbn=$ref['REGKBN'];

$Pass=$ref['PASS'];

//$SecureDvtkn=$ref['DVTKN'];
//$SecureDvtkntype=$ref['DVTKNTYPE'];
//$SecureSv1=$ref['SV1'];
//$SecureSv2=$ref['SV2'];
//$SecureSv3=$ref['SV3'];

$SecureDvtkn="";
$SecureDvtkntype="";
$SecureSv1="";
$SecureSv2="";
$SecureSv3="";

//アプリごとに読み込む初期データが違います
if ($Applino == "1"){
	//育てゲーム

	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7030.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7030_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}


}
if ($Applino == "2"){
	//めくりっこ！

	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7031.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7031_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}

}
if ($Applino == "3"){
	//めくりっこ！すーぱー！
	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7032.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7032_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}
}
if ($Applino == "4"){
	//クイズ
	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7033.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7033_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}

}
if ($Applino == "5"){
	//パネラー
	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7034.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7034_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}

}
if ($Applino == "6"){
	//かけっこ！
	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7035.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7035_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}

}
if ($Applino == "7"){
	//世直し旅

	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7036.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7036_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}

}
if ($Applino == "8"){
	//ビンゴ
	require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7037.php");

	$PistrMEMBID = $MembID;
	SQL_CHK_ANM7037_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{

		$ref = mysql_fetch_array($sth);
		$SecureDvtkn=$ref['DVTKN'];
		$SecureDvtkntype=$ref['DVTKNTYPE'];
		$SecureSv1=$ref['SV1'];
		$SecureSv2=$ref['SV2'];
		$SecureSv3=$ref['SV3'];
	}
}



?>
