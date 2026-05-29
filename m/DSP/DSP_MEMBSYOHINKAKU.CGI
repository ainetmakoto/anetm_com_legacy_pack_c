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
sub DSP_MEMBSYOHINKAKU {

$SeqID=$in{'SEQID'};

COV_LRTRIM_S();
$ChkMelmagx=$Melmagx;
$ChkMelmagx  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$ChkMelmagx  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$ChkMelmagx  =~ s/\n//ig;

	if ( length($ChkMelmagx) eq 0 ){

		$InputErrMsg1 = "当選のコメントを入力してください。";
		DSP_INPUTERRMSG();
	}

	$PistrMELMAGXSTR = $Melmagx;
	#COV_MELMAGXSTR();
	$TMelmagx=$PistrMELMAGXSTR;

$TZMelmagx=$TMelmagx;


COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);

$Pass  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Pass  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合

	$PistrTRIMSTR = $Ybnno;
	COV_TRIMSTR();
	$Ybnno=$PistrTRIMSTR;

	$PistrTRIMSTR = $AdrkenID;
	COV_TRIMSTR();
	$AdrkenID=$PistrTRIMSTR;

	$PistrTRIMSTR = $SyokuID;
	COV_TRIMSTR();
	$SyokuID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Birthdaynen;
	COV_TRIMSTR();
	$Birthdaynen=$PistrTRIMSTR;

	$PistrTRIMSTR = $MonthID;
	COV_TRIMSTR();
	$MonthID=$PistrTRIMSTR;

	$PistrTRIMSTR = $DayID;
	COV_TRIMSTR();
	$DayID=$PistrTRIMSTR;

	$PistrTRIMSTR = $SexID;
	COV_TRIMSTR();
	$SexID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;




	if (length($Ybnno) eq 0 ) {
#		$InputErrMsg1 = "あなたのお住まいの郵便番号を入力してください。";
#		DSP_INPUTERRMSG();
	}else{

		if (substr($Ybnno,3,1) eq '-' ) {
		}else{
			$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
			DSP_INPUTERRMSG();
		}
		if ($Ybnno =~ /(.[0-9]*)\-(.[0-9]*)/)  {
		}else{
			$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
			DSP_INPUTERRMSG();
		}
	}


#	if (length($AdrkenID) eq 0 ) {
#		$InputErrMsg1 = "あなたのお住まいの都道府県を選択入力してください。";
#		DSP_INPUTERRMSG();
#	}
#
#	if (length($SyokuID) eq 0 ) {
#		$InputErrMsg1 = "あなたの職業を選択入力してください。";
#		DSP_INPUTERRMSG();
#	}
	




##########################


	$PistrSINGQSTR = $Cmpname;
	COV_SINGQSTR();
	$CCmpname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Cmpnamef;
	COV_SINGQSTR();
	$CCmpnamef=$PistrSINGQSTR;

	$PistrSINGQSTR = $Simei;
	COV_SINGQSTR();
	$CSimei=$PistrSINGQSTR;

	$PistrSINGQSTR = $Simeif;
	COV_SINGQSTR();
	$CSimeif=$PistrSINGQSTR;

	$PistrSINGQSTR = $Ybnno;
	COV_SINGQSTR();
	$CYbnno=$PistrSINGQSTR;

	$PistrSINGQSTR = $AdrkenID;
	COV_SINGQSTR();
	$CAdrkenID=$PistrSINGQSTR;

	$PistrSINGQSTR = $Adrsi;
	COV_SINGQSTR();
	$CAdrsi=$PistrSINGQSTR;

	$PistrSINGQSTR = $Jtelno;
	COV_SINGQSTR();
	$CJtelno=$PistrSINGQSTR;

	$PistrSINGQSTR = $Faxno;
	COV_SINGQSTR();
	$CFaxno=$PistrSINGQSTR;



	$PistrSINGQSTR = $SyokuID;
	COV_SINGQSTR();
	$CSyokuID=$PistrSINGQSTR;

	$PistrSINGQSTR = $Birthdaynen;
	COV_SINGQSTR();
	$CBirthdaynen=$PistrSINGQSTR;

	$PistrSINGQSTR = $MonthID;
	COV_SINGQSTR();
	$CMonthID=$PistrSINGQSTR;

	$PistrSINGQSTR = $DayID;
	COV_SINGQSTR();
	$CDayID=$PistrSINGQSTR;

	$PistrSINGQSTR = $SexID;
	COV_SINGQSTR();
	$CSexID=$PistrSINGQSTR;

	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$CHname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$CEmail=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$CPass=$PistrSINGQSTR;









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

	print "<font size=\"3\" color=#FF6600><b>賞品発送依頼の確認画面です。<br>\n";
	print "この情報でよろしければ「これで 賞品発送依頼 確定 します」ボタンをおしてねっ</b></font><br>\n";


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
	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBSYOHINOK\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

