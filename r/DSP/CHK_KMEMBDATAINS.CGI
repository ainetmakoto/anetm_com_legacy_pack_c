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
sub CHK_KMEMBDATAINS {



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

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

		}


		#ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_6010_EMAIL();
		if ($intRet eq 0){
		#新規追加する
	
		}else{
		#メールアドレスがすでにある

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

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

}
1;

