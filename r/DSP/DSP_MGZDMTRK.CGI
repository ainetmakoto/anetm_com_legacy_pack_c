#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRK {



	$Mgzseq = $Maxseq7;

	$PistrTRIMSTR = $MgzID;
	COV_TRIMSTR();
	$MgzID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mgzseq;
	COV_TRIMSTR();
	$Mgzseq=$PistrTRIMSTR;

	#前回のメールマガジンの内容初期化
	$ZMelmagx='';

	if (sub_p16strlength($MgzID) eq 0 or sub_p16strlength($Mgzseq) eq 0 ){
	#新規作成


		$Mgzcnt=0;

		$Mgzseq=1;

	       	$Strymd = '';
	       	$Strtim = '';

	       	$Endymd = '';
	       	$Endtim = '';

		$MailtypeID = '';

		$Msubject='';

		$Odersts='';

		$Sinkiflg=1;


	}else{
	#２回目の新規登録

	#メールマガジンに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6930_MGZIDMGZSEQ();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;


			$Mgzcnt=0;
	
		       	$Strymd = '';
		       	$Strtim = '';

		       	$Endymd = '';
		       	$Endtim = '';

			$MailtypeID = '';

			$Msubject='';

			$Odersts='';

		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

		       	$Strymd = $ref->{'STRYMD'};
		       	$Strtim = $ref->{'STRTIM'};

		       	$Endymd = $ref->{'ENDYMD'};
		       	$Endtim = $ref->{'ENDTIM'};

			$MailtypeID = $ref->{'MAILTYPEID'};

			$Msubject = $ref->{'MSUBJECT'};

			$MZEmail = $ref->{'MFROM'};

			$Odersts = $ref->{'ODERSTS'};

		}

		#$PistrMAILTYPEID=$MailtypeID;
		#SQL_CHK_6480_MAILTYPEID();
		#while($ref = $sth->fetchrow_hashref()) {
	        #	$Mailtypenam = $ref->{'MAILTYPENAM'};
		#}


		$PistrTAGSTR = $Msubject;
		COV_TAGSTR();
		$TMsubject=$PistrTAGSTR;


		#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

		$Vmail = '';

		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6931_MGZIDMGZSEQ();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;


	}




	##まずは、現在の日付を確認し、それをもとに、各日付ＩＤを生成します。

	$Kenymd=$Trkymd;

	$Keny=$year+0;
	$Kenm=$mon+0;
	$Kend=$mday+0;

