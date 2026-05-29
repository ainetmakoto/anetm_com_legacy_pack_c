#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBTRKUPD {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();


	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_6050_SUMMEMBIDMEMBIDTRKYM();
	if ($intRet eq 0){
		$GetMonGp = 0;
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref->{'SUMGETGP'};
	}

	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6010_MEMBIDALLSTS();

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet eq 0){
	#新規追加する


		#SQL_INS_6010_MEMBID();

	}else{
	#すでに登録済みの場合は、無視


		$ref = $sth->fetchrow_hashref();

        	$Email = $ref->{'EMAIL'};
        	$Hname = $ref->{'HNAME'};
        	$Pass = $ref->{'PASS'};
        	$Ybnno = $ref->{'YBNNO'};
        	$AdrkenID = $ref->{'ADRKENID'};
        	$Gp = $ref->{'GP'};
        	$Vp = $ref->{'VP'};
        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
        	$MonthID = $ref->{'MONTHID'};
        	$DayID = $ref->{'DAYID'};
        	$SexID = $ref->{'SEXID'};
        	$SyokuID = $ref->{'SYOKUID'};
        	$JyusyoID = $ref->{'JYUSYOID'};
        	$SyID = $ref->{'SYID'};
        	$Imode = $ref->{'IMODE'};
        	$OyamembID = $ref->{'OYAMEMBID'};

	       	$Login = $ref->{'LOGIN'};
	       	$Nkyymd = $ref->{'NKYYMD'};
	       	$Nkytim = $ref->{'NKYTIM'};

        	$Cmpname = $ref->{'CMPNAME'};
        	$Cmpnamef = $ref->{'CMPNAMEF'};

        	$Simei = $ref->{'SIMEI'};
        	$Simeif = $ref->{'SIMEIF'};
        	$Adrsi = $ref->{'ADRSI'};
        	$Jtelno = $ref->{'JTELNO'};
        	$Faxno = $ref->{'FAXNO'};

	}





	$PistrTAGSTR = $Cmpname;
	COV_TAGSTR();
	$TCmpname=$PistrTAGSTR;

	$PistrTAGSTR = $Cmpnamef;
	COV_TAGSTR();
	$TCmpnamef=$PistrTAGSTR;

	$PistrTAGSTR = $Simeif;
	COV_TAGSTR();
	$TSimeif=$PistrTAGSTR;

	$PistrTAGSTR = $Simei;
	COV_TAGSTR();
	$TSimei=$PistrTAGSTR;

	$PistrTAGSTR = $Ybnno;
	COV_TAGSTR();
	$TYbnno=$PistrTAGSTR;

	$PistrTAGSTR = $AdrkenID;
	COV_TAGSTR();
	$TAdrkenID=$PistrTAGSTR;

	$PistrTAGSTR = $Adrsi;
	COV_TAGSTR();
	$TAdrsi=$PistrTAGSTR;

	$PistrTAGSTR = $Jtelno;
	COV_TAGSTR();
	$TJtelno=$PistrTAGSTR;

	$PistrTAGSTR = $Faxno;
	COV_TAGSTR();
	$TFaxno=$PistrTAGSTR;



#	$PistrTAGSTR = $Ybnno;
#	COV_TAGSTR();
#	$TYbnno=$PistrTAGSTR;
#
#	$PistrTAGSTR = $AdrkenID;
#	COV_TAGSTR();
#	$TAdrkenID=$PistrTAGSTR;

	$PistrTAGSTR = $SyokuID;
	COV_TAGSTR();
	$TSyokuID=$PistrTAGSTR;

	$PistrTAGSTR = $Birthdaynen;
	COV_TAGSTR();
	$TBirthdaynen=$PistrTAGSTR;

	$PistrTAGSTR = $MonthID;
	COV_TAGSTR();
	$TMonthID=$PistrTAGSTR;

	$PistrTAGSTR = $DayID;
	COV_TAGSTR();
	$TDayID=$PistrTAGSTR;

	$PistrTAGSTR = $SexID;
	COV_TAGSTR();
	$TSexID=$PistrTAGSTR;

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;





	print "Content-type: text/html\n\n";


	#ヘッダ表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();












	print " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "  <tr>\n";
	print "    <td>\n";
	print "	<table width=\"100%\" border=\"0\" >\n";
	print "        <tr> \n";
	print "          <td> \n";
	print "\n";
	print "\n";


	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBTRKUPDKAKU\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){
		print "下記内容をご登録いただくだけで、獲得できるGPが10倍にアップします！<br>\n";
		print "さらに、賞品獲得のチャンスが倍増です！<br>\n";

	}


