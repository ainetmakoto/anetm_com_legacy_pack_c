<?php
//sc=dsp_newreg
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");


$htmldatas = '';






	$htmlbody .= "<center><font color=\"#009900\" size=\"2\"><strong>パスワード取得をします。 パスワードを再度取得するには、あなたが登録した メールアドレスが必要です。</strong></font></center>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "               <table width=\"90%\" border=\"3\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlbody .= "  <tr>\n";
	$htmlbody .= "    <td>\n";
	$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td> \n";
	$htmlbody .= "\n";
	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "var subCheckFlg = false;\n";
	$htmlbody .= "\n";
	$htmlbody .= "function subCheck()\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	if (subCheckFlg){\n";
	$htmlbody .= "		return false;\n";
	$htmlbody .= "	}else{\n";
	$htmlbody .= "		subCheckFlg = true;\n";
	$htmlbody .= "		return true;\n";
	$htmlbody .= "	}\n";
	$htmlbody .= "}\n";
	$htmlbody .= "//-->\n";
	$htmlbody .= "</SCRIPT>\n";
	$htmlbody .= "\n";
	$htmlbody .= "            <form action=\"m.php\" method=\"POST\" name=\"Form\" onSubmit=\"return subCheck()\">\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"AC\" value=\"\" />\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SC\" value=\"dsp_retpassok\" />\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"z\" value=\"no\" />\n";
	$htmlbody .= "        <br>\n";
	$htmlbody .= "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong></td>\n";
	$htmlbody .= "        <td><input type=\"text\" name=\"EMAIL\" size=\"20\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "          <font color=\"#999999\"><br>\n";
	$htmlbody .= "          例）xx@anetm.com　\n";
	$htmlbody .= "         \n";
	$htmlbody .= "          </font></td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "\n";
	$htmlbody .= "   </table>\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <br>        <center>\n";
	$htmlbody .= "          <font size=\"2\">\n";
	$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"パスワード取得\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                                <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "          </font>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "携帯など、メールアドレスの受信設定で制限されている方は、「 @anetm.com 」からのメールを許可してください。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "        </center>\n";
	$htmlbody .= "		      </form>\n";
	$htmlbody .= "</td>\n";
	$htmlbody .= "  </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "\n";
	$htmlbody .= "	</td>\n";
	$htmlbody .= "  </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "                <font color=\"#009900\" size=\"3\"><strong><a href=\"m.php?SC=dsp_login\">★ログインするにはこちらをクリック</a></strong></font>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";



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
