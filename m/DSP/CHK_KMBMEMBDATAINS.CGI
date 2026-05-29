#!/usr/local/bin/perl
##########################################
#  ユーザー情報処理  2000.02.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  確認メール配信後、１週間クレームがなければ完了
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_KMBMEMBDATAINS {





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

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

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


				##紹介した親にボーナスを配当します
				$MembIDNOW=$MembID;

				$MembID=$OyamembID;
				
				$Getgp=1000000;
				#デフォルト値の設定を変更
				$Addgp=$Getgp;
				$PistrMEMBID=$MembID;
				SQL_UPD_6010_MEMBADDGP();

				$Getgpf=0+$Getgp;

				#ＧＰログ
				SQL_INS_6050_GETGP();


				$MembID=$MembIDNOW;

			}

		}


	}

	SQL_DEL_6000_MEMBID();


}
1;

