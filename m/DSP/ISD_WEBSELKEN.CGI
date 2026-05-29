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
sub ISD_WEBSELKEN {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	#$PistrMEMBID = $MembID;		  
	#$PistrNKYYMD = $XNkyymd;		  
	#$PistrNKYTIM = $XNkytim;		  
	##DUPユーザーのﾁｪｯｸ
	#CHK_ANMMEMB();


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


	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>クイズ</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body>\n";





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


		#print " <font size=\"3\" color=#FFFFFF><b>分類 </b></font>\n";
		#print " <font size=\"3\" color=#FFFFFF><b>問題 </b></font>\n";

		while($ref = $sthm->fetchrow_hashref()) {


	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};

			$PistrMAKMEMBID=$MakmembID;
			$PistrMONSYUID=$MonsyuID;
			SQL_CHK_8020_MONSYUIDMAKMEMBID();
			if ($intRet eq 0){
			}else{




				$r++;
				if ($r>5){
					last;
				}

		        	$MonsyuID = $ref->{'MONSYUID'};
		        	$MakmembID = $ref->{'MAKMEMBID'};
		        	$Monsyunam = $ref->{'MONSYUNAM'};
		        	$SbtID = $ref->{'SBTID'};
		        	$SecID = $ref->{'SECID'};
		        	$Secnam = $ref->{'SECNAM'};
		        	$Monsyumemo = $ref->{'MONSYUMEMO'};
		        	$Allpoint = $ref->{'ALLPOINT'};
		        	$Maxrec = $ref->{'MAXREC'};


				$TRYMS = $MonsyuID.$MakmembID;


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



				print " <font color=\"#6633CC\"> $Monsyunam </font><br />\n";
				print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISDW&AC=$TRYMS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$Questext</a>\n";
				print "<hr /> \n";

			}



		}


		print "<hr /> \n";

	}


	print "<br />\n";
	print "ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝ(ｱｲﾈｯﾄﾏｺﾄ)<br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_ANMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";

	print "<br />\n";

	print "問題をクリックするとテストが開始できます。さあ、あなたの実力は・・・<br />\n";
	print "※問題は、最新から最大５件まで表\示しています。月間で解ける問題は、最大で３５問までです。一度解いた問題は解く事が出来ません。<br />また、問題は連日更新しています！お見逃し無く！<br />\n";

	print "</body>\n";
	print "</html>\n";



}
1;
