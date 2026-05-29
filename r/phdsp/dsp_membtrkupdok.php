<?php
//sc=dsp_membtrkupdok
//“o˜^î•ñ•ÏXŠ®—¹‰æ–Ê‚ð•\Ž¦

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6013.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6017.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6037.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLADP6010.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_membdatains.php");

require_once("./phdsp/chk_secure.php");


	//ƒ[ƒ‹ƒAƒhƒŒƒX‚Ì‚Ý‚Å‚¨Žg‚¢‚Ìê‡‚ÍAGP‚ð10”{‚ÉƒAƒbƒv‚·‚é‚µ‚©‚¯‚Ö—U“±‚µ‚Ü‚·
	if($Regkbn == $PCREGKBNID_01){

		//³í‚È“o˜^‚ÖXV‚µ‚Ü‚·

		$Regkbn=$PCREGKBNID_00;
		SQL_UPD_RGM6010_REGKBN($PiobjRDB_Database);

		$PistrMEMBID=$MembID;
		$PistrMGZID=$PCMGZID_01;
		SQL_CHK_RGM6017_MEMBIDMGZID($PiobjRDB_Database);
		if ($intRet == 0){
		//V‹K’Ç‰Á‚·‚é
			$MgzID=$PCMGZID_01;
			SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);
		}



	}




require_once("./phdsp/dsp_rgmmainmenu.php");



/////////////



///////////////////////////////////////////////////////////////////////////


?>
