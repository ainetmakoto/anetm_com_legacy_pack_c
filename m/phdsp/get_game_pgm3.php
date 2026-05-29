<?php
//sc=dsp_membtrkupd
//登録情報変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33510.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33520.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33530.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33540.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33560.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33562.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33570.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33572.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPG33574.php");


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
		SQL_CHK_PG33510_PGMID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$PgmID = $ref['PGMID'];
		       	$Pgmnam = $ref['PGMNAM'];
		       	$StageID = $ref['STAGEID'];
		       	$QuizID = $ref['QUIZID'];

		}


		$PistrSTAGEID=$StageID;
		SQL_CHK_PG33560_STAGEID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$StageID = $ref['STAGEID'];
		       	$Stagenam = $ref['STAGENAM'];

		}

/*
		$PistrTAGSTR = $Stagenam;
		COV_TAGSTR();
		$TStagenam=$PistrTAGSTR;
*/

		$TStagenam=COV_TAGSTR($Stagenam);


		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_PG33530_PGMIDMEMBID($PiobjRDB_Database);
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
###さらに、ツクル君のコインを持っていると、発動します！
		$Ccoin1=0;
		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3000;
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
		$PistrGETCOINID=$PCCOINID_3002;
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
		$PistrGETCOINID=$PCCOINID_3003;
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
		$PistrGETCOINID=$PCCOINID_3004;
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


###さらに、ツクル君のコインを持っていると、発動します！
		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3001;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow2=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow2 = $ref['GETCOINZANNOW'];
		}

		if ($Getcoinzannow2 > 0){
			###$Ksanmsg = "コイン発動<br>\n";
			$Ccoin2=1;
		}else{
			$Ccoin2=0;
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
		$Vallist .= "&KUROSU=$Kurosu";
		$Vallist .= "&SIROSU=$Sirosu";
		$Vallist .= "&HAISU=$Haisu";
		$Vallist .= "&T3SU=$T3su";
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
		$Vallist .= "&CCOIN2=$Ccoin2";	##パーフェクトチャンス


		$Vallist .= "&GP=$Gp";
		$Vallist .= "&UHNAME=$UHname";

		##日付の末尾が奇数のときは、配列を入れ替えます
		$mdayflg=substr($mday,1,1);
		if ($mdayflg >5){
			$Stagetypekbn=0;
		}else{
			$Stagetypekbn=1;
		}

##$StageID='110';

		##ステージ

		$r=0;
		$PistrSTAGEID = $StageID;
		SQL_CHK_PG33562_STAGEIDALL($PiobjRDB_Database);
		while($ref = mysql_fetch_array($sth)) {

		       	$VFid = $ref['FID'];
		       	$VFidn = $ref['FIDN'];
		       	$VFidh = $ref['FIDH'];

			##配列を入れ替えるパターン
			if ($Stagetypekbn == 1){
				if ($VFidn == 1){
					$VFidn=2;
				}else if ($VFidn == 2){
					$VFidn=1;
				}
			}



			//アプリでは、灰は３
			if ($VFidn == 4){
				$VFidn=3;
			}
			//アプリでは、灰は３

			$r++;

			#if ($VFid == 17 or $VFid == 25 or $VFid == 30 or $VFid == 38){
			#	$VFidn=4;
			#}

			if ($VFidn == 1){
				$Kurosu++;
			}
			if ($VFidn == 2){
				$Sirosu++;
			}

			$Vallist .= "&FID$VFid=$VFidn";

			$xmldatamm .= "<fid$VFid>";
			$xmldatamm .= "$VFidn";
			$xmldatamm .= "</fid$VFid>";

		}


		#メッセージの総数
		$Vallist .= "&MSGNAMR=64";

		$xmldatamm .= "<msgnamr>";
		$xmldatamm .= "64";
		$xmldatamm .= "</msgnamr>";

		$r=0;
		$PistrQUIZID = $QuizID;
		SQL_CHK_PG33572_QUIZIDALL($PiobjRDB_Database);
		while($ref = mysql_fetch_array($sth)) {

		       	$VFid = $ref['FID'];
		       	$VFidn = $ref['FIDN'];
		       	$VFidh = $ref['FIDH'];


			$r++;
			$Vallist .= "&FIDQ$VFid=$VFid";

			$xmldatamm .= "<fidq$VFid>";
			$xmldatamm .= "99";
			$xmldatamm .= "</fidq$VFid>";


		}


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
