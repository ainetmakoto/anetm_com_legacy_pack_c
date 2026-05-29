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
sub DSP_MEMBSYOHINDTL {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。

$SeqID=$in{'SEQID'};

	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();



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









	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt3(stcall,act,ac2)\n";
	print "{\n";
	print "	document.Form.ODERID.value = act;\n";
	print "	document.Form.SEQID.value = ac2;\n";
	print "	document.Form.AC.value = \"\" ;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";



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
	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBSYOHINKAKU\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "              <input type=\"hidden\" name=\"ODERID\" value=\"$OderID\" >\n";
	print "              <input type=\"hidden\" name=\"SEQID\" value=\"$SeqID\" >\n";

	print "●最近のご当選 \n";
	$PistrODERID = $OderID;		  
	$PistrSEQID = $SeqID;		  
	SQL_CHK_6970_ODERIDSEQIDMEMBID();
	$sthu = $sth;
	if ($intRet eq 0){
		print "            <p>ご当選履歴はありません。</p>\n";
	}else{



		$ref = $sthu->fetchrow_hashref();

		$r++;

        	$OderID = $ref->{'ODERID'};
        	$SeqID = $ref->{'SEQID'};
        	$Vp = $ref->{'VP'};
        	$Mosts = $ref->{'MOSTS'};
        	$Tkrvpnam = $ref->{'TKRVPNAM'};
        	$Trkymd = $ref->{'TRKYMD'};
        	$Trktim = $ref->{'TRKTIM'};

		$PistrTAGSTR = $Tkrvpnam;
		COV_TAGSTR();
		$TTkrvpnam=$PistrTAGSTR;

		$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';

		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>日付 </b></font>\n";
		print " </td> \n";
		print "  <td> \n";
		print "$Strymd \n";
		print "  </td> \n";
		print " </tr> \n";

		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>賞品 </b></font>\n";
		print " </td> \n";
		print "  <td> \n";
		print "$TTkrvpnam \n";
		print "  </td> \n";
		print " </tr> \n";

		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>ご当選のコメント </b></font>\n";
		print " </td> \n";
		print "  <td> \n";
		print "   <textarea name=\"MELMAGX\" cols=\"71\" rows=\"10\" >$ZMelmagx</textarea>\n";
		print "  </td> \n";
		print " </tr> \n";
	
		print "</table> \n";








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





	}



	print "      <br>        <center>\n";
	print "          <font size=\"2\">\n";
	print "                                <input type=\"submit\" name=\"Submitm\" value=\"これで賞品の発送を依頼する\" \n";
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






	print "		      </form>\n";
	print "</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "	</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "\n";



	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();

}
1;
