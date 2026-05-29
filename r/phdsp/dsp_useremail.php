<?php
//sc=dsp_useremail
//メール画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGMUEM6080.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";



	$htmlbody .= "本日受信分は、明日まで閲覧できます。<br>\n";
	$htmlbody .= "お早めにご確認されてください。（内容は、メールでお送りしているものとまったく同じです。）<br>\n";

	$PistrMEMBID=$MembID;
	//SQL_CHK_UEM6080_MEMBID();
//	SQL_CHK_UEM6080_MEMBIDYMDTIM($PiobjRDB_Database);
	
	$PistrKENSAK="MEMBID='".$MembID."'";
	$PistrGROUPBY="";
	$PistrORDERBY="TRKYMD desc,TRKTIM desc";
	$PistrLIMIT="";
	SQL_CHK_RGMUEM6080_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK="";
	$PistrORDERBY="";
	$sthm = $sth;

	$r=0;

	if ($intRet == 0){
	}else{


		$htmlbody .= "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009966 bgcolor=\"#FFFFFF\" > \n";
		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#009966 width=\"30%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>受信日時 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " <td align=center bgcolor=#009966 width=\"70%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>件名 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " </tr> \n";

		while($ref = mysql_fetch_array($sthm)) {

	        	$OderID = $ref['ODERID'];
	        	$Emsubject = $ref['EMSUBJECT'];
	        	$Nkyymd = $ref['NKYYMD'];
	        	$Nkytim = $ref['NKYTIM'];

			$TEmsubject=COV_TAGSTR($Emsubject);


			$VStrymd=$Nkyymd;
			$VStrtim=$Nkytim;

			$RColormod = '';
			$RColormodSub = '';

			//年月日を分割して、入力させます。
			$VStrymdnen=substr($VStrymd,0,4);
			$VStrymdmon=substr($VStrymd,4,2);
			$VStrymdday=substr($VStrymd,6,2);

			$Strymdday1=$VStrymdday+0;
			$Strymdmon1=$VStrymdmon+0;
			$Strymdnen1=$VStrymdnen+0;

			//$Strweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Strymdnen1,$Strymdmon1,$Strymdday1)];
			$Strweek=getDayOfWeek( ($VStrymdnen1."-".$VStrymdmon1."-".$VStrymdday1) );




			$htmlbody .= " <tr height=\"50\" onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\' $RColormod> \n";
			$htmlbody .= " <td bgcolor=\"$Mbgcolor\" > \n";
			$htmlbody .= " <font color=\"$MFfont\" size=\"3\"><b>".$VStrymdnen."/".$VStrymdmon."/".$VStrymdday."(".$Strweek.")".$VStrtim."</b></font>\n";
			$htmlbody .= " </td> \n";
			$htmlbody .= " <td> \n";
			$htmlbody .= "<a href=\"$PCPHPNAME_00?SC=dsp_useremailb&AC=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\">$TEmsubject</font></a>\n";
			$htmlbody .= " </td> \n";

			$htmlbody .= " </tr> \n";



		}


		$htmlbody .= "</table> \n";

	}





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
