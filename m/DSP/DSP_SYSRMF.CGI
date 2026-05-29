#!/usr/local/bin/perl
##########################################
#  MYCHOISのデータインポート処理  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_SYSRMF {

#use Shell qw(mysqldump);
#use Shell qw(ls);

	 $| = 1;

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>宛名不明のメールアドレスのデータインポート処理</TITLE>\n";
	print "<body>\n";
	print "宛名不明のメールアドレスのデータインポート処理中です・・・<br>\n";



#一旦吸い上げテーブルを初期化します。
	$query = " delete from WRK_EMAIL_NGS";
	$objDbh->do($query);


#MySQL のセキュリティで通常からの使用が出来なくなった
#	$query = " load data LOCAL infile '/home/homepage/public_html/m/MF.TAB1' into table WRK_EMAIL_NGS";
#	$objDbh->do($query);

	$TemplateLog = "/home/homepage/public_html/m/MF.TAB1";
	open (FHLOG,"<$TemplateLog");
	while (<FHLOG>){

		$Email=$_;

		##
		$query = " insert into WRK_EMAIL_NGS(";
		$query = $query."EMAIL";
		$query = $query.") VALUES (";
		$query = $query."'".$Email."'";
		$query = $query." )";
		$objDbh->do($query);

	}
	close(FHLOG);

#宛名不明アドレス
	$ls_sql1 = "select EMAIL from WRK_EMAIL_NGS ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

	$intRet = $reccount;


	$sthm=$sth;

	if ($intRet eq 0){
	}else{

		#ここで、宛名不明者のサービス停止
		#ユーザーがログインを実行すると、サービスの停止は解除されます。
		while($ref = $sthm->fetchrow_hashref()) {
			$Email = $ref->{'EMAIL'};

			chomp $Email;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrSINGQSTR = $Email;
			COV_SINGQSTR();
			$Email=$PistrSINGQSTR;

			print "$Email<br>\n";

			#リクエステムユーザーに存在するかをチェックします。
			$PistrEMAIL=$Email;
			SQL_CHK_R6010_EMAIL();
			if ($intRet eq 0){
				print "$Email 該当無し<br>\n";
			}else{
				$ref = $sth->fetchrow_hashref();
				$MembID = $ref->{'MEMBID'};
				#不明実績テーブルにインサートします。
				$PistrMEMBID=$MembID;
				SQL_CHK_R6066_MEMBID();
				if ($intRet eq 0){
					SQL_INS_R6066_MEMBID();
					#print "ここまで$query<br>\n";
				}else{
					$ref = $sth->fetchrow_hashref();
					$Cnt = $ref->{'CNT'};
					$Cnt++;
					SQL_UPD_R6066_MEMBID();
				}
			}

		}


		#ここで、宛名不明者が３回目の場合は、脱会ステータスにします。
		#サービスの復帰はありません。
		SQL_CHK_R6066_ALL();
		$sthmall=$sth;
		while($ref = $sthmall->fetchrow_hashref()) {
			$MembID = $ref->{'MEMBID'};
			$Cnt = $ref->{'CNT'};
			$Email = $ref->{'EMAIL'};

			if ($Cnt >= 5 ){
			#脱会ステータス
			#脱会処理を行います。

				$PistrMEMBID = $MembID;		  
				SQL_CHK_R6010_MEMBID();
				if ($intRet eq 0){
				#メンバー該当なし

				}else{
				#検索ＯＫ

					$ref = $sth->fetchrow_hashref();
				       	$MembID = $ref->{'MEMBID'};
				       	$Email = $ref->{'EMAIL'};
				       	$Hname = $ref->{'HNAME'};
				       	$Login = $ref->{'LOGIN'};
				       	$Membsts = $ref->{'MEMBSTS'};
				       	$Ybnno = $ref->{'YBNNO'};
				       	$Gp = $ref->{'GP'};

				       	$Hemail = $ref->{'HEMAIL'};

					#オプションの入力項目チェック
			        	$GyosyuID = $ref->{'GYOSYUID'};
			        	$NensyuID = $ref->{'NENSYUID'};
			        	$JyukyoID = $ref->{'JYUKYOID'};
			        	$AdrkenID = $ref->{'ADRKENID'};



				       	$Imode = $ref->{'IMODE'};



					if ($Imode eq $PCKANKYO_00){
					##PCモードのみ




						$PistrTAGSTR = $Hname;
						COV_TAGSTR();
						$THname=$PistrTAGSTR;


						SQL_UPD_R6010_MEMBSTS();

						SQL_DEL_R6017_MEMBID();

						
						#ここで、ＧＰを０にします。（初期化）

						$Getgp=$Gp;

						$Gp=$Gp-$Getgp;
						SQL_UPD_R6010_MEMBGP();

						$Getgpf=0-$Getgp;
						
						#ＧＰログ
						SQL_INS_R6050_GETGP();

					}

				}




				#宛名不明テーブルから削除します。
				SQL_DEL_R6066_MEMBID();

			}else{
			#サービス停止
			#ここでは、何もしない
			#ユーザールームでは、このテーブルに同じメンバーＩＤがあるかをチェックし、
			#該当する場合は、ワーニングを表示する
			#また、情報変更処理完了のときに、このテーブルから初期化することが出来ます。


			}
		}

	}



	print "宛名不明のメールアドレスのデータインポート処理<br>\n";
	print "が、完了しました。$KenCSkip $sys_mysqldump_log<br>\n";
	print "</body>\n";
	print "</HTML>\n";

}
1;