#	print "            <form action=m.cgi method=POST name=Form>\n";
#	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
#	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBTRKKAKU\" >\n";
#	print "              <input type=\"hidden\" name=MEMBID value=\"ZZZZZZZZZZ\" >\n";
#	print "              <input type=\"hidden\" name=OYAMEMBID value=\"\" >\n";
#	print "              <input type=\"hidden\" name=\"SYID\" value=\"\" >\n";
#	print "              <input type=\"hidden\" value =\"\"  name=\"NYMD\" >\n";
#	print "              <input type=\"hidden\" value =\"\"  name=\"NTIM\" >\n";
#	print "              <input type=hidden name=\"age\" >\n";
#	print "              <input type=hidden name=\"adspd\" >\n";
#	print "              <input type=\"hidden\" name=\"CKE\" size=60>\n";
#	print "        <input type=\"hidden\" name=\"z\" value=\"no\" >\n";
#	print "        <br>\n";
	print "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	print "\n";
	print "\n";
	print "\n";
	print "\n";
	print "\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">職業：</font></strong></td>\n";
	print "        <td>\n";
	print "                                <select name=\"SYOKUID\" size=\"1\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onmouseover=\"this.focus()\" \n";
	print ">\n";

	print "                                  <option value=\"\">--お選びください--</option>\n";
	SQL_CHK_6400_SYOKUIDALLORDERSYOKUID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SSyokuID = $ref->{'SYOKUID'};
        	$SSyokunam = $ref->{'SYOKUNAM'};
		if ($SSyokuID eq $SyokuID ) {
			print "        		<option value=$SSyokuID selected>$SSyokunam</option>\n";
		}
		else {
			print "        		<option value=$SSyokuID>$SSyokunam</option>\n";
		}
	}

	print "                                </select>\n";
	print "                                  \n";
	print "                                \n";
	print "                                <font color=\"#999999\">&nbsp;</font><br>\n";
	print "</td>\n";
	print "      </tr>\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">性別：</font></strong></td>\n";
	print "        <td>\n";
	print "\n";
	print "                                <font size=\"3\">\n";



	SQL_CHK_6310_SEXIDALLORDERSEXID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SSexID = $ref->{'SEXID'};
        	$SSexnam = $ref->{'SEXNAM'};
		if ($SSexID eq $SexID ) {
			print "		 <input type=\"radio\" name=\"SEXID\" value=\"$SSexID\" \n";

			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FFFFFF;\"\n";
			#print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			#print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#print " onMouseOver=\"this.focus()\" \n";
			print "checked> $SSexnam\n";

		}
		else {
			print "		 <input type=\"radio\" name=\"SEXID\" value=\"$SSexID\" \n";

			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FFFFFF;\"\n";
			#print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			#print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#print " onMouseOver=\"this.focus()\" \n";
			print "> $SSexnam\n";
		}
	}


	print "</font><br>\n";
	print "                                \n";
	print "                                </font></td>\n";
	print "      </tr>\n";
	print "\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">生年月日：</font></strong></td>\n";
	print "        <td>                              <font size=\"3\">西暦 \n";
	print "                                <input type=\"text\" name=\"BIRTHDAYNEN\" size=\"6\" maxlength=\"4\"  value=\"$Birthdaynen\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                                年 \n";
	print "                                <select name=\"MONTHID\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onmouseover=\"this.focus()\" \n";
	print ">\n";

	SQL_CHK_6380_MONTHIDALLORDERMONTHID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SMonthID = $ref->{'MONTHID'};
        	$SMonthnam = $ref->{'MONTHNAM'};
		if ($SMonthID eq $MonthID ) {
			print "        		<option value=$SMonthID selected>$SMonthnam</option>\n";
		}
		else {
			print "        		<option value=$SMonthID>$SMonthnam</option>\n";
		}
	}


	print "                                </select>\n";
	print "                                 月 \n";
	print "                                 <select name=\"DAYID\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onmouseover=\"this.focus()\" \n";
	print ">\n";

	SQL_CHK_6390_DAYIDALLORDERDAYID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SDayID = $ref->{'DAYID'};
        	$SDaynam = $ref->{'DAYNAM'};
		if ($SDayID eq $DayID ) {
			print "        		<option value=$SDayID selected>$SDaynam</option>\n";
		}
		else {
			print "        		<option value=$SDayID>$SDaynam</option>\n";
		}
	}

	print "                                 </select>\n";
	print "                                日 \n";
	print "                              </font><font color=\"#999999\"><br>\n";
	print "                              (西暦は半角数字4桁）\n";
	print "                              \n";
	print "                              </font></td>\n";
	print "      </tr>\n";
	print "\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ハンドル名：</font></strong></td>\n";
	print "        <td><input type=\"text\" name=\"HNAME\" size=\"40\" value=\"$THname\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "          <font color=\"#999999\" size=\"2\"><br>\n";
	print "          例）ツクル君 (ランキングで表\示します)\n";
	print "          </font></td>\n";
	print "      </tr>\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong></td>\n";
	print "        <td><input type=\"text\" name=\"EMAIL\" size=\"40\" value=\"$TEmail\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "          <font color=\"#999999\"><br>\n";
	print "          例）xx\@anetm.com  \n";
	print "         \n";
	print "          </font></td>\n";
	print "      </tr>\n";
	print "\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">パスワード：</font></strong></td>\n";
	print "        <td><input name=\"PASS\" type=\"password\" value=\"$TPass\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" size=\"20\" \n";
	print ">\n";
	print "          <font color=\"#999999\">例）xxxxyyyy<br>\n";
	print "                                (ログイン時に使用します。半角英数字4桁～8桁。）</font>\n";
	print "                               \n";
	print "</td>\n";
	print "      </tr>\n";
	print "   </table>\n";

	print "<br>\n";
	print "<br>\n";
	print "●下記は、賞品を発送する為の住所情報です。必須ではありませんが、ご当選時に下記情報のご登録が無い場合は、賞品の発送が行えません。ご当選より７日以内にご登録を確認できない場合は、ご当選は無効とさせて頂きますのでご了承ください。<br>\n";
	print "個人情報のお取り扱いにおきまして、より安全に運用させて頂く為に、メールで個人情報のやりとりを行うような運用は行いません。<br>\n";





	print "                    <table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
