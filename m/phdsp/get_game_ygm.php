<?php
//sc=dsp_membtrkupd
//登録情報変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3510.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3520.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3530.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3540.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3560.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3562.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3570.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3572.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLYGM3574.php");


$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");

///////////////////////////////////////////////////




///////////////////////////////////////////////////



		#検索を実行して値を取得します
		$PistrMEMBID=$MembID;
		SQL_CHK_ANM6010_MEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		#メンバー該当なし

		       	$MembID = '';
		       	$Email = '';
		       	$UHname = '';
		       	$Login = '';
		       	$Membsts = '';
		       	$Ybnno = '';
		       	$Gp = '';

		       	$Hemail = '';

		}else{
		#検索ＯＫ

			$ref = mysql_fetch_array($sth);

		       	$MembID = $ref['MEMBID'];
		       	$Email = $ref['EMAIL'];
		       	$UHname = $ref['HNAME'];
		       	$Login = $ref['LOGIN'];
		       	$Membsts = $ref['MEMBSTS'];
		       	$Ybnno = $ref['YBNNO'];
		       	$Gp = $ref['GP'];

		       	$Hemail = $ref['HEMAIL'];


		}




##それぞれの件数を取り出しセットする


		$PistrPGMID=$PgmID;
		SQL_CHK_YGM3510_PGMID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$PgmID = $ref['PGMID'];
		       	$Pgmnam = $ref['PGMNAM'];
		       	$StageID = $ref['STAGEID'];
		       	$QuizID = $ref['QUIZID'];

		}


		$PistrSTAGEID=$StageID;
		SQL_CHK_YGM3560_STAGEID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$StageID = $ref['STAGEID'];
		       	$Stagenam = $ref['STAGENAM'];

		}

		$PistrTAGSTR = $Stagenam;
		COV_TAGSTR();
		$TStagenam=$PistrTAGSTR;




		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_YGM3530_PGMIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		#レースは、行われていない
			$Fidkitaigp = 0;

		       	$Kurosu = 0;
		       	$Sirosu = 0;
		       	$Haisu = 0;
		       	$T3su = 0;
		       	$Allsu = 0;
		       	$Winkoma = 0;
		       	$Quizcnt = 0;

		       	$Trysu = 0;
		       	$Oksu = 0;
		       	$Ngsu = 0;
		       	$Gpoz = 0;

		       	$Randval = '';

		       	$Login = '';
		       	$Dataflg = '';
		       	$Trkymd = '';
		       	$Trktim = '';

			$Kaiquiz=0;

		}else{
		#レースが行われていた。
			$ref = mysql_fetch_array($sth);

		       	$Fidkitaigp = $ref['FIDKITAIGP'];
		
		       	$Kurosu = $ref['KUROSU'];
		       	$Sirosu = $ref['SIROSU'];
		       	$Haisu = $ref['HAISU'];
		       	$T3su = $ref['T3SU'];
		       	$Allsu = $ref['ALLSU'];
		       	$Winkoma = $ref['WINKOMA'];
		       	$Quizcnt = $ref['QUIZCNT'];

		       	$Trysu = $ref['TRYSU'];
		       	$Oksu = $ref['OKSU'];
		       	$Ngsu = $ref['NGSU'];
		       	$Gpoz = $ref['GPOZ'];

		       	$Randval = $ref['RANDVAL'];

		       	$Login = $ref['LOGIN'];
		       	$Dataflg = $ref['DATAFLG'];
		       	$Trkymd = $ref['TRKYMD'];
		       	$Trktim = $ref['TRKTIM'];

		       	$Kaiquiz = $ref['KAIQUIZ'];

		}

		$QuizID=$Kaiquiz;



##コインのボーナス情報

###さらに、ツクル君のコインを持っていると、発動します！
		$Ccoin1=0;
		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_6000;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}

		if ($Getcoinzannow > 0){
			$Ccoin1=2;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_6001;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=5;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_6002;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=10;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_6003;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=50;
		}


#$Tamago=0;
#$Tamagokaisu=0;

		if ($Hname == ''){
			$Hname ='？';
		}


$xmldatamm='';

		$Vallist ='';
		$Vallist .= "PGMID=$PgmID";
		$Vallist .= "&SEQID=$SeqID";
		$Vallist .= "&MEMBID=$MembID";
		$Vallist .= "&HNAME=$Hname";
		$Vallist .= "&QUIZID=$QuizID";
		$Vallist .= "&STAGEID=$StageID";
		$Vallist .= "&STAGENAM=$Stagenam";
		$Vallist .= "&TRYSU=$Trysu";
		$Vallist .= "&OKSU=$Oksu";
		$Vallist .= "&NGSU=$Ngsu";
		$Vallist .= "&GPOZ=$Gpoz";
		$Vallist .= "&ALLSU=$Allsu";
		$Vallist .= "&WINKOMA=$Winkoma";
		$Vallist .= "&QUIZCNT=$Quizcnt";
		$Vallist .= "&HCNT=$Hcnt";
		$Vallist .= "&FIDKITAIGP=$Fidkitaigp";
		$Vallist .= "&MAXHCNT=$Maxhcnt";
		$Vallist .= "&RANDVAL=$Randval";
		$Vallist .= "&DATAFLG=$Dataflg";
		$Vallist .= "&TRKYMD=$Trkymd";
		$Vallist .= "&TRKTIM=$Trktim";
		$Vallist .= "&CCOIN1=$Ccoin1";	##ボーナス２倍

		$Vallist .= "&GP=$Gp";
		$Vallist .= "&UHNAME=$UHname";

