<?php
//sc=dsp_secure
//セキュリティチェック

/////////////

$Hname = $_SESSION['HNAME'];
$MembID = $_SESSION['MEMBID'];
$XNkyymd = $_SESSION['XNYMD'];
$XNkytim = $_SESSION['XNTIM'];

	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  

//echo "_SESSION['HNAME']=".$_SESSION['HNAME']."<br>\n";
//echo "_SESSION['MEMBSTS']=".$_SESSION['MEMBID']."<br>\n";
//echo "_SESSION['NKYYMD']=".$_SESSION['XNYMD']."<br>\n";
//echo "_SESSION['NKYTIM']=".$_SESSION['XNTIM']."<br>\n";

//チェック

	CHK_RGMMEMB($PiobjRDB_Database);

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

$SecureDvtkn=$ref['DVTKN'];
$SecureDvtkntype=$ref['DVTKNTYPE'];
$SecureSv1=$ref['SV1'];
$SecureSv2=$ref['SV2'];
$SecureSv3=$ref['SV3'];



?>