#	print "                      <tr>\n";
#	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名</font></strong></td>\n";
#	print "                        <td><input type=\"text\" name=\"CMPNAME\" size=\"20\" value=\"$Cmpname\" \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
#	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
#	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	print " onMouseOver=\"this.focus()\" \n";
#	print ">\n";
#	print "                            <font color=\"#999999\">例）山田株式会社</font></td>\n";
#	print "                      </tr>\n";
#	print "                      <tr>\n";
#	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名フリガナ</font></strong></td>\n";
#	print "                        <td><input type=\"text\" name=\"CMPNAMEF\" size=\"20\" value=\"$Cmpnamef\" \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
#	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
#	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	print " onMouseOver=\"this.focus()\" \n";
#	print ">\n";
#	print "                            <font color=\"#999999\">例）ヤマダカブシキガイシャ</font></td>\n";
#	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名</font></strong></td>\n";
	print "                        <td><input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）山田  太郎</font></td>\n";
	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名フリガナ</font></strong></td>\n";
	print "                        <td><input type=\"text\" name=\"SIMEIF\" size=\"20\" value=\"$TSimeif\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）ヤマダ  タロウ</font></td>\n";
	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">郵便番号</font></strong></td>\n";
	print "                        <td><input type=\"text\" name=\"YBNNO\" size=\"20\" value=\"$TYbnno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）847-1234</font></td>\n";
	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">住所</font></strong></td>\n";
	print "                        <td>\n";

	print "                              <select name=\"ADRKENID\" size=\"1\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onmouseover=\"this.focus()\" \n";
	print ">\n";


	#print "                          <option>下記より選択してください</option>\n";
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		if ($SAdrkenID eq $AdrkenID ) {
			print "        		<option value=$SAdrkenID selected>$SAdrkennam</option>\n";
		}
		else {
			print "        		<option value=$SAdrkenID>$SAdrkennam</option>\n";
		}
	}


	print "                              </select>\n";


	print "                          <input type=\"text\" name=\"ADRSI\" size=\"40\"  value=\"$TAdrsi\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                          <font color=\"#999999\">例）福岡市西区</font></td>\n";
	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">電話番号</font></strong></td>\n";
	print "                        <td><input type=\"text\" name=\"JTELNO\" size=\"20\"  value=\"$TJtelno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）000-000-0000</font></td>\n";
	print "                      </tr>\n";
	print "                      <tr>\n";
	print "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ＦＡＸ番号</font></strong></td>\n";
	print "                        <td><input type=\"text\" name=\"FAXNO\" size=\"20\"  value=\"$TFaxno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）000-000-0000</font></td>\n";
	print "                      </tr>\n";
	print "                    </table>\n";


