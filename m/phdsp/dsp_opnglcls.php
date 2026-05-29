<?php
//sc=dsp_membtrkupd
//登録情報変更画面を表示


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");

///////////////////////////////////////////////////


$Mcmcput='';
//アプリがデータを参照できるようにクッキーに保存します
	$Mcmcput .= "<form name=appform1>\n";
	$Mcmcput .= "<input type=hidden name=opngl value=\"\">\n";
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

	$Mcmcput .= "   objName = \"opngl\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('0') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";


	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";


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

exit;


///////////////////////////////////////




?>
