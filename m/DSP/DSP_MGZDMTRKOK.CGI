#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRKOK {


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MGZDMDATAINS.CGI";
	CHK_MGZDMDATAINS();



	#登録メールを配信します。（ただし、予約状態）（マガジンイメージを送信します）
	require "$PCMOJPATH/MAIL/MAIL_MGZDMTRK.CGI";
	MAIL_MGZDMTRK();



	#仮登録完了の表示（メールを送信、メールをクリックのアナウンスを記述する）



	$PistrTAGSTR = $Melmagnam;
	COV_TAGSTR();
	$TMelmagnam=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>登録が終了いたしました。</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
	print "<FORM ACTION=$PCCGINAME_02 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "	<INPUT TYPE=hidden NAME=MEMBID value=\"$MembID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	print "  <tr valign=\"top\"> \n";
	print "    <td> \n";
	print "      <p align=\"center\"><!-- Image with table --> </p>\n";
	print "      <blockquote> \n";
	print "      <br>\n";
	print "      <br>\n";
	print "        <p><font color=\"#FF66CC\">$TMelmagnam様  確認メールを（$Mfrom）宛てに送信いたしました。</font><br>\n";

	print "      <br>\n";
	print "      <br>\n";

	print "        <p><font color=\"#FF0000\">確認メールが届かない方は、メールアドレス入力ミスが考えられますので</font><br>\n";
	print "        <p><font color=\"#FF0000\">→　へお問い合わせください。 <a href=\"mailto:$PCEMAIL_R100\">$PCEMAIL_R100</a></font><br>\n";


	print "      </blockquote>\n";
	#print "      <p align=\"center\">Requestem<br>\n";
	#print "         </p>\n";
	#print "      <p align=\"center\"><img src=\"$PCIMAGFILE/bottom.gif\" width=\"630\" height=\"24\"></p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "</html>\n";




exit;

}
1;

