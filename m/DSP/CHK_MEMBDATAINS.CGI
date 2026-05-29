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
sub CHK_MEMBDATAINS {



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
	SQL_CHK_6010_MEMBIDALLSTS();

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet eq 0){
	#新規追加する


		#SQL_INS_6010_MEMBID();

	}else{
	#すでに登録済みの場合は、無視


		$ref = $sth->fetchrow_hashref();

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

		SQL_UPD_6010_MEMBID();

		#オプションの入力状況に応じて変化
		#ただし、未設定からの入力に限ります。
		#最低０ＧＰアップします。
		$Gp=$OldGp;
		$Getgp=0;


		if ($OldJyusyoID eq $PCOPTTYPE_100){
			if ($JyusyoID eq $PCOPTTYPE_100){
			}else{
				$Getgp=$Getgp+6000;
			}
		}
		if ($OldAdrkenID eq $PCOPTTYPE_100){
			if ($AdrkenID eq $PCOPTTYPE_100){
			}else{
				$Getgp=$Getgp+6000;
			}
		}


		#デフォルト値の設定を変更
		$Gp=$Gp+$Getgp;
		SQL_UPD_6010_MEMBGP();

		$Getgpf=0+$Getgp;

		#ＧＰログ
		SQL_INS_6050_GETGP();

		if ($Getgp eq 0){
			$Gpmsg='メンテナンスありがとうございます。';
		}else{
			$Gpmsg="オプション設定ありがとうございます。$Getgp GP獲得。";
		}

	}



}
1;

