#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub BAT_NEWMEMBTRKOK {


	require "$PCMOJPATH/DSP/CHK_KMBMEMBDATAINS.CGI";
	require "$PCMOJPATH/DSP/CHK_KMEMBDATAINS.CGI";

	$ls_sql1 = " select EMAIL,HNAME,PASS,BIRTHDAYNEN,MONTHID,DAYID,SEXID,ADRKENNAM,SYOKUNAM  from WRK_ANMMEMB_INS ORDER BY  EMAIL";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
$sthroop=$sth;

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メインメニュー</TITLE>\n";
	print "<body>\n";
	print "ここまで$ls_sql1<br>\n";
	print "ここまで$intRet<br>\n";
	print "</body>\n";
	print "</HTML>\n";

	while($ref = $sthroop->fetchrow_hashref()) {



        	$Hname = $ref->{'HNAME'};
        	$Email = $ref->{'EMAIL'};
        	$Pass = $ref->{'PASS'};


        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
        	$MonthID = $ref->{'MONTHID'};
        	$DayID = $ref->{'DAYID'};
        	$Sexnam = $ref->{'SEXID'};
        	$Adrkennam = $ref->{'ADRKENNAM'};
        	$Syokunam = $ref->{'SYOKUNAM'};


		if ($Sexnam eq '男'){
			$SexID=110;
		}else{
			$Sexnam=120;
		}


		$SyokuID=110;

		$AdrkenID=110;

$age='';

	print "$Email<br>\n";

	$query = " delete from WRK_ANMMEMB_INS WHERE EMAIL='$Email'";
	$objDbh->do($query);











		$SyID=$PCSYID_99;

		$MembID=$PCSYSTEMUSER_99;

	#アフィリエイトで取得した親メンバーID
	$OyamembID=$age;


	#	if ( $OyamembID =~ /[^0-9]/ ) {
		if ( length($OyamembID) eq 10 ) {
		}else{
			#半角英数字でないとき

			if (length($OyamembID) eq 0){
			}else{


				$PistrANGOTONUM=$OyamembID;
				COV_ANGOTONUM();
				$AOyamembID=$PistrANGOTONUM;


				#さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
				$OyamembID=$AOyamembID;
				$OyamembID = substr($OyamembID + 10000000000,1,10);

			}

		}


		$OyaEmail='';

		$PistrTRIMSTR = $OyamembID;
		COV_TRIMSTR();
		$OyamembID=$PistrTRIMSTR;

		if (length($OyamembID) eq 0){

			$OyamembID=$PCSYSTEMUSER_99;
		}else{


		#本登録のみ検索

			#検索の実行
			$PistrMEMBID = $OyamembID;
			SQL_CHK_6010_MEMBID();

			$sthu = $sth;
			if ($intRet eq 0){
			#ユーザー該当なし

				$OyamembID=$PCSYSTEMUSER_99;
			}else{
			#ユーザー該当あり

				$SyID=$PCSYID_10;

				$ref = $sth->fetchrow_hashref();
				$OyaEmail = $ref->{'EMAIL'};


			}

		}






		##ＰＣ環境(HTML)利用のスイッチをＯＮ
		$Imode=$PCKANKYO_00;


	#まず、ユーザーＩＤを確定します。
	if ($MembID eq $PCSYSTEMUSER_99 ) {
	#ユーザーＩＤを採番します。


		#採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
		SQL_CHK_6020_ALL();


		if ($intRet eq 0){

			$MembID = '000000001'.substr($Trktim,0,1);
			#すばやく更新
			SQL_INS_6020_MEMBID();

		}
		else {


			$ref = $sth->fetchrow_hashref();
			#最大シーケンス番号を取得します。
		       	$MaxmembID = $ref->{'MEMBID'};
			$MaxmembID = substr($MaxmembID,0,9) + 1;
			$MaxmembID = substr($MaxmembID + 1000000000,1,9);
			$MaxmembID = $MaxmembID.substr($sec,0,1);

			$MembID = $MaxmembID;
			#すばやく更新
			SQL_UPD_6020_MEMBID();

		}	

	}else{
	#既存のユーザーＩＤを使用します。


	}


	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6000_MEMBIDALLSTS();


    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet eq 0){
	#新規追加する


		#ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_6000_EMAIL();
		if ($intRet eq 0){
		#新規追加する
	
		}else{
		#メールアドレスがすでにある

next;

		}


		#ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_6010_EMAIL();
		if ($intRet eq 0){
		#新規追加する
	
		}else{
		#メールアドレスがすでにある

next;

		}

		$Login = 1;
		$Membsts = $PCMEMBSTS_10;

	    	$Nkyymd = $Loginymd;
    		$Nkytim = $Logintim;

		###$Vp=0;

		$Gp=0;
		$Vp=0;


		SQL_INS_6000_MEMBID();


		#検索の実行
		$PistrMEMBID = $MembID;
		SQL_CHK_6000_MEMBID();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし

	        	$Email = '';
	        	$Hname = '';
	        	$Pass = '';
	        	$Ybnno = '';
	        	$AdrkenID = '0';
	        	$Gp = '';
	        	$Vp = '';
	        	$Birthdaynen = '';
	        	$MonthID = '0';
	        	$DayID = '0';
	        	$SexID = '0';
	        	$SyokuID = '0';
	        	$JyusyoID = '0';
	        	$Imode = '';
	        	$OyamembID = $PCSYSTEMUSER_99;



		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();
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
	        	$Imode = $ref->{'IMODE'};
	        	$OyamembID = $ref->{'OYAMEMBID'};


		       	$Login = $ref->{'LOGIN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};



		}


		#仮登録完了のメールを発信する
		#require "$PCMOJPATH/MAIL/MAIL_KMEMBTRK.CGI";
		#MAIL_KMEMBTRK();

	}else{
	#すでに登録済みの場合は、無視


	}


	#############本登録をします。
	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6000_MEMBIDALLSTS();
	$sthm=$sth;


    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet eq 0){
	#無視

		#すでに登録している場合は、メールを配信しません。
		$SudeTrkFlg=1;

	}else{
	#新規追加する


		$ref = $sthm->fetchrow_hashref();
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
        	$Imode = $ref->{'IMODE'};
        	$OyamembID = $ref->{'OYAMEMBID'};
        	$SyID = $ref->{'SYID'};


		$MYbnno=$Ybnno;
		$MBirthdaynen=$Birthdaynen;
		$MHname=$Hname;
		$MEmail=$Email;
		$MPass=$Pass;


		$PistrSINGQSTR = $Ybnno;
		COV_SINGQSTR();
		$Ybnno=$PistrSINGQSTR;

		$PistrSINGQSTR = $AdrkenID;
		COV_SINGQSTR();
		$AdrkenID=$PistrSINGQSTR;

		$PistrSINGQSTR = $SyokuID;
		COV_SINGQSTR();
		$SyokuID=$PistrSINGQSTR;

		$PistrSINGQSTR = $Birthdaynen;
		COV_SINGQSTR();
		$Birthdaynen=$PistrSINGQSTR;

		$PistrSINGQSTR = $MonthID;
		COV_SINGQSTR();
		$MonthID=$PistrSINGQSTR;

		$PistrSINGQSTR = $DayID;
		COV_SINGQSTR();
		$DayID=$PistrSINGQSTR;

		$PistrSINGQSTR = $SexID;
		COV_SINGQSTR();
		$SexID=$PistrSINGQSTR;

		$PistrSINGQSTR = $Hname;
		COV_SINGQSTR();
		$Hname=$PistrSINGQSTR;

		$PistrSINGQSTR = $Email;
		COV_SINGQSTR();
		$Email=$PistrSINGQSTR;

		$PistrSINGQSTR = $Pass;
		COV_SINGQSTR();
		$Pass=$PistrSINGQSTR;



		$PistrMONTHID=$MonthID;
		SQL_CHK_6380_MONTHID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$MonthID = $ref->{'MONTHID'};
	        	$Monthnam = $ref->{'MONTHNAM'};
		}

		$PistrDAYID=$DayID;
		SQL_CHK_6390_DAYID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$DayID = $ref->{'DAYID'};
	        	$Daynam = $ref->{'DAYNAM'};
		}

		$PistrSEXID=$SexID;
		SQL_CHK_6310_SEXID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$SexID = $ref->{'SEXID'};
	        	$Sexnam = $ref->{'SEXNAM'};
		}


		$PistrADRKENID=$AdrkenID;
		SQL_CHK_6330_ADRKENID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$AdrkenID = $ref->{'ADRKENID'};
	        	$Adrkennam = $ref->{'ADRKENNAM'};
		}

		$PistrSYOKUID=$SyokuID;
		SQL_CHK_6400_SYOKUID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$SyokuID = $ref->{'SYOKUID'};
	        	$Syokunam = $ref->{'SYOKUNAM'};
		}





		#ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_6010_EMAIL();
		if ($intRet eq 0){
		#新規追加する
	
			$Login = 1;
			$Membsts = $PCMEMBSTS_10;

		    	$Nkyymd = $Loginymd;
	    		$Nkytim = $Logintim;

			#SQL_DEL_6010_MEMBID();









			#オプションの入力状況に応じて変化
			#最低１０００ＧＰアップします。
			$Gp=0;
			$Getgp=1000;


			if ($JyusyoID eq $PCOPTTYPE_100){
			}else{
				$Getgp=$Getgp+6000;
			}
			if ($AdrkenID eq $PCOPTTYPE_100){
			}else{
				$Getgp=$Getgp+6000;
			}


			#デフォルト値の設定を変更
			$Gp=$Gp+$Getgp;
			SQL_UPD_6010_MEMBGP();

			$Getgpf=0+$Getgp;

			#ＧＰログ
			SQL_INS_6050_GETGP();




			SQL_INS_6010_MEMBID();

		}else{
		#メールアドレスがすでにある

next;

		}
	

		#仮登録完了のメールを発信する
		#require "$PCMOJPATH/MAIL/MAIL_KMEMBTRK.CGI";
		#MAIL_KMEMBTRK();




		$Ybnno=$MYbnno;
		$Birthdaynen=$MBirthdaynen;
		$Hname=$MHname;
		$Email=$MEmail;
		$Pass=$MPass;


		if ($SyID eq $PCSYID_10){


			#ここで一旦、ログインできるか確認する
			#引数に値をセット
			$PistrMEMBID = $OyamembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBIDALLSTS();
			$sthm=$sth;

			if ($intRet eq 0){
			#無視

			}else{
			#新規追加する

				$ref = $sthm->fetchrow_hashref();
		        	$OldEmail = $ref->{'EMAIL'};
		        	$OldHname = $ref->{'HNAME'};
		        	$OldPass = $ref->{'PASS'};
		        	$OldYbnno = $ref->{'YBNNO'};
		        	$OldAdrkenID = $ref->{'ADRKENID'};
		        	$OldGp = $ref->{'GP'};
		        	$OldVp = $ref->{'VP'};
		        	$OldBirthdaynen = $ref->{'BIRTHDAYNEN'};
		        	$OldMonthID = $ref->{'MONTHID'};
		        	$OldDayID = $ref->{'DAYID'};
		        	$OldSexID = $ref->{'SEXID'};
		        	$OldSyokuID = $ref->{'SYOKUID'};
		        	$OldJyusyoID = $ref->{'JYUSYOID'};
		        	$OldSyID = $ref->{'SYID'};
		        	$OldImode = $ref->{'IMODE'};
		        	$OldOyamembID = $ref->{'OYAMEMBID'};

			       	$OldLogin = $ref->{'LOGIN'};
			       	$OldNkyymd = $ref->{'NKYYMD'};
			       	$OldNkytim = $ref->{'NKYTIM'};


				#紹介者に連絡します。
				#本登録メールを配信します。
				#require "$PCMOJPATH/MAIL/MAIL_OYAMEMBTRK.CGI";
				#MAIL_OYAMEMBTRK();
			}

		}


	}

	SQL_DEL_6000_MEMBID();




	#############本登録をします。

	#VCON NEWSのメールマガジンは必須。


		$MgzID=$PCMGZID_03;
		SQL_INS_6017_MEMBID();



	###スピードプロモーションからの誘導の場合は、スピードプロモーションオーナーをつけます
	###スピードプロモーションオーナーの場合は、自分で設定した広告の掲載が可能となります

		
	#アフィリエイトで取得した親メンバーID
	$AdpmembID=$adspd;


		if ( length($AdpmembID) eq 0 ) {
		##スピードプロモーションへ登録しているオーナーであるときは、スピードプロモーションでのオーナー認識もつけます

			if ( length($OyamembID) eq 0 or $OyamembID eq $PCSYSTEMUSER_99  or $OyaEmail eq '') {
			}else{
			##親がいるとき
			##キーワードをメールアドレスにして検索します
				#検索の実行
				$PistrEMAIL = $OyaEmail;
				SQL_CHK_ADP6010_EMAIL();
				if ($intRet eq 0){
				#ユーザー該当なし

				}else{
				#ユーザー該当あり

					$ref = $sth->fetchrow_hashref();
					$AdpmembID = $ref->{'MEMBID'};

				}
			}
		}


	#	if ( $AdpmembID =~ /[^0-9]/ ) {
		if ( length($AdpmembID) eq 10 ) {
		}else{
			#半角英数字でないとき

			if (length($AdpmembID) eq 0){
			}else{


				$PistrANGOTONUM=$AdpmembID;
				COV_ANGOTONUM();
				$AAdpmembID=$PistrANGOTONUM;


				#さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
				$AdpmembID=$AAdpmembID;
				$AdpmembID = substr($AdpmembID + 10000000000,1,10);

			}

		}

		$PistrTRIMSTR = $AdpmembID;
		COV_TRIMSTR();
		$AdpmembID=$PistrTRIMSTR;

		if (length($AdpmembID) eq 0){

		}else{


		#本登録のみ検索

			#検索の実行
			$PistrMEMBID = $AdpmembID;
			SQL_CHK_ADP6010_MEMBID();

			if ($intRet eq 0){
			#ユーザー該当なし

				$AdpmembID=$PCSYSTEMUSER_99;

			}else{
			#ユーザー該当あり
				##追加、または更新します
				$PistrADPMEMBID=$AdpmembID;
				$PistrMEMBID=$MembID;
				SQL_CHK_6013_ADPMEMBIDMEMBID();
				if ($intRet eq 0){
				#ユーザー該当なし
					SQL_INS_6013_MEMBID();
				}else{
				#ユーザー該当あり
					SQL_UPD_6013_MEMBID();

				}
			}

		}








	}

