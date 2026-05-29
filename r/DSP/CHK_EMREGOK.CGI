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
sub CHK_EMREGOK {

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);

if (sub_p16strlength($Email) eq 0){
	$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスが空白です。";
	##DSP_INPUTERRMSG();

}else{



	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	##フリー版のビンゴゲーム参加版

	##メールアドレスで会員検索を行ってアクセスキーを取得します
	$PistrEMAIL=$Email;
	SQL_CHK_6010_EMAIL();
	if ($intRet eq 0){

		$SyID=$PCSYID_99;

		$MembID=$PCSYSTEMUSER_99;

	#アフィリエイトで取得した親メンバーID
	$OyamembID=$age;


	#	if ( $OyamembID =~ /[^0-9]/ ) {
		if ( sub_p16strlength($OyamembID) eq 10 ) {
		}else{
			#半角英数字でないとき

			if (sub_p16strlength($OyamembID) eq 0){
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

		$PistrSINGQSTR = $OyamembID;
		COV_SINGQSTR();
		$OyamembID=$PistrSINGQSTR;

		if (sub_p16strlength($OyamembID) eq 0){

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





		#Ｉモードのみで利用のスイッチをＯＮ
		$Imode=$PCKANKYO_10;

		##メールアドレスのみをセット
		$Regkbn=$PCREGKBNID_01;

		$secid=$year.$mon.$mday.$hour.$min.$sec;
		##デフォルトでハンドル名を決めておきます
		$Hname='匿名希望'.$secid;

		##デフォルトでパスワードを決めておきます
		$Pass= $sec + $year + $mday;

		##デフォルト
		$Ybnno='000-00000';
		$AdrkenID=0;
		$SexID=0;
		$Birthdaynen='1900';
		$MonthID='1';
		$DayID='1';
		$Login=0;
		$JyusyoID=0;
		$SyokuID=0;

		if ($GameID eq 1){
			$Gamename='七福神のメールでビンゴ！';
		}else{
			$Gamename='七福神の';
		}

		#ＤＢ更新
		#メンバー基本情報
		require "$PCMOJPATH/DSP/CHK_KMEMBDATAINS.CGI";
		CHK_KMEMBDATAINS();


	#############本登録をします。

		require "$PCMOJPATH/DSP/ISDNEWMB.CGI";
		ISDNEWMB();

	#############本登録をします。

	#VCON NEWSのメールマガジンは必須ではありません。


		$PistrMEMBID = $MembID;
		SQL_UPD_6010_REGKBN();



		$MgzID=$PCMGZID_04;
		SQL_INS_6017_MEMBID();


		SQL_UPD_6010_IMODE();



		##フリー版の購読をすべてユーザー版に切り替えます
		$PistrEMAIL=$Email;
		SQL_CHK_6037_EMAIL();
		$sthm = $sth;
		if ($intRet eq 0){

		}else{

			while($ref = $sthm->fetchrow_hashref()) {
	        		$Email = $ref->{'EMAIL'};
	        		$MgzID = $ref->{'MGZID'};
				$PistrEMAIL=$Email;
				SQL_CHK_6010_EMAIL();
				if ($intRet eq 0){

				}else{

					$ref = $sth->fetchrow_hashref();
		        		$MembID = $ref->{'MEMBID'};
					SQL_INS_6017_MEMBID();
					SQL_DEL_6037_MGZIDEMAIL();
				}
			}
		}


		##フリー版のビンゴゲーム参加版

		##メールアドレスで会員検索を行ってアクセスキーを取得します
		$PistrEMAIL=$Email;
		SQL_CHK_6010_EMAIL();
		if ($intRet eq 0){

			$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスまたはパスワード登録されていません。";
			DSP_INPUTERRMSG();

		}else{

			$ref = $sth->fetchrow_hashref();
		       	$MembID = $ref->{'MEMBID'};
		       	$Pass = $ref->{'PASS'};
		       	$Email = $ref->{'EMAIL'};
			$Hname = $ref->{'HNAME'};
		       	$XNkyymd = $ref->{'NKYYMD'};
		       	$XNkytim = $ref->{'NKYTIM'};

		}

	}else{

		$ref = $sth->fetchrow_hashref();
	       	$MembID = $ref->{'MEMBID'};
	       	$Pass = $ref->{'PASS'};
	       	$Email = $ref->{'EMAIL'};
		$Hname = $ref->{'HNAME'};
	       	$XNkyymd = $ref->{'NKYYMD'};
	       	$XNkytim = $ref->{'NKYTIM'};

		require "$PCMOJPATH/MAIL/MAIL_ISDMEMBPASS01.CGI";
		MAIL_ISDMEMBPASS01();

	}





	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;



	##各ゲームにおけるデフォルト設定を行います

	##ビンゴゲーム
	##任意でカード設定の場合はカード配列のチェックを行い
	##任意でカード設定でない場合は、デフォルトで配置します。
	##デフォルトは自動


	##かけっこ
	##デフォルトは観戦


	##めくりっこ２、育てゲーム３、ピース名鑑はFlash であり、
	##デフォルト設定はありません

	##カルトクイズは、
	##デフォルト設定はありません
$printdsp='';

	if ($GameID eq 1){
	##ビンゴゲーム
		require "$PCMOJPATH/DSP/DSP_FRBINGO.CGI";
		DSP_FRBINGO();

	}elsif ($GameID eq 2){
	##かけっこ

	}else{
	##今回は登録のみ

	}

}

}
1;

