<?php
//sc=dsp_rgmhappyoulist
//発表画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");

//require_once("./phdsp/chk_logindata.php");

//require_once("./phdsp/chk_bingodata.php");


$rankhtmlbody = '';


//select substring(ODERID,1,6) as YM,count(*) from ANM_GPODERID_MSI group by YM;

//	$PistrKENSAK= "MOSTS < '4'";
//	$PistrKENSAK= "ODERID Like '".$Serchym."%'";
	$PistrKENSAK= " DATAFLG<>'30'";
	$PistrKENSAK.= " and ODERID>'2002120120021231'";
//	$PistrGROUPBY=' substring(ODERID,1,6) as YM,count(*) as C1';
//	$PistrGROUPBY=' substring(ODERID,1,16) as YM,count(*) as C1';
//	$PistrORDERBY=" YM desc ";
	$PistrGROUPBY=' ODERID';
	$PistrORDERBY=" ODERID desc ";
	$PistrLIMIT='';
	SQL_CHK_ANM6970_ALLKENSAK($PiobjRDB_Database);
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

	        	//$Ya = $ref['YA'];
	        	//$C1 = $ref['C1'];
	        	$Ya = $ref['ODERID'];
	        	//$C1 = $ref['C1'];


			$Stry=substr($Ya,0,4).'年度';
			$Strym=substr($Ya,0,4).'年'.substr($Ya,4,2).'月度';

			$Strymd=substr($Ya,0,4).'.'.substr($Ya,4,2).'.'.substr($Ya,6,2);
			$Endymd=substr($Ya,8,4).'.'.substr($Ya,12,2).'.'.substr($Ya,14,2);

			//月が違うときは、年間なのでオーナープレゼントになります。
			if (substr($Ya,4,2) == substr($Ya,12,2)){
				$Tkrvpnam = $Strym."当選者"."(".$Strymd."～月末まで)月間プレゼント";
			}else{
				$Tkrvpnam = $Stry."当選者"."(".$Strymd."～".$Strymd.")オーナープレゼント";
			}

			$TTkrvpnam=COV_TAGSTR($Tkrvpnam);

			//$rankhtmlbody .= "<b>".$TTkrvpnam."</b><br><br>\n";

			//if ($TMelmagx){
			//}


			$rankhtmlbody .= "<a href=\"".$PCPHPNAME_00."?SC=dsp_rgmhappyou&SERCHYM=".$Ya."\"><b>".$TTkrvpnam."</b></a>\n";
			$rankhtmlbody .= "<hr color=#6633FF>\n";

			
		}

//		print "</table> \n";

	}


/////////////



$htmlbody .= $rankhtmlbody."<br />\n";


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
