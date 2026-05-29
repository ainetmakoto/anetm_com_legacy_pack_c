<?php

//セッション
//20190525        require_once("Common.php");
        session_start();
//セッション

// 文字セットの定義

define("CHARSET", "SJIS");

// ヘッダー送信

header("Content-Type: text/html; charset=".CHARSET);





$PCMOJPATH='/home/homepage/public_html/r';



$StrQuery = '';

$StrQuery = $_GET["u"];

$zm="$sec$hour$mon$min$mday$year$Ipnam";





$le=strlen($StrQuery)-0;

$StrQuery2=substr($StrQuery,0,$le);







	echo "<html><!-- //BeginTemplate \"/Templates/etmpspd.dwt\" -->\n";

	echo "<head>\n";

	echo "<title>バーチャルコネクション</title>\n";

	echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

	echo "</head>\n";

	echo "<body bgcolor=\"#FFFFFF\">\n";

	echo "<center>しばらくお待ちください・・・</center>\n";

	echo "<form action=m.cgi method=POST name=Form>\n";

	echo "<SCRIPT language=JavaScript>\n";

	echo "<!--\n";

	echo "	history.go(1);\n";



	echo "if (!navigator.cookieEnabled ){\n";

	echo "	document.location.href = 'http://anetm.com/r/cookiechk.htm';\n";

	echo "}else{\n";



	echo "\n";

	echo "myNOWUD = '$StrQuery2';\n";

	echo "\n";

	echo "myUD = doLoadCookie('ud=');\n";

	echo "myMP = doLoadCookie('mp=');\n";

	echo "myWWS = doLoadCookie('wws=');\n";

	echo "myTIE = doLoadCookie('tie=');\n";

	echo "myAD = doLoadCookie('ad=');\n";

	echo "\n";

	echo "\n";

	echo "if ((myUD==\"\") || (myMP==\"\") ){\n";

	echo "	top.location.href = 'http://anetm.com/r/rrx.php?x=$sec&u=$StrQuery2&z=$zm&MAXSEQ17=$StrQuery2';\n";

	echo "\n";

	echo "}else{\n";

	echo "\n";

	echo "	if ( myUD == myNOWUD){\n";

	echo "		top.location.href = 'rf.htm';\n";

	echo "	}else{\n";

	echo "		top.location.href = 'http://anetm.com/r/rrx.php?x=$sec&u=$StrQuery2&z=$zm&MAXSEQ17=$StrQuery2';\n";

	echo "	}\n";

	echo "}\n";



	echo "}\n";





	echo "\n";

	echo "function doLoadCookie(strobjName)\n";

	echo "{\n";

	echo "   objData = \"\";\n";

	echo "   objName = strobjName;\n";

	echo "   objCookie = document.cookie + \";\";\n";

	echo "\n";

	echo "\n";

	echo "   sta = objCookie.indexOf(objName);\n";

	echo "   if (sta != -1){\n";

	echo "     end = objCookie.indexOf(\";\",sta);\n";

	echo "     objData = unescape(objCookie.substring(sta + objName.length,end));\n";

	echo "\n";

	echo "   }\n";

	echo "   return objData;\n";

	echo "\n";

	echo "}\n";

	echo "\n";

	echo "function doDeleCookie(strobjName)\n";

	echo "{\n";

	echo "   objName = strobjName;\n";

	echo "   document.cookie = objName + \"=;expires=Thu,01-Jan-70 00:00:01 GMT\";\n";

	echo "\n";

	echo "}\n";

	echo "\n";

	echo "//-->\n";

	echo "</SCRIPT>\n";



//	echo "$StrQuery\n";

//	echo "$UID\n";

//	echo "$u\n";



	echo "</form>\n";

	echo "</body>\n";

	echo "<!-- //EndTemplate -->\n";

	echo "</html>\n";



?>

