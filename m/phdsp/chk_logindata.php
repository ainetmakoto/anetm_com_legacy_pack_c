<?php
//sc=chk_logindata
//ログイン時のデータ

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6050.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6066.php");

/////////////


	$PistrMEMBID=$MembID;
	SQL_CHK_ANM6066_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
		$FMEICnt='0';
	}else{

		$ref = mysql_fetch_array($sth);
	       	$FMEICnt = $ref['CNT'];
	}




	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_ANM6050_SUMMEMBIDMEMBIDTRKYM($PiobjRDB_Database);
	if ($intRet == 0){
		$GetMonGp = 0;
	}else{
		$ref = mysql_fetch_array($sth);
		$GetMonGp = $ref['SUMGETGP'];
	}



	$PistrOYAMEMBID=$MembID;
	SQL_CHK_ANM6010_MEMBIDREQMEMBID($PiobjRDB_Database);
	if ($intRet >= 0){
		$Oyacnt = $intRet;
	}else{
		$Oyacnt = 0;
	}


//ログインしていれば、宛名不明の対応としないようにする
	if ($FMEICnt >0){

		//宛名不明テーブルから削除します。
		SQL_DEL_ANM6066_UNIQKEY($PiobjRDB_Database);

	}

//ランキングデータ




?>
