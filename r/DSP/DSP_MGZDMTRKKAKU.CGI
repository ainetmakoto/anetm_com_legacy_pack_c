#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRKKAKU {


	#開始時刻（時）0～23
	$PistrTRIMSTR = $Maxseq7;
	COV_TRIMSTR();
	$Maxseq7=$PistrTRIMSTR;

	#開始時刻（分）0～59
	$PistrTRIMSTR = $Maxseq8;
	COV_TRIMSTR();
	$Maxseq8=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mailtitle;
	COV_TRIMSTR();
	$Mailtitle=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mailfrom;
	COV_TRIMSTR();
	$Mailfrom=$PistrTRIMSTR;

	$PistrTRIMSTR = $MailtypeID;
	COV_TRIMSTR();
	$MailtypeID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Melmagx;
	COV_TRIMSTR();
	$Melmagx=$PistrTRIMSTR;


	if (sub_p16strlength($Maxseq7) eq 0 ) {
		$InputErrMsg1 = "開始時刻（時）を入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq7 =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "開始時刻（時）を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq7 < 0 or $Maxseq7 > 23 ) {
		$InputErrMsg1 = "開始時刻（時）を 0～23 の範囲で入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Maxseq8) eq 0 ) {
		$InputErrMsg1 = "開始時刻（分）を入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq8 =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "開始時刻（分）を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq8 < 0 or $Maxseq7 > 59 ) {
		$InputErrMsg1 = "開始時刻（分）を 0～59 の範囲で入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Mailtitle) eq 0 ) {
		$InputErrMsg1 = "件名を入力してください。";
		DSP_INPUTERRMSG();
	}

#	if (sub_p16strlength($Mailfrom) eq 0 ) {
#		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを入力してください。";
#		DSP_INPUTERRMSG();
#	}
#	if ($Mailfrom =~ /(.*)\@(.*)\.(.*)/)  {
#	}else{
#		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを正しく入力してください。";
#		DSP_INPUTERRMSG();
#	}
#	if ($Mailfrom =~ /\,/)  {
#		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを正しく入力してください。";
#		DSP_INPUTERRMSG();
#	}else{
#	}

	if (sub_p16strlength($Mailtitle) eq 0 ) {
		$InputErrMsg1 = "件名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Melmagx) eq 0 ) {
		$InputErrMsg1 = "メールマガジンの内容を入力してください。";
		DSP_INPUTERRMSG();
	}

#開始時刻は、00:00:00の形式にします。


	$Maxseq10=substr($Maxseq7 + 100,1,2).':'.substr($Maxseq8 + 100,1,2).':'.'00';

#開始日付は、YYYYMMDDの形式にします。
	$Maxseq9=substr($SYearID + 10000,1,4).substr($SMonthID + 100,1,2).substr($SDayID + 100,1,2);


	$PistrSINGQSTR = $Mailtitle;
	COV_SINGQSTR();
	$CMailtitle=$PistrSINGQSTR;

	$PistrSINGQSTR = $Mailfrom;
	COV_SINGQSTR();
	$CMailfrom=$PistrSINGQSTR;

	$PistrSINGQSTR = $MailtypeID;
	COV_SINGQSTR();
	$CMailtypeID=$PistrSINGQSTR;

	$PistrMELMAGXSTR = $Melmagx;
	COV_MELMAGXSTR();
	$CMelmagx=$PistrMELMAGXSTR;



	$PistrTAGSTR = $Mailtitle;
	COV_TAGSTR();
	$TMailtitle=$PistrTAGSTR;

	$PistrTAGSTR = $Mailfrom;
	COV_TAGSTR();
	$TMailfrom=$PistrTAGSTR;

	$PistrTAGSTR = $MailtypeID;
	COV_TAGSTR();
	$TMailtypeID=$PistrTAGSTR;

	$PistrTAGSTR2 = $Melmagx;
	COV_TAGSTR2();
	$TMelmagx=$PistrTAGSTR2;



	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/ytemp3.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title>わらしべネット</title>\n";
	print "<!-- #EndEditable --> \n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"keywords\" content=\"アフリエイトマジック,成果報酬,エンターテイメントツール,メールマガジン支援,発行者,広告主,\">\n";
	print "<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FFFF00; font-size: 12px; text-decoration: underline ;}\n";
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633FF;\n";
	print "    scrollbar-face-color: #6633FF;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #9999FF; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";
	print "</head>\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	print "<p> <br>\n";
	print "  <!-- #BeginEditable \"body1\" --><!-- #EndEditable --> </p>\n";


	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";


	if ($Maxseq12 eq 'DEL'){

		print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MGZDMTRKDELOK\" >\n";

	}else{

		print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MGZDMTRKOK\" >\n";

	}

	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Maxseq5\"  NAME=\"MAXSEQ5\" >\n";
	print "	<INPUT TYPE=hidden NAME=MEMBID value=\"$MembID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Maxseq12\"  NAME=\"MAXSEQ12\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



