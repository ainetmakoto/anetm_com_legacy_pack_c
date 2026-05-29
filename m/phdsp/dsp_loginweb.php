<?php
//sc=dsp_newreg
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");


$htmldatas = '';


//	$htmlbody .= "<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Strict//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd\">\n";
//	$htmlbody .= "<html>\n";
//	$htmlbody .= "<head>\n";
//	$htmlbody .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
//	$htmlbody .= "<meta name=\"description\" content=\"ツクル君のエンターティナー！懸賞つき全国ランキングで図書券があたる！さらに商品券も！完全無料！ありがとうございます！\">\n";
//	$htmlbody .= "<meta name=\"keywords\" content=\"専用レンタルサーバ,専用サーバ,AT-LINK,あいねっとまこと,アイネットマコト,鶴丸,誠,つくるくん,tukuru,ツクルクン,ツクル君,ビンゴゲーム,モバイルサービス,ランキング懸賞,\">\n";
//	$htmlbody .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \"> \n";
//
//	$htmlbody .= "\n";
//	$htmlbody .= "<title>七福神のメールでビンゴ！</title>\n";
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
//	$htmlbody .= "</head>\n";
//	$htmlbody .= "\n";
//	$htmlbody .= "<body>\n";
	$htmlbody .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	$htmlbody .= "<tr>\n";
	$htmlbody .= " <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "            <form action=\"m.php\" method=\"POST\" name=\"Form\" onSubmit=\"return subCheck()\">\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"AC\" value=\"\" />\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SC\" value=\"dsp_membloginchk\" />\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"z\" value=\"no\" />\n";
//	$htmlbody .= "              <input type=\"hidden\" name=\"devtkn\" value=\"\" />\n";
	$htmlbody .= "        <br>\n";
	$htmlbody .= "        <center>\n";
	$htmlbody .= "	<table  border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<input type=\"text\" name=\"EMAIL\"  \n";

	$htmlbody .= "autocomplete=\"on\" \n";


	$htmlbody .= "autocorrect=\"off\" autocapitalization=\"on\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "          <font color=\"#999999\">\n";
	$htmlbody .= "          </font></td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">パスワード：</font></strong>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<input name=\"PASS\" type=\"password\"\n";
	$htmlbody .= "autocorrect=\"off\" autocapitalization=\"on\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "          <font color=\"#999999\"></font>\n";
	$htmlbody .= "                               \n";
	$htmlbody .= "</td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "   </table>\n";
	$htmlbody .= "        </center>\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <br>        <center>\n";
	$htmlbody .= "          <font size=\"2\">\n";
	$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"ログイン・ユーザールームへ\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:14pt;color:#000000; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "\n";
	$htmlbody .= "          </font>\n";
	$htmlbody .= "        </center>\n";
	$htmlbody .= "		      </form>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "                <font color=\"#9966FF\" size=\"3\"><strong><a href=\"pass2013.htm\">★パスワードを忘れてしまった方はこちらをクリック</a></strong></font>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "              <font size=\"3\" color=\"#003399\"><strong><a href=m.php?SC=dsp_newreg>★七福神のメールでビンゴ！へユーザー登録されていない方は、\n";
	$htmlbody .= "                こちらをクリックして登録が必要です</a></strong></font>\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= " </td>\n";
	$htmlbody .= "</tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "</body>\n";
	$htmlbody .= "</html>\n";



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
