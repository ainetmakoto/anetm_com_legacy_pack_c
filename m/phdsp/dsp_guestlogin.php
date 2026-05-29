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
//	$htmlbody .= "<title>バーチャルコネクション！</title>\n";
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
	$htmlbody .= " <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

/*
	$htmlbody .= "        <h2 class=\"form-signin-heading\">アプリ上の<br><img src=\"smfimage/btn_guestloginhold.png\" border=\"0\" width=\"96\"><br>よりお入りください。</h2>\n";

	$htmlbody .= "<br />\n";
	$htmlbody .= "                <font color=\"#9966FF\" size=\"3\"><strong><a href=\"m.php?SC=dsp_retpass\">★パスワードを忘れてしまった方はこちらをクリック</a></strong></font>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "              <font size=\"3\" color=\"#003399\"><strong><a href=m.php?SC=dsp_login>★以前に七福神のメールでビンゴ！へユーザー登録されているお方は、\n";
	$htmlbody .= "                こちらをクリックしてログインが可能です</a></strong></font>\n";
*/


//クッキーに書き込みます。

$Mcmcput='';
//アプリがデータを参照できるようにクッキーに保存します
	$Mcmcput .= "<form name=appform1>\n";
	$Mcmcput .= "<input type=hidden name=appdumydata value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata1 value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata2 value=\"\">\n";
	$Mcmcput .= "</form>\n";

	$Mcmcput .= "<SCRIPT language=JavaScript>\n";
	$Mcmcput .= "<!--\n";
	$Mcmcput .= "   objDay = 30;\n";

//	$Mcmcput .= "   objPATHName = \"/m/\";\n";
	$Mcmcput .= "   objPATHName = \"/\";\n";
//	$Mcmcput .= "   objDOMAINName = \"anetm.com\";\n";
	$Mcmcput .= "   objDOMAINName = \"www.anetm.com\";\n";

	$Mcmcput .= "   \n";
	$Mcmcput .= "   setDay = new Date();\n";
	$Mcmcput .= "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	$Mcmcput .= "   strDay = setDay.toGMTString();\n";
	#$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$MembID');\n";

	$Mcmcput .= "   objName = \"appdumydata\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$MembID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata1\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkyymd') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata2\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkytim') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";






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
