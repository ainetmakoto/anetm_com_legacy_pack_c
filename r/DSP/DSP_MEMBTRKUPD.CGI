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
	CHK_RGMMEMB();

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
	DSP_HEAD();


	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){
		print "下記内容をご登録いただくだけで、獲得できるBPが10倍にアップします！<br>\n";
		print "さらに、賞品獲得のチャンスが倍増です！<br>\n";

	}



	print "        <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#00FF00\">\n";
	print "          <tr>\n";
	print "            <td>\n";





	print "			        <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "          <tr> \n";
	print "            <td width=\"5%\">   </td>\n";
	print "            <td width=\"95%\"> \n";

	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBTRKUPDKAKU\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	#print "                <a name=\"NEWTRK\">七福神のメールでビンゴ！</a> <br>\n";
	#print "                <br>\n";
	print "                <strong><font size=\"4\">ハンドル名：&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</font></strong>                \n";
	print "                <input type=\"text\" name=\"HNAME\" value=\"$THname\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                <br>\n";
	print "                例）ビンゴ太郎<br>\n";
	print "                <br>\n";
	print "                <strong><font size=\"4\">メールアドレス：&nbsp;</font></strong>                \n";
	print "                <input type=\"text\" name=\"EMAIL\"  size=\"40\" value=\"$TEmail\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                <br>\n";
	print "                例）user\@anetm.com<br>\n";
	print "                <br>\n";
	print "                <strong><font size=\"4\">パスワード ：&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</font></strong>                \n";
	print "                <input type=\"password\" name=\"PASS\" size=\"16\" maxlength=\"8\" value=\"$TPass\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                <br>\n";
	print "                半角英数字4桁～8桁 <br>\n";
	print "                <br>\n";
	#print "                <input type=\"checkbox\" name=\"YKOKUMGZ\" checked>\n";
	#print "【予告】七福神のメールでビンゴ！を受け取る（事前にビンゴの抽選番号を３つお伝えします。ビンゴチャンス拡大！）\n";




	print "<br>\n";
	print "<br>\n";
	print "●下記は、賞品を発送する為の住所情報です。必須ではありませんが、ご当選時に下記情報のご登録が無い場合は、賞品の発送が行えません。ご当選より７日以内にご登録を確認できない場合は、ご当選は無効とさせて頂きますのでご了承ください。<br>\n";
	print "個人情報のお取り扱いにおきまして、より安全に運用させて頂く為に、メールで個人情報のやりとりを行うような運用は行いません。<br>\n";
	print "                <br>\n";





#	print "                        <strong><font size=\"4\">会社名：&nbsp;</font></strong>\n";
#	print "                        <input type=\"text\" name=\"CMPNAME\" size=\"20\" value=\"$Cmpname\" \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
#	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
#	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	print " onMouseOver=\"this.focus()\" \n";
#	print ">\n";
#	print "                            <font color=\"#999999\">例）山田株式会社</font>\n";
#	print "                <br>\n";
#	print "                        <strong><font size=\"4\">会社名フリガナ：&nbsp;</font></strong>\n";
#	print "                        <input type=\"text\" name=\"CMPNAMEF\" size=\"20\" value=\"$Cmpnamef\" \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
#	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
#	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	print " onMouseOver=\"this.focus()\" \n";
#	print ">\n";
#	print "                            <font color=\"#999999\">例）ヤマダカブシキガイシャ</font>\n";
#	print "                <br>\n";
	print "                        <strong><font size=\"4\">氏名：&nbsp;</font></strong>\n";
	print "                        <input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）山田  太郎</font>\n";
	print "                <br>\n";
	print "                        <strong><font size=\"4\">氏名フリガナ：&nbsp;</font></strong>\n";
	print "                        <input type=\"text\" name=\"SIMEIF\" size=\"20\" value=\"$TSimeif\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）ヤマダ  タロウ</font>\n";
	print "                <br>\n";
	print "                        <strong><font size=\"4\">郵便番号：&nbsp;</font></strong>\n";
	print "                        <input type=\"text\" name=\"YBNNO\" size=\"20\" value=\"$TYbnno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）847-1234</font>\n";
	print "                <br>\n";
	print "                        <strong><font size=\"4\">住所：&nbsp;</font></strong>\n";
	print "                        \n";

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
	print "                          <font color=\"#999999\">例）福岡市西区</font>\n";
	print "                <br>\n";
	print "                        <strong><font size=\"4\">電話番号：&nbsp;</font></strong>\n";
	print "                        <input type=\"text\" name=\"JTELNO\" size=\"20\"  value=\"$TJtelno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）000-000-0000</font>\n";
	print "                <br>\n";
	print "                        <strong><font size=\"4\">ＦＡＸ番号：&nbsp;</font></strong>\n";
	print "                        <input type=\"text\" name=\"FAXNO\" size=\"20\"  value=\"$TFaxno\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "                            <font color=\"#999999\">例）000-000-0000</font>\n";
	print "                <br>\n";




	print "\n";
	print "                <p align=\"center\"><font size=\"2\"><br>\n";
	print "                  </font> \n";
	print "                  <input type=\"submit\" name=\"Submitm\" value=\"これで情報の変更をする\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	print ">\n";
	print "                  <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	print ">\n";
	print "                  <br>\n";
	print "                </p>\n";
	print "            </FORM>\n";
	print "            </td>\n";
	print "          </tr>\n";
	print "        </table>\n";
	print "\n";
	print "			</td>\n";
	print "          </tr>\n";
	print "        </table>\n";




	#フッタ表示
	DSP_FUTTA();

}
1;