##現在のイベント状況をチェックしてリンク先を変えます。


	$rr=1;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		$YImagefile='warau';
#	}elsif ($RndmsgID eq 1 ){
#	#ごきげんななめ
#		$YImagefile='karuibyoki';
#	}elsif ($RndmsgID eq 2 ){
#	#超ごきげんななめ
#		$YImagefile='omoibyoki';
#	}elsif ($RndmsgID eq 3 ){
#	#ショック
#		$YImagefile='syock';
	}else{
	#しらふ
		$YImagefile='';
	}

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	#ヘッダ表示
	DSP_HEAD();

	print "            <FORM action=$PCSSL_20/$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=ADPMEMBID value=\"$AdpmembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

##メンバー基本情報

	print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";




	print "        <font size=\"5\"color=\"#FF00FF\">ご登録ありがとうございます！</font><br>\n";
	print "        <hr>\n";
	print "        <p><font color=\"#FF66CC\"> ●</font>登録された $THnameさんには、下記以外にもサービスをご用意しております。是非ご活用ください。<br>\n";
	print "        <p>◆iモード対応のキャラクター育てゲーム「ツクル君」</p>\n";
	print "        <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
	print "          <tr> \n";
	print "            <td height=\"111\"> \n";
	print "              <div align=\"center\"><a href=./><img src=\"$PCIMAGFILE/tukuru2seityosirafu.gif\" border=0></a></div>\n";
	print "            </td>\n";
	#print "            <td valign=\"middle\" height=\"111\"> \n";
	#print "              <div align=\"center\"> \n";
	#print "                <p><font size=\"3\">◆i モード対応育てゲーム◆</font><br>\n";
	#print "                  <font size=\"3\"><b><font size=\"4\">ツクル君の育てゲーム</font></b></font> <br>\n";
	#print "                  <font size=\"3\">\n";
	#print "                  ツクル君を上手に育てて<br>\n";
	#print "                  たくさんの<b>GP</b>を 貯めて<br>\n";
	#print "                  商品をGETしよう！<br>\n";
	#print "                  </font>\n";
	#print "                  </p>\n";
	#print "              </div>\n";
	#print "            </td>\n";
	print "          </tr>\n";
	print "        </table>\n";



	print "        <p><font color=\"#FF66CC\">確認メールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";

	print "              <div align=\"center\"><a href=./login.htm>ログインページへ</a></div>\n";

	print "            </FORM>\n";


	#フッタ表示
	DSP_FUTTA();






exit;

}
1;

