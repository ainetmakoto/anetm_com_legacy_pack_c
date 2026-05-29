<?php
//sc=dsp_top
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");

require_once("./phdsp/chk_secure.php");

	//５ナンバーのオプション Optional2
	//セッションで取得したサービスフラグに更新します。
	if (strlen($_SESSION['SV2'])==1 ){

		$Sv2 = 1;
		$PistrMEMBID=$MembID;
		SQL_UPD_RGM6010_MEMBIDSV2($PiobjRDB_Database);

	}


$htmldatas = '';



$htmlbody .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= "<tr>\n";
$htmlbody .= " <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "        <center>\n";
$htmlbody .= "<img src=\"smfimage/smftopcan.png\" width=\"320\">\n";
$htmlbody .= "        </center>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "\n";
$htmlbody .= "<font color=\"#009900\">ファイブナンバーが利用できるようになりました！<br />\n";
$htmlbody .= "\n";
$htmlbody .= "</font>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "\n";
$htmlbody .= "<table width=\"320\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= " <tr>\n";
$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

$htmlbody .= "<a href=\"m.php?SC=dsp_newreg\" >\n";

$htmlbody .= "<img src=\"smfimage/smfnewreg_1.png\" width=\"150\" border=\"0\">\n";

$htmlbody .= "</a>\n";


$htmlbody .= "  </td>\n";
$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

$htmlbody .= "<a href=\"m.php?SC=dsp_login\" >\n";

$htmlbody .= "<img src=\"smfimage/smflogin_1.png\" width=\"150\" border=\"0\">\n";

$htmlbody .= "</a>\n";

$htmlbody .= "\n";
$htmlbody .= "  </td>\n";
$htmlbody .= " </tr>\n";
$htmlbody .= "</table>\n";
$htmlbody .= "\n";
$htmlbody .= " </td>\n";
$htmlbody .= "</tr>\n";
$htmlbody .= "</table>\n";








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
