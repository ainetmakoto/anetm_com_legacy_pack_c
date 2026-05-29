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
sub DSP_WEBSELKEN2 {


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

#当面は、すべて検索する
$KensecID='';
$Kenmonsyunam='';


	$Kensak ='';
	#検索条件を生成する
	if (length($KensecID) !=0 ) {
		if ($KensecID !='0000' ) {
			if (length($Kensak) eq 0 ) {
				$Kensak = $PCTABLE_2020.".SECID = '".$KensecID."'";
			}
			else {
				$Kensak = $Kensak." AND ".$PCTABLE_2020.".SECID = '".$KensecID."'";
			}
		}
	}
	if (length($Kenmonsyunam) !=0 ) {
		if (length($Kensak) eq 0 ) {
			$Kensak = $PCTABLE_2020.".MONSYUNAM Like '".$Kenmonsyunam."%'";
		}
		else {
			$Kensak = $Kensak." AND ".$PCTABLE_2020.".MONSYUNAM Like '".$Kenmonsyunam."%'";
		}
	}


	#検索の実行
	$PistrKENSAK = $Kensak;
	SQL_CHK_2020_ALLKENSAK();
	$sthm = $sth;

	print "Content-type: text/html\n\n";


	#ヘッダ表示
	DSP_HEAD();



        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	print "ご希望のＷＥＢテストが見つかった場合、それをクリックすると<br>\n";
	print "テストが開始できます。さあ、あなたの実力は・・・<br>\n";

	#ユーザーＩＤのチェック
	if ($intRet eq 0){
		print "該当するＷＥＢテストは登録されておりません。 <br>\n";
	}
	else {

		print "該当したＷＥＢテスト";
		print "$reccount 件 \n";

		print "<table border=1 width=700 bgcolor=#FFFFFF bordercolor=#996600  >\n";

		print "<TR>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "トライ？";
		print "</font >\n";
		print "</TD>\n";
		#print "<TD>\n";
		#print "<font size = 2 color=#FFFFFF>\n";
		#print "セクション名";
		#print "</font >\n";
		#print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "問題集名";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "問題数";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "満点";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "ヒット件数 \n";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "総得点 \n";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "平均点 \n";
		print "</font >\n";
		print "</TD>\n";
		print "<TD bgcolor=#9966FF >\n";
		print "<font size = 2 color=#FFFFFF>\n";
		print "難易度 \n";
		print "</font >\n";
		print "</TD>\n";
		print "</TR>\n";

		while($ref = $sthm->fetchrow_hashref()) {
	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$Monsyunam = $ref->{'MONSYUNAM'};
	        	$SbtID = $ref->{'SBTID'};
	        	$SecID = $ref->{'SECID'};
	        	$Secnam = $ref->{'SECNAM'};
	        	$Monsyumemo = $ref->{'MONSYUMEMO'};
	        	$Allpoint = $ref->{'ALLPOINT'};
	        	$Maxrec = $ref->{'MAXREC'};

			$PistrMONSYUID=$MonsyuID;
			$PistrMAKMEMBID=$MakmembID;
			SQL_CHK_2030_MONSYUIDMAKMEMBID();
			if ($intRet eq 0){
			#まだ解答なし
				$Hit='0';
				$TAllpoint='--';
				$Ave='--';
				$Nanido='--';
			}else{

				$ref = $sth->fetchrow_hashref();

		        	$Hit = $ref->{'HIT'};
		        	##$Allpointsum = $ref->{ALLPOINT};
		        	$TAllpoint = $ref->{TTLPOINT};

				$Allmanten =  $Hit * $Allpoint;

				#平均
				$Ave =  $TAllpoint / $Hit ;
				$Ave =  int($Ave );

				#割合
				$Wri =  $TAllpoint / $Allmanten ;
				$Wri =  int($Wri * 100);
		
				#難易度
				if ($Wri < 30 ){
					$Nanido = "すごく難しい";
				}elsif ($Wri < 50 ){
					$Nanido = "難しい";
				}elsif ($Wri < 70 ){
					$Nanido = "普通";
				}elsif ($Wri < 90 ){
					$Nanido = "やさしい";
				}elsif ($Wri < 100 ){
					$Nanido = "すごくやさしい";
				}else{
					$Nanido = "全者満点記録中";
				}

			}	

			print "<TR>\n";
			print "<TD>\n";
			print "<center>\n";
			print "<font size = 2>\n";
			$SMID = 'TRYT'.$MonsyuID.$MakmembID.$Maxrec;

			print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
			print "<INPUT TYPE=hidden NAME=Action value=\"$SMID\" >\n";
			print "<INPUT TYPE=hidden NAME=SC value=\"DSP_WEBSELWRT\">\n";
			print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
			print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
			print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
			print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

			if ($GestFlg eq 0){

				print "<br><INPUT TYPE=\"submit\" NAME=$SMID VALUE=\"する\" >";
			}else{

				#print "回答するには、コミュニティに参加してねっ<br>";
				#print "登録されたメールアドレス先に、<br>解答情報が配信されるようになっています。<br>";
				print "<br><INPUT TYPE=\"submit\" NAME=$SMID VALUE=\"する\" >";

			}

			print "</FORM >\n";

			print "</center>\n";
			print "</TD>\n";
			#print "<TD>\n";
			#print "<font size=1>\n";
			#print "$Secnam \n";
			#print "</font>\n";
			#print "</TD>\n";
			print "<TD>\n";
			print "<font size=2>\n";
			print "$Monsyunam \n";
			print "</font>\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=2>\n";
			print "$Maxrec \n";
			print "</font>\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=2>\n";
			print "$Allpoint \n";
			print "</font>\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size = 2>\n";
			print "$Hit 件\n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size = 2>\n";
			print "$TAllpoint \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size = 2>\n";
			print "$Ave \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size = 1>\n";
			print "$Nanido \n";
			print "</font >\n";
			print "</TD>\n";
			print "</TR>\n";
		}
		print "</table >\n";

	}
	print "<br>\n";
	#print "<HR>\n";
	print "              <center>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";




	#フッタ表示
	DSP_FUTTA();







}
1;
