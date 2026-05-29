#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_MEMBTRKUPD {

	DSP_IMODECHK();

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


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>登録情報の変更</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body>\n";
	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=\"Form\" >\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"AC\" VALUE=\"\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"SC\" VALUE=\"ISD_MEMBTRKUPDOK\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"MEMBID\" value=\"$MembID\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"OYAMEMBID\" value=\"$OyamembID\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"SYID\" value=\"$SyID\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkyymd\"  NAME=\"NYMD\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkytim\"  NAME=\"NTIM\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" />\n";



	#print "<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" />\n";

	print "<INPUT TYPE=\"hidden\" NAME=\"NETID\" value=\"$NetID\" />\n";

	print "<input type=\"hidden\" name=\"YBNNO\"  value=\"$Ybnno\" />\n";
	print "<input type=\"hidden\" name=\"EMAIL\"  value=\"$Email\" />\n";

	print "<center>\n";
	print "情報変更<br />\n";
	print "「ここでは、情報を変更できます。」<br />\n";
	print "</center>\n";


	#print "あなたの携帯メールアドレス<br /><input type=\"text\" name=\"EMAIL\"  size=\"40\"  value=\"$Email\"  istyle=\"3\"><br />\n";
	print "あなたの携帯メールアドレス<br />$Email<br />\n";
	#print "<select name=\"MAXSEQ24\">\n";
	#print "<option value=\"@docomo.ne.jp\">@docomo.ne.jp</option>\n";
	#print "<option value=\"@jp-q.ne.jp\">@jp-q.ne.jp</option>\n";
	#print "<option value=\"ne.jp\">ne.jp</option>\n";
	#print "</select><hr>\n";
	#print "<hr>\n";

	print "<hr />\n";

	print "あなたのハンドルネーム<br /><input type=\"text\" name=\"HNAME\" value=\"$Hname\"  istyle=\"1\" /><hr />\n";
	print "<hr />\n";
	print "あなたのパスワード<br /><input type=\"password\" name=\"PASS\" size=\"16\" maxlength=\"8\"  value=\"$Pass\" />\n";
	print "<br /><font size=\"2\">(ログイン時に使用します。半角英数字のみ。最大８文字まで。）</font><hr>\n";
	#print "<br /><hr>\n";
	print "<hr />\n";

	print "<hr />\n";
	print "●下記は賞品発送時のみ参照する情報です。必須ではありませんが、賞品のお受け取り情報をご当選より７日以内にご登録ください。期日を越えますと、キャンセル扱いとなりご当選権利は無効となります。<br />\n";
	print "氏名<br /><input type=\"text\" name=\"SIMEI\" value=\"$Simei\"  istyle=\"1\" /><hr />\n";
	print "氏名フリガナ<br /><input type=\"text\" name=\"SIMEIF\" value=\"$Simeif\"  istyle=\"1\" /><hr />\n";
	print "住所<br />〒<input type=\"text\" name=\"YBNNO\" value=\"$Ybnno\" size=\"8\" istyle=\"3\" />\n";

	print "<br />\n";
	print "                              <select name=\"ADRKENID\" size=\"1\" >\n";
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
	print "<br /><input type=\"text\" name=\"ADRSI\" value=\"$Adrsi\"  istyle=\"1\" /><hr />\n";


	print "電話番号<br /><input type=\"text\" name=\"JTELNO\" value=\"$Jtelno\"  istyle=\"3\" /><hr />\n";
	print "FAX番号<br /><input type=\"text\" name=\"FAXNO\" value=\"$Faxno\"  istyle=\"3\" /><hr />\n";



	print "<br />\n";
	print "<center>\n";
	print "<input type=\"submit\" name=\"Submit1\" value=\"変更登録\"  />\n";
	print "</center>\n";
	print "<br />\n";
	print "<hr />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";





}
1;