#	$Keny=$year;
#	$Kenm=$mon;
#	$Kend=$mday;

	$PistrYEARNAM=$Keny;
	SQL_CHK_6540_YEARNAM();
	if ($intRet eq 0){
	#該当していない場合
	$YearID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {
	
	       		$SYearID = $ref->{'YEARID'};
	
		}
	}

	$PistrMONTHNAM=$Kenm;
	SQL_CHK_6380_MONTHNAM();
	if ($intRet eq 0){
	#該当していない場合
	$MonthID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {

	        		$SMonthID = $ref->{'MONTHID'};

		}
	}

	$PistrDAYNAM=$Kend;
	SQL_CHK_6390_DAYNAM();
	if ($intRet eq 0){
	#該当していない場合
	$DayID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {

	        		$SDayID = $ref->{'DAYID'};

		}
	}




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
	if ($Maxseq12 eq 'DEL'){
	#配信を取り消すことができるのは、ステータスが、掲載準備中のときのみ
		if ($Odersts eq $PCODERSTS_50){
			print "	<INPUT TYPE=hidden NAME=AC value=\"DEL\">\n";
			print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MGZDMTRKKAKU\">\n";
		}else{
			print "	<INPUT TYPE=hidden NAME=AC value=\"\">\n";
			print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MGZDMTRKKAKU\">\n";
		}
	}else{
		print "	<INPUT TYPE=hidden NAME=AC value=\"\">\n";
		print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MGZDMTRKKAKU\">\n";
	}
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Mgzseq\"  NAME=\"MAXSEQ5\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$Maxseq12\"  NAME=\"MAXSEQ12\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td width=\"14\" align=\"left\" valign=\"top\">   </td>\n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --><b><font color=\"#6666FF\">メールマガジンの配信が行えます。</font></b><br>\n";
	print "      <br>\n";
	print "      <font size=\"2\" color=\"#6666FF\">◆「七福神のメールでビンゴ！」メールマガジンの配信です。<br>\n";
	print "      配信日時と、件名、マガジン内容をご入力の後、「これで配信予\約する」を最後に押して画面を次に進めてください。<br>\n";
	print "      また、配信予\約は、予\約時間前なら取り消すことも可能\です。<br>\n";
	print "      <br>\n";
	print "      <b><font color=\"#000000\">配信日時：</font></b><font color=\"#000000\"><br>\n";
	print "		              <select name=\"SYEARID\">\n";
	SQL_CHK_6540_YEARIDALLORDERYEARID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSYearID = $ref->{'YEARID'};
        	$SSYearnam = $ref->{'YEARNAM'};
		if ($SSYearID eq $SYearID ) {
			print "        		<option value=$SSYearID selected>$SSYearnam</option>\n";
		}
		else {
			print "        		<option value=$SSYearID>$SSYearnam</option>\n";
		}
	}
	print "                        </select>\n";
	print "      年 \n";
	print "		              <select name=\"SMONTHID\">\n";
	SQL_CHK_6380_MONTHIDALLORDERMONTHID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSMonthID = $ref->{'MONTHID'};
        	$SSMonthnam = $ref->{'MONTHNAM'};
		if ($SSMonthID eq $SMonthID ) {
			print "        		<option value=$SSMonthID selected>$SSMonthnam</option>\n";
		}
		else {
			print "        		<option value=$SSMonthID>$SSMonthnam</option>\n";
		}
	}
	print "                        </select>\n";
	print "      月 \n";
	print "		              <select name=\"SDAYID\">\n";
	SQL_CHK_6390_DAYIDALLORDERDAYID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSDayID = $ref->{'DAYID'};
        	$SSDaynam = $ref->{'DAYNAM'};
		if ($SSDayID eq $SDayID ) {
			print "        		<option value=$SSDayID selected>$SSDaynam</option>\n";
		}
		else {
			print "        		<option value=$SSDayID>$SSDaynam</option>\n";
		}
	}
	print "                        </select>\n";
	print "      日 </font></font><font color=\"#000000\"> \n";
	print "      <input type=\"text\" name=\"MAXSEQ7\"  size=\"6\" value=\"$hour\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "      </font><font size=\"2\" color=\"#6666FF\"><font color=\"#000000\">時</font></font><font color=\"#000000\">\n";
	print "      <input type=\"text\" name=\"MAXSEQ8\"  size=\"6\" value=\"$min\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "      </font><font size=\"2\" color=\"#6666FF\"><font color=\"#000000\">分から配信する</font></font><font color=\"#000000\"><br>\n";
	print "      </font> \n";
	print "      <p><b>件名：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"MAILTITLE\"  size=\"80\" value=\"$TMsubject\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "      </p>\n";
	print "      <p><b>マガジン内容：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <textarea name=\"MELMAGX\" wrap=hard cols=\"80\" style=\"font-family:ＭＳ ゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\" onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" rows=\"10\">$ZMelmagx</textarea>\n";
	print "      </p>\n";

	print "      <p><b>Fromメールアドレス：</b><br>\n";
	print "          <font color=\"#9999FF\">半角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"MAILFROM\"  size=\"80\" value=\"$MZEmail\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "      </p>\n";



	if ($Maxseq12 eq 'DEL'){
	#配信を取り消すことができるのは、ステータスが、掲載準備中のときのみ

		if ($Odersts eq $PCODERSTS_50){
			print "      <input type=\"submit\" name=\"Submit\" value=\"この配信を取り消す\"\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
			print ">\n";
		}else{
			print "      <input type=\"submit\" name=\"Submit\" value=\"これで配信予\約する\"\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
			print ">\n";
		}

	}else{
		print "      <input type=\"submit\" name=\"Submit\" value=\"これで配信予\約する\"\n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
		print ">\n";
	}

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

