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
sub DSP_MGZDMTRKDELOK {


	#ＤＢ更新
	#メンバー基本情報
	#このメールマガジンをキャンセルにします。

	$Mgzseq=$Maxseq5;
	$Odersts=$PCODERSTS_91;
	SQL_UPD_6930_MGZIDODERSTS();


	##登録メールを配信します。（ただし、予約状態）（マガジンイメージを送信します）
	#require "$PCMOJPATH/MAIL/MAIL_MGZDMTRK.CGI";
	#MAIL_MGZDMTRK();


	#仮登録完了の表示（メールを送信、メールをクリックのアナウンスを記述する）



	#$PistrTAGSTR = $Melmagnam;
	#COV_TAGSTR();
	#$TMelmagnam=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>キャンセル登録が終了いたしました。</title>\n";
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
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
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
	#print "        <p><font color=\"#FF66CC\">$TMelmagnam様  このメールマガジンの配信予\約をキャンセルしました。</font><br>\n";

	print "        <p><font color=\"#FF66CC\"> このメールマガジンの配信予\約をキャンセルしました。</font><br>\n";

	print "      <br>\n";
	print "      <br>\n";

	print "      </blockquote>\n";
	print "      <p align=\"center\">Requestem<br>\n";
	print "         </p>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "</html>\n";




exit;

}
1;