#		##ステージ
#
#		$r=0;
#		$PistrSTAGEID = $StageID;
#		SQL_CHK_3562_STAGEIDALL();
#		while($ref = mysql_fetch_array($sth)) {
#
#		       	$VFid = $ref['FID'};
#		       	$VFidn = $ref['FIDN'};
#		       	$VFidh = $ref['FIDH'};
#
#
#			$r++;
#			$Vallist .= "&FID$VFid=$VFidn";
#
#		}
#
#
#		#メッセージの総数
#		$Vallist .= "&MSGNAMR=64";

/*

		$r=0;
		$PistrQUIZID = $QuizID;
		SQL_CHK_YGM3572_QUIZIDALL($PiobjRDB_Database);
		while($ref = mysql_fetch_array($sth)) {

		       	$VFid = $ref['FID'];
		       	$VFidn = $ref['FIDN'];
		       	$VFidh = $ref['FIDH'];


			$r++;
			$Vallist .= "&FIDQ$VFid=$VFid";

		}

*/

		#メッセージの総数
		####$Vallist .= "&MSGNAMR=$r";


//		print "$Vallist";

//echo $Vallist;


///////////////////////////////////////////////////////////////////////////


//echo $htmldatas ;




//返却

$retstr='ok';

$xmldata = '';

$xmldata .= "<data>";
$xmldata .= "<ret>";
$xmldata .= $retstr;
$xmldata .= "</ret>";
$xmldata .= "<content>";

$xmldata .= "<pgmid>";
$xmldata .= "$PgmID";
$xmldata .= "</pgmid>";
$xmldata .= "<seqid>";
$xmldata .= "$SeqID";
$xmldata .= "</seqid>";
$xmldata .= "<membid>";
$xmldata .= "$MembID";
$xmldata .= "</membid>";
$xmldata .= "<hname>";
$xmldata .= "$Hname";
$xmldata .= "</hname>";
$xmldata .= "<quizid>";
$xmldata .= "$QuizID";
$xmldata .= "</quizid>";
$xmldata .= "<stageid>";
$xmldata .= "$StageID";
$xmldata .= "</stageid>";
$xmldata .= "<stagenam>";
$xmldata .= "$Stagenam";
$xmldata .= "</stagenam>";
$xmldata .= "<kurosu>";
$xmldata .= "$Kurosu";
$xmldata .= "</kurosu>";
$xmldata .= "<sirosu>";
$xmldata .= "$Sirosu";
$xmldata .= "</sirosu>";
$xmldata .= "<haisu>";
$xmldata .= "$Haisu";
$xmldata .= "</haisu>";
$xmldata .= "<t3su>";
$xmldata .= "$T3su";
$xmldata .= "</t3su>";
$xmldata .= "<allsu>";
$xmldata .= "$Allsu";
$xmldata .= "</allsu>";
$xmldata .= "<winkoma>";
$xmldata .= "$Winkoma";
$xmldata .= "</winkoma>";
$xmldata .= "<quizcnt>";
$xmldata .= "$Quizcnt";
$xmldata .= "</quizcnt>";
$xmldata .= "<hcnt>";
$xmldata .= "$Hcnt";
$xmldata .= "</hcnt>";
$xmldata .= "<fidkitaigp>";
$xmldata .= "$Fidkitaigp";
$xmldata .= "</fidkitaigp>";
$xmldata .= "<maxhcnt>";
$xmldata .= "$Maxhcnt";
$xmldata .= "</maxhcnt>";
$xmldata .= "<randval>";
$xmldata .= "$Randval";
$xmldata .= "</randval>";
$xmldata .= "<dataflg>";
$xmldata .= "$Dataflg";
$xmldata .= "</dataflg>";
$xmldata .= "<trkymd>";
$xmldata .= "$Trkymd";
$xmldata .= "</trkymd>";
$xmldata .= "<trktim>";
$xmldata .= "$Trktim";
$xmldata .= "</trktim>";
$xmldata .= "<ccoin1>";
$xmldata .= "$Ccoin1";
$xmldata .= "</ccoin1>";
$xmldata .= "<ccoin2>";
$xmldata .= "$Ccoin2";
$xmldata .= "</ccoin2>";
$xmldata .= "<gp>";
$xmldata .= "$Gp";
$xmldata .= "</gp>";
$xmldata .= "<uhname>";
$xmldata .= "$UHname";
$xmldata .= "</uhname>";

$xmldata .= $xmldatamm;


$xmldata .= "</content>";
$xmldata .= "</data>";


echo $xmldata;

exit;
?>
