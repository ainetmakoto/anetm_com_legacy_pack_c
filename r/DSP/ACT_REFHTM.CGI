#!/usr/local/bin/perl
##########################################
#  サブミット表示表示  2000.09.14
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ACT_REFHTM {



	$Url="$PCSSL_20/$PCCGINAME_00?SC=$Nextsc&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&KENMEMBID=$KenmembID&INMEMBID=$InmembID";

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";
	print "<title>しばらくおまちください</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	#print "<meta http-equiv=\"refresh\" content=\"5\" ; URL=\"$Url\">\n";
	print "</head>\n";
	print "<body >\n";
	print "<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE =\"$Nextsc\">\n";
	print "<INPUT TYPE = hidden  VALUE =\"$MembID\"  NAME = MEMBID >\n";
	print "<INPUT TYPE = hidden  VALUE =\"$KenmembID\"  NAME = KENMEMBID >\n";
	print "<INPUT TYPE = hidden  VALUE =\"$InmembID\"  NAME = INMEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "	document.Form.submit();\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	#print "	<SCRIPT language=JavaScript>\n";
	#print " <!--\n";
	#print "		document.location.href = '$Url';\n";
	#print "	//-->\n";
	#print "	</SCRIPT>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

