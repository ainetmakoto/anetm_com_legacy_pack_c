#!/usr/local/bin/perl
$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';

$StrQuery = '';
$StrQuery = $ENV{'QUERY_STRING'};
$zm="$sec$hour$mon$min$mday$year$Ipnam";

$le=sub_p16strlength($StrQuery)-2;
$StrQuery2=substr($StrQuery,2,$le);

	print "Content-type: text/html\n\n";

	print "<html><!-- #BeginTemplate \"/Templates/etmpspd.dwt\" -->\n";
	print "<head>\n";
	print "<title>七福神のメールでビンゴ！</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "</head>\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<center>しばらくお待ちください・・・</center>\n";
	print "<form action=j.cgi method=POST name=Form>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "	history.go(1);\n";

	print "if (!navigator.cookieEnabled ){\n";
	print "	document.location.href = 'http://anetm.com/r/cookiechk.htm';\n";
	print "}else{\n";

	print "\n";
	print "myNOWUD = '$StrQuery2';\n";
	print "\n";
	print "myUD = doLoadCookie('ud=');\n";
	print "myMP = doLoadCookie('mp=');\n";
	print "myWWS = doLoadCookie('wws=');\n";
	print "myTIE = doLoadCookie('tie=');\n";
	print "myAD = doLoadCookie('ad=');\n";
	print "\n";
	print "\n";
	print "if ((myUD==\"\") || (myMP==\"\") ){\n";
	print "	top.location.href = 'http://anetm.com/r/rrx.cgi?x=$sec&u=$StrQuery2&z=$zm&MAXSEQ17=$StrQuery2';\n";
	print "\n";
	print "}else{\n";
	print "\n";
	print "	if ( myUD == myNOWUD){\n";
	print "		top.location.href = 'rf.htm';\n";
	print "	}else{\n";
	print "		top.location.href = 'http://anetm.com/r/rrx.cgi?x=$sec&u=$StrQuery2&z=$zm&MAXSEQ17=$StrQuery2';\n";
	print "	}\n";
	print "}\n";
	print "\n";

	print "}\n";

	print "function doLoadCookie(strobjName)\n";
	print "{\n";
	print "   objData = \"\";\n";
	print "   objName = strobjName;\n";
	print "   objCookie = document.cookie + \";\";\n";
	print "\n";
	print "\n";
	print "   sta = objCookie.indexOf(objName);\n";
	print "   if (sta != -1){\n";
	print "     end = objCookie.indexOf(\";\",sta);\n";
	print "     objData = unescape(objCookie.substring(sta + objName.length,end));\n";
	print "\n";
	print "   }\n";
	print "   return objData;\n";
	print "\n";
	print "}\n";
	print "\n";
	print "function doDeleCookie(strobjName)\n";
	print "{\n";
	print "   objName = strobjName;\n";
	print "   document.cookie = objName + \"=;expires=Thu,01-Jan-70 00:00:01 GMT\";\n";
	print "\n";
	print "}\n";
	print "\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</form>\n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";


exit;

sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
