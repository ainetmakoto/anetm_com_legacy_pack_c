<?php
//sc=dsp_rgmmainmenu
//発表画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6050.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");


if ( strpos("data".$Email,"freeuser@anetm.com") >0){

	//$Hname='';
	$Email='未設定';
	$Pass='';

}


//require_once("./phdsp/chk_logindata.php");

//require_once("./phdsp/chk_bingodata.php");

	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_RGM6050_SUMMEMBIDMEMBIDTRKYM($PiobjRDB_Database);
	if ($intRet == 0){
		$GetMonGp = 0;
	}else{

		$ref = mysql_fetch_array($sth);
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref['SUMGETGP'];
	}

$rankhtmlbody = '';

$THname=COV_TAGSTR($Hname);

	$htmlbody .= "       <table border=1 width=\"320\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00FF00 align=\"center\" height=\"10\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" ><a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\">$THname </font></a></td>\n";
	$htmlbody .= "        </tr>\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\"><a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\">$Email </font></a></td>\n";
	$htmlbody .= "        </tr>\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><font size=\"2\"color=#FFFFFF>ＢＰ</font></td>\n";
//	$htmlbody .= "          <td width=\"50%\" height=\"5\"><a href=\"$PCPHPNAME_00?SC=dsp_gptoprank2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\">$Gp BP </font></a></td>\n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\">$Gp BP </font></td>\n";
	$htmlbody .= "        </tr>\n";

	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><font size=\"2\"color=#FFFFFF>ログイン</font></td>\n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\">$Login</td>\n";
	$htmlbody .= "        </tr>\n";






	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font></td>\n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\"><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></a></td>\n";
	$htmlbody .= "        </tr>\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	//$htmlbody .= "          <td width=\"50%\" height=\"5\"><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	if ($Nowrank == -2){
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています </b></font></a></td>\n";
	}else if ($Nowrank < 1){
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}

	$htmlbody .= "        </tr>\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>前回集計時順位 と BP</font> </td>\n";

	//$htmlbody .= "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">1000 位超過</font></td>\n";
	if ($Oldrank == -2){
		$htmlbody .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">集計しています</font></td>\n";
	}else if ($Oldrank < 1){
		$htmlbody .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">1000 位超過でした</font></td>\n";
	}else{
		$htmlbody .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">$Oldgp BPで $Oldrank 位でした</font></td>\n";
	}

	$htmlbody .= "        </tr>\n";

	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>前月集計時順位 と BP</font> </td>\n";

	//$htmlbody .= "          <td width=\"50%\" height=\"5\"><a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過</font></a></td>\n";
	if ($Zenrank == -2){
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">集計しています</font></a></td>\n";
	}else if ($Zenrank < 1){
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></a></td>\n";
	}else{
		$htmlbody .= "          <td width=\"50%\" ><a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">$Zengp BPで $Zenrank 位でした</font></a></td>\n";
	}

	$htmlbody .= "        </tr>\n";



	$htmlbody .= "      </table>\n";


	$htmlbody .= "\n";
	$htmlbody .= "       <table border=0 cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00FF00 align=\"right\" height=\"10\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td>\n";
	$htmlbody .= "$now 時点の情報です。\n";
	$htmlbody .= "          </td>\n";
	$htmlbody .= "        </tr> \n";
	$htmlbody .= "      </table>\n";

//////////////////////////////



	//$htmlbody .= $htmlheaddatas;








	$htmlbody .= "<br clear=all>\n";



	$htmlbody .= "<a href=\"smfgprankvw.htm\" target=\"_blank\"><font size=\"4\">今月の懸賞対象BPランキングTOP300</font></a>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "各時刻 15分,45分で 集計更新される形式です。\n";
	$htmlbody .= "締めである月末は23:59に集計され、下記のランキングで確認できます。<br>\n";


	$htmlbody .= "<br clear=all>\n";
	//$htmlbody .= "<br />\n";
	//$htmlbody .= "<br />\n";
	$htmlbody .= "※順位で1000位を超える方は、「1000位超過」と表\示します。\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";


	$htmlbody .= "<a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象BPランキングTOP300</font></a>\n";
//	$htmlbody .= "/\n";
//	$htmlbody .= "<a href=\"$PCPHPNAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
//	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?SC=dsp_gptoprank2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
	$htmlbody .= "<br />\n";
//	$htmlbody .= "<a href=\"gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＢＰランキング当選者の発表\</font></a><br>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"4\">前回のＢＰランキング当選者の発表\</font></a><br>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membsyohin&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "ご当選されました方は、こちらより送付先を明記の上「申\請」ボタンを押してください。\n";
	$htmlbody .= "</a>\n";



/////////////



$htmlbody .= $rankhtmlbody."<br />\n";


$htmlbody .= "<br />\n";
//$htmlbody .= "賞品は毎月月末に発送致します。<br />\n";

//$htmlbody .= "<a href=\"index.php\">\n";
//$htmlbody .= "詳しくは、こちらをご覧ください。\n";
//$htmlbody .= "</a>\n";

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