#	print "      <tr>\n";
#	print "        <td width=\"43%\" align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">都道府県：</font></strong></td>\n";
#	print "        <td width=\"57%\">\n";
#	print "		                                <select name=\"ADRKENID\" size=\"1\"\n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;\"\n";
#	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
#	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	print " onmouseover=\"this.focus()\" \n";
#	print ">\n";
#	print "                                  <option value=\"\">--お選びください--</option>\n";
#
#	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
#	#件数の獲得
#	$reccount = $sth->rows;
#	while($ref = $sth->fetchrow_hashref()) {
#        	$SAdrkenID = $ref->{'ADRKENID'};
#        	$SAdrkennam = $ref->{'ADRKENNAM'};
#		if ($SAdrkenID eq $AdrkenID ) {
#			print "        		<option value=$SAdrkenID selected>$SAdrkennam</option>\n";
#		}
#		else {
#			print "        		<option value=$SAdrkenID>$SAdrkennam</option>\n";
#		}
#	}
#
#
#	print "                                </select>\n";
#	print "	                                  \n";
#	print "	                                <font color=\"#999999\">&nbsp;</font><br>\n";
#	print "</td>\n";
#	print "      </tr>\n";



	print "      <br>        <center>\n";
	print "          <font size=\"2\">\n";
	print "                                <input type=\"submit\" name=\"Submitm\" value=\"これで情報の変更をする\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "                                <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "          </font>\n";
	print "        </center>\n";
	print "		      </form>\n";
	print "</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "	</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "\n";
	print "      <font size=\"2\">※上記ボタンを押したあと、確認画面が表\示されます。確認画面で必ず、これで情報の変更を確定をする「これで 情報の変更確定 します」のボタンをお手数ですが押してください。情報の変更確定がないと情報の変更されたとみなされません。</font><br>\n";
	print "ご登録いただいたお客様専用の<a href=\"login.htm\">ユーザールーム</a>を設けております。<br>\n";
	print "        ユーザールームへログインする際、お客様の設定されましたパスワードで利用できる（ログインできる）ようになっておりますので、パスワードの設定も、上記でお願いいたします。<br>\n";
	print "        <br>            <br>\n";
	print "            <font color=\"#666666\">バーチャルコネクションのサービスでは、上記の内容を開示することはありません。<br>\n";
	print "            各種サービスにおけるによる不正防止。また、バーチャルコネクションでのご活用のサービスによっては、あなたの情報が参考になる場合がありますが、他のユーザーに開示されることはありませんのでご安心下さい。効果的なサービスを目的としているため、上記の情報等にご協力ください。<br>\n";
	print "            職業、性別、生年月日などは、ＶＣＯＮサービスの拡充でもっとも相応しいとされるコンテンツを提供させて頂くための統計となるものであり、他への公開は一切ありません。また個人を特定するために使用するものではありませんので、ご安心ください。<br> \n";
	print "            </font>\n";







	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();

}
1;