##メンバー基本情報

	#print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	#print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"CMPNAMEF\" value=\"$CCmpnamef\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"CMPNAME\" value=\"$CCmpname\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"SIMEIF\" value=\"$CSimeif\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SIMEI\" value=\"$CSimei\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRSI\" value=\"$CAdrsi\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"JTELNO\" value=\"$CJtelno\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"FAXNO\" value=\"$CFaxno\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	print "              <input type=\"hidden\" name=\"ODERID\" value=\"$OderID\" >\n";
	print "              <input type=\"hidden\" name=\"SEQID\" value=\"$SeqID\" >\n";



##都道府県
	$Adrkennam='';
	$PistrADRKENID=$AdrkenID;
	SQL_CHK_6330_ADRKENID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		$Adrkennam=$SAdrkennam;
	}




	print "●最近のご当選 \n";
	$PistrMEMBID = $MembID;		  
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
		print "   <textarea name=\"MELMAGX\" cols=\"71\" rows=\"10\" >$TZMelmagx</textarea>\n";
		print "  </td> \n";
		print " </tr> \n";
	
		print "</table> \n";



	}


	print "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";



#	print "      <tr>\n";
#	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名</font></strong></td>\n";
#	print "        <td>\n";
#
#	print "          $TCmpname<br>\n";
#
#	print "          </td>\n";
#	print "      </tr>\n";
#
#	print "      <tr>\n";
#	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名フリガナ</font></strong></td>\n";
#	print "        <td>\n";
#
#	print "          $TCmpnamef<br>\n";
#
#	print "          </td>\n";
#	print "      </tr>\n";
#

	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名</font></strong></td>\n";
	print "        <td>\n";

	print "          $TSimei\n";

	print "          </td>\n";
	print "      </tr>\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名フリガナ</font></strong></td>\n";
	print "        <td>\n";

	print "          $TSimeif\n";

	print "          </td>\n";
	print "      </tr>\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">郵便番号</font></strong></td>\n";
	print "        <td>\n";

	print "          $TYbnno\n";

	print "          </td>\n";
	print "      </tr>\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">住所</font></strong></td>\n";
	print "        <td>\n";

	print "          $Adrkennam $TAdrsi\n";

	print "          </td>\n";
	print "      </tr>\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">電話番号</font></strong></td>\n";
	print "        <td>\n";

	print "          $TJtelno\n";

	print "          </td>\n";
	print "      </tr>\n";
	print "      <tr>\n";
	print "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ＦＡＸ番号</font></strong></td>\n";
	print "        <td>\n";

	print "          $TFaxno\n";

	print "          </td>\n";
	print "      </tr>\n";

	print "   </table>\n";
	print "\n";
	print "      <br>        <center>\n";
	print "          <font size=\"2\">\n";
	print "                                <input type=\"submit\" name=\"Submitm\" value=\"これで 賞品発送依頼 確定 します\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "                                <input type=\"button\" name=\"reset\" value=\"戻る\"   onClick=history.go(-1)\n";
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
	#print "ご登録いただいたお客様専用の<a href=\"login.htm\">ユーザールーム</a>を設けております。<br>\n";
	#print "        ユーザールームへログインする際、お客様の設定されましたパスワードで利用できる（ログインできる）ようになっておりますので、パスワードの設定も、上記でお願いいたします。<br>\n";
	#print "        <br>            <br>\n";
	#print "            <font color=\"#666666\">バーチャルコネクションのサービスでは、上記の内容を開示することはありません。<br>\n";
	#print "            各種サービスにおけるによる不正防止。また、バーチャルコネクションでのご活用のサービスによっては、あなたの情報が参考になる場合がありますが、他のユーザーに開示されることはありませんのでご安心下さい。効果的なサービスを目的としているため、上記の情報等にご協力ください。<br>\n";
	#print "            職業、性別、生年月日などは、ＶＣＯＮサービスの拡充でもっとも相応しいとされるコンテンツを提供させて頂くための統計となるものであり、他への公開は一切ありません。また個人を特定するために使用するものではありませんので、ご安心ください。<br> \n";
	#print "            </font>\n";




	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();


}
1;

