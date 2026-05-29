<?php
//sc=sv_chk_secure
//セキュリティチェック

/////////////

$Hname = $_SESSION['HNAME'];
$MembID = $_SESSION['MEMBID'];
$XNkyymd = $_SESSION['XNYMD'];
$XNkytim = $_SESSION['XNTIM'];

$PistrMEMBID = $MembID;		  
$PistrNKYYMD = $XNkyymd;		  
$PistrNKYTIM = $XNkytim;		  



//チェック

if (SV_CHK_ANMMEMB($PiobjRDB_Database)){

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


}else{



	require_once("./phdsp/sv_retxml.php");
	echo sv_retxml("","","secure error","9000");
	exit;

}





//チェックします
function SV_CHK_ANMMEMB($p_dbobj) {

//SQL ロード
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLANM6010.php';
require_once("$sqlphp");


	$InputErrMsg3="";
	SQL_CHK_ANM6010_MEMBIDNKYYMDNKYTIM($p_dbobj);
	if ($GLOBALS['intRet'] == 0){
	//メンバー該当なし
		return FALSE;
	}
	return TRUE;
}




?>
