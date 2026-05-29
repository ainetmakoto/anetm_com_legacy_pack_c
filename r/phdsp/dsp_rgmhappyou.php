<?php
//sc=dsp_rgmmainmenu
//発表画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");

//require_once("./phdsp/chk_logindata.php");

//require_once("./phdsp/chk_bingodata.php");


$rankhtmlbody = '';


//$htmlbody .= $Hname."様<br />\n";

//	$PistrMOSTS=$PCMOFLG_02;
//	SQL_CHK_6970_MOSTSDESCODERID($PiobjRDB_Database);


//$Serchym='201312';

if (strlen($Serchym) == 0){

//echo '先月 => '. date('m', strtotime(date('Y-m-1').' -1 month')) .'<br>';
//echo '今月 => '. date('m') .'<br>';
//echo '翌月 => '. date('m', strtotime(date('Y-m-1').' +1 month')) .'<br>';


	$Serchym = date('Ym', strtotime(date('Y-m-1').' -1 month'));
}



$Strymdhead=substr($Serchym,0,4).'年'.substr($Serchym,4,2).'月度';

$rankhtmlbody .= "<font color=#9966ff>\n";

$rankhtmlbody .= $Strymdhead." 月間ＢＰランキング当選者の発表<br>\n";
$rankhtmlbody .= "</font>\n";

$rankhtmlbody .= "<br><b>等賞 当選者 当選者のコメント</b><hr color=#6633FF>\n";

//	$PistrKENSAK= "MOSTS = '4'";
	$PistrKENSAK= "ODERID Like '".$Serchym."%'";
	$PistrGROUPBY='';
	$PistrORDERBY=" ODERID desc ";
	$PistrLIMIT='';
	SQL_CHK_RGM6970_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	$sthu = $sth;

	if ($intRet == 0){
//		print "            <p>ご当選履歴はありません。</p>\n";
	}else{


		while($ref = mysql_fetch_array($sthu)) {


			$r++;

	        	$OderID = $ref['ODERID'];
	        	$SeqID = $ref['SEQID'];
	        	$Vp = $ref['VP'];
	        	$Mosts = $ref['MOSTS'];
	        	$Tkrvpnam = $ref['TKRVPNAM'];
	        	$Trkymd = $ref['TRKYMD'];
	        	$Trktim = $ref['TRKTIM'];
	        	$MembID = $ref['MEMBID'];

			//$PistrTAGSTR = $Tkrvpnam;
			//COV_TAGSTR();
			//$TTkrvpnam=$PistrTAGSTR;
			$TTkrvpnam=COV_TAGSTR($Tkrvpnam);

			$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';


			//ここで一旦、ログインできるか確認する
			//引数に値をセット
			$PistrMEMBID = $MembID;		  
			//メンバーＩＤのチェック
//			SQL_CHK_6010_MEMBIDALLSTS($PiobjRDB_Database);
			SQL_CHK_RGM6010_MEMBIDALLSTS($PiobjRDB_Database);

		    	$Loginymd = $year.$mon.$mday;
		    	$Logintim = $hour.':'.$min.':'.$sec;

			if ($intRet == 0){

			}else{

				$ref = mysql_fetch_array($sth);

		        	$Email = $ref['EMAIL'];
		        	$Hname = $ref['HNAME'];
		        	$Pass = $ref['PASS'];
		        	$Ybnno = $ref['YBNNO'];
		        	$AdrkenID = $ref['ADRKENID'];
		        	$Gp = $ref['GP'];
		        	$Vp = $ref['VP'];
		        	$Birthdaynen = $ref['BIRTHDAYNEN'];
		        	$MonthID = $ref['MONTHID'];
		        	$DayID = $ref['DAYID'];
		        	$SexID = $ref['SEXID'];
		        	$SyokuID = $ref['SYOKUID'];
		        	$JyusyoID = $ref['JYUSYOID'];
		        	$SyID = $ref['SYID'];
		        	$Imode = $ref['IMODE'];
		        	$OyamembID = $ref['OYAMEMBID'];

			       	$Login = $ref['LOGIN'];
			       	$Nkyymd = $ref['NKYYMD'];
			       	$Nkytim = $ref['NKYTIM'];

		        	$Cmpname = $ref['CMPNAME'];
		        	$Cmpnamef = $ref['CMPNAMEF'];

		        	$Simei = $ref['SIMEI'];
		        	$Simeif = $ref['SIMEIF'];
		        	$Adrsi = $ref['ADRSI'];
		        	$Jtelno = $ref['JTELNO'];
		        	$Faxno = $ref['FAXNO'];

			}


			//ヘッダ
			$r++;
			$Vmail = '';

			$PistrODERID = $OderID;		  
			$PistrSEQID = $SeqID;		  
//			SQL_CHK_6972_ODERIDSEQID($PiobjRDB_Database);
			$PistrKENSAK = " ODERID ='".$OderID."' ";
			$PistrKENSAK .= " and SEQID ='".$SeqID."' ";
			$PistrGROUPBY='';
			$PistrORDERBY=' ODERID,SEQID,MELMAGSEQ';
			$PistrLIMIT='';
			SQL_CHK_RGM6972_ALLKENSAK($PiobjRDB_Database);
			$PistrKENSAK='';
			$PistrGROUPBY='';
			$PistrORDERBY='';
			$PistrLIMIT='';
			$Kair=0;
			while($ref = mysql_fetch_array($sth)) {

				$Kair++;
				if ($Kair == 1){
				}else{
					//$Vmail .= "\n";
				}
		
			       	$Melmagx = $ref['MELMAGX'];
				$Vmail .= "$Melmagx";

			}


			$Melmagx=$Vmail;

			//$PistrTAGSTR2 = $Melmagx;
			//COV_TAGSTR2();
			//$TMelmagx=$PistrTAGSTR2;
			$TMelmagx=COV_TAGSTR2($Melmagx);

			$TZMelmagx=$TMelmagx;

			//$rankhtmlbody .= "<hr>\n";

			$rankhtmlbody .= "<b>".$TTkrvpnam."</b><br><br>\n";

			//if ($TMelmagx){
			//}
			$rankhtmlbody .= $TZMelmagx."\n";
			$rankhtmlbody .= "<br>\n";
			if ($Mosts == '4'){
				$rankhtmlbody .= "<font color=#0000ff>発送済み</font>\n";
			}else if ($Mosts == '2'){
				$rankhtmlbody .= "<font color=#0000ff>発送準備中</font>\n";
				//$rankhtmlbody .= "<font color=#0000ff>発送済み</font>\n";
			}else{
				$rankhtmlbody .= "<font color=#ff0000>送付先確認中</font>\n";
			}
			$rankhtmlbody .= "<hr color=#6633FF>\n";


		}

//		print "</table> \n";

	}


/////////////



$htmlbody .= $rankhtmlbody."<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "<a href=\"".$PCPHPNAME_00."?SC=dsp_rgmhappyoulist\"><b>★過去の歴代当選者！を見る</b></a><br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";

$htmlbody .= "<br />\n";
$htmlbody .= "賞品は毎月月末に発送致します。<br />\n";

$htmlbody .= "<a href=\"index.php\">\n";
$htmlbody .= "詳しくは、こちらをご覧ください。\n";
$htmlbody .= "</a>\n";

$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";

///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;


?>
