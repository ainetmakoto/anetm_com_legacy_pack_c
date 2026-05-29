#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_CLKMGZMSGTRKKAKU {


	#めるまが５行広告
	@Fields = ('MELMAGX1');
	foreach (@Fields) {
	$Melmagx1 = $in{$_};
	}

	#めるまが５行広告
	@Fields = ('MELMAGX2');
	foreach (@Fields) {
	$Melmagx2 = $in{$_};
	}

	#めるまが５行広告
	@Fields = ('MELMAGX3');
	foreach (@Fields) {
	$Melmagx3 = $in{$_};
	}

	$PistrTRIMSTR = $Melmagx1;
	COV_TRIMSTR();
	$Melmagx1=$PistrTRIMSTR;

	$PistrMELMAGXSTR = $Melmagx1;
	COV_MELMAGXSTR();
	$CMelmagx1=$PistrMELMAGXSTR;

	$PistrTAGSTR = $Melmagx1;
	COV_TAGSTR();
	$TMelmagx1=$PistrTAGSTR;


	$PistrTRIMSTR = $Melmagx2;
	COV_TRIMSTR();
	$Melmagx2=$PistrTRIMSTR;

	$PistrMELMAGXSTR = $Melmagx2;
	COV_MELMAGXSTR();
	$CMelmagx2=$PistrMELMAGXSTR;

	$PistrTAGSTR = $Melmagx2;
	COV_TAGSTR();
	$TMelmagx2=$PistrTAGSTR;


	$PistrTRIMSTR = $Melmagx3;
	COV_TRIMSTR();
	$Melmagx3=$PistrTRIMSTR;

	$PistrMELMAGXSTR = $Melmagx3;
	COV_MELMAGXSTR();
	$CMelmagx3=$PistrMELMAGXSTR;

	$PistrTAGSTR = $Melmagx3;
	COV_TAGSTR();
	$TMelmagx3=$PistrTAGSTR;



	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジンメッセージ登録確認ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	#print "<SCRIPT language=JavaScript>\n";
	#print "<!--\n";
	#print "function doIt(stcall,act)\n";
	#print "{\n";
	#print "	document.Form.AC.value = act;\n";
	#print "	document.Form.SC.value = stcall;\n";
	#print "	document.Form.submit();\n";
	#print "}\n";
	#print "//-->\n";
	#print "</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#F0FDFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";

	print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_CLKMGZMSGTRKOK\" >\n";

	print "	<INPUT TYPE=hidden NAME=MEMBID value=\"$MembID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";



	print "	<INPUT TYPE=hidden NAME=CLKMGZID value=\"$ClkmgzID\" >\n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX1\" value=\"$CMelmagx1\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX2\" value=\"$CMelmagx2\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX3\" value=\"$CMelmagx3\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"STRYMD\" value=\"$Strymd\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ENDYMD\" value=\"$Endymd\" >\n";


	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"3\"><b>★メールマガジンメッセージ情報登録　確認★</b></font><font size=\"3\"><font size=\"2\"><br>\n";
	print "            </b></font></p>\n";

	print "掲載期間 $Strymd  ～  $Endymd<br>\n";
	print "<br>\n";


#1:へっだ
#2:記事中
#3:フッタ

	print "<h1>ヘッダ部</h1>\n";
	print " $TMelmagx1<br>\n";

	print "<h1>記事中</h1>\n";

	print " $TMelmagx2<br>\n";

	print "<h1>フッタ部</h1>\n";
	print " $TMelmagx3<br>\n";


	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	print "                        <input type=\"submit\" name=\"Submitm\" value=\"確定\"  >\n";
	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "              </center>\n";
	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";

	#print "          </form>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

