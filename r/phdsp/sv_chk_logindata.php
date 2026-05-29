<?php
//sc=sv_chk_logindata
//ログイン時のデータ

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6050.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6066.php");

/////////////

require_once("./phdsp/sv_chk_secure.php");

	$PistrMEMBID=$MembID;
	SQL_CHK_RGM6066_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
		$FMEICnt='0';
	}else{

		$ref = mysql_fetch_array($sth);
	       	$FMEICnt = $ref['CNT'];
	}




	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_RGM6050_SUMMEMBIDMEMBIDTRKYM($PiobjRDB_Database);
	if ($intRet == 0){
		$GetMonGp = 0;
	}else{
		$ref = mysql_fetch_array($sth);
		$GetMonGp = $ref['SUMGETGP'];
	}



	$PistrOYAMEMBID=$MembID;
	SQL_CHK_RGM6010_MEMBIDREQMEMBID($PiobjRDB_Database);
	if ($intRet >= 0){
		$Oyacnt = $intRet;
	}else{
		$Oyacnt = 0;
	}


//ログインしていれば、宛名不明の対応としないようにする
	if ($FMEICnt >0){

		//宛名不明テーブルから削除します。
		SQL_DEL_RGM6066_UNIQKEY($PiobjRDB_Database);

	}

//ランキングデータ


require_once("./phdsp/sv_chk_bingodata.php");


$htmlbodylist .= "<hname>".$Hname."</hname>";
$htmlbodylist .= "<email>".$Email."</email>";
$htmlbodylist .= "<fmeicnt>".$FMEICnt."</fmeicnt>";
$htmlbodylist .= "<getmongp>".$GetMonGp."</getmongp>";
$htmlbodylist .= "<oyacnt>".$Oyacnt."</oyacnt>";
$htmlbodylist .= "<gp>".$Gp."</gp>";
$htmlbodylist .= "<vp>".$Vp."</vp>";


require_once("./phdsp/sv_retxml.php");
echo sv_retxml($htmlbodylist,$tokenerr,"","");




?>
