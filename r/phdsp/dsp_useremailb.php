<?php
//sc=dsp_useremailb
//メール画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGMUEM6080.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGMUEM6081.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");
require_once("./phdsp/cov_webmail.php");



$htmlbody .= $Hname."様<br />\n";

	$OderID=$AC;
	$htmlbody .= "本日受信分は、明日まで閲覧できます。<br>\n";
	$htmlbody .= "お早めにご確認されてください。（内容は、メールでお送りしているものとまったく同じです。）<br>\n";

	$PistrODERID=$OderID;
//	SQL_CHK_RGMUEM6080_ODERID($PiobjRDB_Database);

$PistrKENSAK=" ODERID = '".$OderID."'";
$PistrGROUPBY='';
$PistrORDERBY='';
$PistrLIMIT='';
	SQL_CHK_RGMUEM6080_ALLKENSAK($PiobjRDB_Database);
$PistrKENSAK='';
$PistrGROUPBY='';
$PistrORDERBY='';
$PistrLIMIT='';
	$sthm = $sth;

	$r=0;

	if ($intRet == 0){

	        $htmlbody .= "<p align=center><font size=3 ><font color=#0000FF><b>すでに、そのメールは削除されています</b></font></font></p>\n";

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

		$ref = mysql_fetch_array($sthm);

        	$OderID = $ref['ODERID'];
        	$Emsubject = $ref['EMSUBJECT'];
        	$Nkyymd = $ref['NKYYMD'];
        	$Nkytim = $ref['NKYTIM'];

		$TEmsubject=COV_TAGSTR($Emsubject);


		$VStrymd=$Nkyymd;
		$VStrtim=$Nkytim;

		//年月日を分割して、入力させます。
		$VStrymdnen=substr($VStrymd,0,4);
		$VStrymdmon=substr($VStrymd,4,2);
		$VStrymdday=substr($VStrymd,6,2);

		$Strymdday1=$VStrymdday+0;
		$Strymdmon1=$VStrymdmon+0;
		$Strymdnen1=$VStrymdnen+0;

		//$Strweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Strymdnen1,$Strymdmon1,$Strymdday1)];
		$Strweek=getDayOfWeek( ($VStrymdnen1."-".$VStrymdmon1."-".$VStrymdday1) );

		$htmlbody .= " <tr height=\"50\"> \n";
		$htmlbody .= " <td bgcolor=\"$Mbgcolor\" > \n";
		$htmlbody .= " <font color=\"$MFfont\" size=\"3\"><b>$VStrymdnen/$VStrymdmon/$VStrymdday($Strweek) $VStrtim</b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " <td> \n";
		$htmlbody .= "<font size=\"3\">$TEmsubject</font>\n";
		$htmlbody .= " </td> \n";

		$htmlbody .= " </tr> \n";
		$htmlbody .= "</table> \n";



		//前回のネットコネクションの内容をい取得（ネットコネクション配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_RGMUEM6081_ODERID($PiobjRDB_Database);

		$Kair=0;
		while($ref = mysql_fetch_array($sth)) {

			$Kair++;
			if ($Kair == 1){
			}else{
				//$Vmail .= "\n";
				$Vmail .= " ";
			}

		       	$Melmagx = $ref['EMMELMAGX'];
			$Vmail .= "$Melmagx";

		}

		//$PistrTAGSTR = $Vmail;
		//COV_TAGSTR();
		//$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;

		$TMelmagx = $Melmagx;
		//COV_TAGSTR2();
		//$TMelmagx=$PistrTAGSTR2;

		//COV_WEBMAIL();
		$TMelmagx=cov_webmail($TMelmagx);

		$htmlbody .= "<table width=\"320\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009966 bgcolor=\"#FFFFFF\" > \n";
		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#009966 width=\"100%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>本文 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " </tr> \n";

		//$htmlbody .= " <td> \n";
		//$htmlbody .= "<textarea name=\"MELMAGX\" cols=\"80\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea>\n";
		//$htmlbody .= " </td> \n";
		$htmlbody .= " <tr> \n";

		$htmlbody .= "<td >\n";
		//$htmlbody .= "<font size=\"1\" face=\"ＭＳ ゴシック\"  color=$MBfont  style=\"font-family:monospace;\"> \n";
		//$htmlbody .= "<font size=\"1\" face=\"ＭＳ ゴシック\"  color=$MBfont  > \n";

//		$htmlbody .= "<font  style=\"font-family:monospace;font-size:8px;\"> \n";


//
		$htmlbody .= "<pre  style=\"font-family:monospace;font-size:8px;\"> \n";
//		$htmlbody .= "<pre  style=\"font-family:HiraKakuProN-W3;font-size:8px;\"> \n";
//		$htmlbody .= "<pre  style=\"font-family:HiraKakuProN-W3,Consolas, 'Courier New', Courier, Monaco, monospace;font-size:8px;\"> \n";

//		$htmlbody .= "<pre  style=\"font-family:\"Courier\", monospace;font-size:8px;\"> \n";

		$htmlbody .= "$TMelmagx<br>\n";
		$htmlbody .= "</pre>\n";

//		$htmlbody .= "</font>\n";
		$htmlbody .= "</td>\n";

		$htmlbody .= " </tr> \n";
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
