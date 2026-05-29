#!/usr/local/bin/perl
##########################################
#  ＷＥＢテスト一覧呼び出し  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_WEBSELKEN {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	#$PistrMEMBID = $MembID;		  
	#$PistrNKYYMD = $XNkyymd;		  
	#$PistrNKYTIM = $XNkytim;		  
	##DUPユーザーのﾁｪｯｸ
	#CHK_ANMMEMB();


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6010_MEMBIDALLSTS();
	$sthm=$sth;

	$GestFlg=0;

	if ($intRet eq 0){
	#無視

		$GestFlg=1;

        	$Email = '';
        	$Hname = 'ゲスト';
        	$Pass = '';
        	$Ybnno = '';
        	$Gp = '';
        	$Vp = '';
        	$SexID = '';
        	$Hemail = '';
        	$Birthdaynen = '';
        	$MonthID = '';
        	$DayID = '';
        	$SyokuID = '';
        	$GyosyuID = '';
        	$NensyuID = '';
        	$JyukyoID = '';
        	$AdrkenID = '';
        	$HaiguID = '';
        	$KodomoID = '';
        	$HtmlmailID = '';
        	$OyamembID = '';

	       	$Hkmon = '';
	       	$Hktue = '';
	       	$Hkweb = '';
	       	$Hkthu = '';
	       	$Hkfri = '';
	       	$Hksat = '';
	       	$Hksun = '';

	       	$Imode = '';

	}else{
	#新規追加する

		$ref = $sthm->fetchrow_hashref();
        	$Email = $ref->{'EMAIL'};
        	$Hname = $ref->{'HNAME'};
        	$Pass = $ref->{'PASS'};
        	$Ybnno = $ref->{'YBNNO'};
        	$Gp = $ref->{'GP'};
        	$Vp = $ref->{'VP'};
        	$SexID = $ref->{'SEXID'};
        	$Hemail = $ref->{'HEMAIL'};
        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
        	$MonthID = $ref->{'MONTHID'};
        	$DayID = $ref->{'DAYID'};
        	$SyokuID = $ref->{'SYOKUID'};
        	$GyosyuID = $ref->{'GYOSYUID'};
        	$NensyuID = $ref->{'NENSYUID'};
        	$JyukyoID = $ref->{'JYUKYOID'};
        	$AdrkenID = $ref->{'ADRKENID'};
        	$HaiguID = $ref->{'HAIGUID'};
        	$KodomoID = $ref->{'KODOMOID'};
        	$HtmlmailID = $ref->{'HTMLMAILID'};
        	$OyamembID = $ref->{'OYAMEMBID'};

	       	$Hkmon = $ref->{'HKMON'};
	       	$Hktue = $ref->{'HKTUE'};
	       	$Hkweb = $ref->{'HKWEB'};
	       	$Hkthu = $ref->{'HKTHU'};
	       	$Hkfri = $ref->{'HKFRI'};
	       	$Hksat = $ref->{'HKSAT'};
	       	$Hksun = $ref->{'HKSUN'};

	       	$Imode = $ref->{'IMODE'};

	}


	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

#

	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();


#	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";

#        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	#print "ご希望のＷＥＢテストが見つかった場合、それをクリックすると<br>\n";
	#print "テストが開始できます。さあ、あなたの実力は・・・<br>\n";


	print "問題をクリックするとテストが開始できます。さあ、あなたの実力は・・・<br>\n";
	print "※問題は、最新から最大５件まで表\示しています。月間で解ける問題は、最大で３５問までです。一度解いた問題は解く事が出来ません。<br>また、問題は連日更新しています！お見逃し無く！<br>\n";



##掲載開始日付で取得することとなりました。
	$StrymdsY=$year;
	$StrymdsM=$mon;
	$StrymdsM--;
	if ($StrymdsM<1){
		$StrymdsM=12;
		$StrymdsY--;
	}
	$StrymdsY=substr($StrymdsY+10000,1,4);
	$StrymdsM=substr($StrymdsM+100,1,2);

	##$Strymds=$StrymdsY.$StrymdsM.'23';
	$Strymds=$StrymdsY.$StrymdsM.'01';

	$PistrSTRYMDS=$Strymds;
	$PistrSTRYMD=$Trkymd;
##	SQL_CHK_8020_STRYMDDESC20();
	SQL_CHK_8120_STRYMDDESC20();
	$sthm = $sth;

	$r=0;

	if ($intRet eq 0){
	}else{


		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF width=\"20%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>分類 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF width=\"80%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>問題 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		while($ref = $sthm->fetchrow_hashref()) {

	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};

			$PistrMAKMEMBID=$MakmembID;
			$PistrMONSYUID=$MonsyuID;
			SQL_CHK_8020_MONSYUIDMAKMEMBID();
			if ($intRet eq 0){
			}else{
				$ref = $sth->fetchrow_hashref();
		        	$Monsyunam = $ref->{'MONSYUNAM'};
		        	$SbtID = $ref->{'SBTID'};
		        	$SecID = $ref->{'SECID'};
		        	$Secnam = $ref->{'SECNAM'};
		        	$Monsyumemo = $ref->{'MONSYUMEMO'};
		        	$Allpoint = $ref->{'ALLPOINT'};
		        	$Maxrec = $ref->{'MAXREC'};


				$TRYMS = $MonsyuID.$MakmembID;



				$r++;
				if ($r>5){
					last;
				}


				$PistrMAKMEMBID=$MakmembID;
				$PistrMONSYUID=$MonsyuID;
				SQL_CHK_8080_MONSYUIDMAKMEMBID();
				if ($intRet eq 0){
			        	$Questext = '';
				}else {

					while($ref = $sth->fetchrow_hashref()) {
				        	$MonsyuID = $ref->{'MONSYUID'};
				        	$MakmembID = $ref->{'MAKMEMBID'};
				        	$QuesID = $ref->{'QUESID'};
				        	$Questext = $ref->{'QUESTEXT'};
				        	$SelID = $ref->{'SELID'};
				        	$Seltext = $ref->{'SELTEXT'};

				        	$Queskst = $ref->{'QUESKST'};
					}

				}



				print " <tr height=\"50\"> \n";
				print " <td bgcolor=\"$Mbgcolor\" > \n";
				print " <font color=\"$MFfont\" size=\"3\"><b> $Monsyunam </b></font>\n";
				print " </td> \n";
				print " <td> \n";
				print "<a href=\"$PCCGINAME_00?SC=W&AC=$TRYMS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\">$Questext</font></a>\n";
				print " </td> \n";

				print " </tr> \n";

			}



		}


		print "</table> \n";

	}


	print "<br>\n";
	print "<font size=\"2\"><b>クイズにご回答いただくと、ランキング懸賞の入賞に必要なＧＰが加算されます。</b></font><br>\n";
	print "<font size=\"2\"><b>参加ＧＰ： $PCWEB_SAN GP</b></font><br>\n";
	print "<font size=\"2\"><b>正解ＧＰ： $PCWEB_SEI GP</b></font><br>\n";
	print "<font size=\"2\"><b>クイズに正解しなくとも参加ＧＰは加算されます。</b></font><br>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();




}
1;