##基本情報
	#開始日付（YYYYMMDD）
	print "	<INPUT TYPE=hidden NAME=MAXSEQ9 value=\"$Maxseq9\" >\n";
	#開始時刻（時:分:秒）
	print "	<INPUT TYPE=hidden NAME=MAXSEQ10 value=\"$Maxseq10\" >\n";


##メールマガジン主基本
	print "	<INPUT TYPE=hidden NAME=MAILTYPEID value=\"$CMailtypeID\" >\n";

##メールマガジン内容
	print "	<INPUT TYPE=hidden NAME=MAILTITLE value=\"$CMailtitle\" >\n";
	print "	<INPUT TYPE=hidden NAME=MAILFROM value=\"$CMailfrom\" >\n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX\" value=\"$CMelmagx\" >\n";


	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td width=\"14\" align=\"left\" valign=\"top\">   </td>\n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --><b><font color=\"#6666FF\">メールマガジンの配信が行えます。</font></b><br>\n";
	print "      <br>\n";
	if ($Maxseq12 eq 'DEL'){

		print "          <p><font size=\"3\"><b>このメールマガジンの配信を取り消します。</b><br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">確定ボタンを押すと、取り消しが完了します。<br>\n";
		print "            </font></p>\n";

	}else{
		print "          <p><font size=\"2\">実際の配信件数は、予\約した日付と時刻の時点での購読者を対象とします。<br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">このため、現時点での購読希望者より若干の増減が発生します。<br>\n";
		print "            </font></p>\n";
	}
	print "      <br>\n";
	print "      <b><font color=\"#000000\">配信日時：</font></b><font color=\"#000000\"><br>\n";
	SQL_CHK_6540_YEARIDALLORDERYEARID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSYearID = $ref->{'YEARID'};
        	$SSYearnam = $ref->{'YEARNAM'};
		if ($SSYearID eq $SYearID ) {
			print "        		$SSYearnam\n";
		}
	}
	print "      年 \n";
	SQL_CHK_6380_MONTHIDALLORDERMONTHID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSMonthID = $ref->{'MONTHID'};
        	$SSMonthnam = $ref->{'MONTHNAM'};
		if ($SSMonthID eq $SMonthID ) {
			print "        		$SSMonthnam\n";
		}
	}
	print "      月 \n";
	SQL_CHK_6390_DAYIDALLORDERDAYID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSDayID = $ref->{'DAYID'};
        	$SSDaynam = $ref->{'DAYNAM'};
		if ($SSDayID eq $SDayID ) {
			print "        		$SSDaynam\n";
		}
	}
	print "      日 </font></font><font color=\"#000000\"> \n";
	print "      $Maxseq7\n";
	print "      </font><font size=\"2\" color=\"#6666FF\"><font color=\"#000000\">時</font></font><font color=\"#000000\">\n";
	print "      $Maxseq8\n";
	print "      </font><font size=\"2\" color=\"#6666FF\"><font color=\"#000000\">分から配信する</font></font><font color=\"#000000\"><br>\n";
	print "      </font> \n";
	print "      <p><b>件名：</b><br>\n";
	print "          <font color=\"#6666FF\">$TMailtitle</font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "      </p>\n";
	print "      <p><b>マガジン内容：</b><br>\n";
	print "          <font color=\"#9999FF\">Fromメールアドレス: $TMailfrom</font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <textarea name=\"MELMAGX2\" wrap=hard cols=\"80\" style=\"font-family:ＭＳ ゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\" onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" rows=\"10\">$Melmagx</textarea>\n";
	print "      </p>\n";


	if ($Maxseq12 eq 'DEL'){
	#配信を取り消すことができるのは、ステータスが、掲載準備中のときのみ

		if ($Odersts eq $PCODERSTS_50){
			print "      <input type=\"submit\" name=\"Submit\" value=\"取り消し 確定\"\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
			print ">\n";
		}else{
			print "      <input type=\"submit\" name=\"Submit\" value=\"確定\"\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
			print ">\n";
		}

	}else{
		print "      <input type=\"submit\" name=\"Submit\" value=\"確定\"\n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
		print ">\n";
	}


	print "                        <input type=\"button\" name=\"button\" value=\"戻る\" onClick=history.go(-1) \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; \n";
	print "background-color:#9999FF; color:#FFFFFF\"\n";
	print ">\n";


	print "      <br>\n";
	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "<p>  </p>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";


}
1;

