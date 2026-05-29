#!/usr/local/bin/perl
##########################################
#  ユーザー情報処理  2000.02.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  確認メール配信後、１週間クレームがなければ完了
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub CHK_MGZDATAINS {



	#まず、ユーザーＩＤを確定します。
	if ($MgzID eq $PCSYSTEMUSER_99 ) {
	#ユーザーＩＤを採番します。


		#採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
		SQL_CHK_6920_ALL();


		if ($intRet eq 0){

			$MgzID = '1';
			#すばやく更新
			SQL_INS_6920_MGZID();

		}
		else {


			$ref = $sth->fetchrow_hashref();
			#最大シーケンス番号を取得します。
		       	$MaxmembID = $ref->{'MGZID'};
			$MaxmembID = $MaxmembID + 1;

			$MgzID = $MaxmembID;
			#すばやく更新
			SQL_UPD_6920_MGZID();

		}	

	}else{
	#既存のユーザーＩＤを使用します。


	}


	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMGZID = $MgzID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6910_MGZID();


    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet eq 0){
	#新規追加する

#懸賞は、重複でメールアドレスを入力を許可する

#		#ここで、メールアドレスの重複をチェックする
#		$PistrEMAIL=$Email;
#		SQL_CHK_6910_EMAIL();
#		if ($intRet eq 0){
#		#新規追加する
#	
#		}else{
#		#メールアドレスがすでにある
#
#			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
#			$InputErrMsg2 = "重複の登録はできません。";
#			DSP_INPUTERRMSG();
#
#		}
#
#
#		#ここで、メールアドレスの重複をチェックする
#		$PistrEMAIL=$Email;
#		SQL_CHK_6910_EMAIL();
#		if ($intRet eq 0){
#		#新規追加する
#	
#		}else{
#		#メールアドレスがすでにある
#
#			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
#			$InputErrMsg2 = "重複の登録はできません。";
#			DSP_INPUTERRMSG();
#
#		}



	    	$Nkyymd = $Loginymd;
    		$Nkytim = $Logintim;


		SQL_INS_6910_MGZID();


		#検索の実行
		$PistrMGZID = $MgzID;
		SQL_CHK_6910_MGZID();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし



	        	$Email = '';
	        	$Melmagnam = '';
	        	$Bigmsg = '';
	        	$Simei = '';
	        	$Url = 'http://';
		       	$Hksyuki = '';
		       	$Hkmon = '0';
		       	$Hktue = '0';
		       	$Hkweb = '0';
		       	$Hkthu = '0';
		       	$Hkfri = '0';
		       	$Hksat = '0';
		       	$Hksun = '0';





		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


		}


		#仮登録完了のメールを発信する
		#require "$PCMOJPATH/MAIL/MAIL_KMEMBTRK.CGI";
		#MAIL_KMEMBTRK();


	}else{
	#すでに登録済みの場合は、無視

		SQL_UPD_6910_MGZID();

	}



	#イメージ


	#明細を初期化します
	$PistrMGZID=$MgzID;
	SQL_DEL_6914_MGZID();


	
	#広告を改行で分解取得する
	$Mgzimgseq=0;
	$Kseq=0;
	$Spoint=0;

	#$Mgzimg = $Mgzimg."\n";

	$PistrDQKSTR2=$Mgzimg;
	COV_DQKSTR2();
	$Mgzimgz=$PistrDQKSTR2;

	$TLength=sub_p16strlength($Mgzimgz);

	$Mgzimg="";
	$EFlg=0;
	while(1) {
		$Kseq++;
		$SStr=substr($Mgzimgz,$Spoint,1);
		$SStr2=substr($Mgzimgz,$Spoint,16);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){

			#最期に改行がなければ、改行とみなしレコード追加をする
			if ($Spoint >= 16){
				$SStr2=substr($Mgzimgz,$Spoint-15,16);

				if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
				}else{
					$Mgzimgseq++;

					#広告明細をインサート
					SQL_INS_6914_MGZID();


					$Mgzimg="";
					$EFlg=1;
					$Spoint=$Spoint+15;

				}

			}

			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>" ){

			$Mgzimgseq++;

			#明細をインサート
			SQL_INS_6914_MGZID();


			$Mgzimg="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Mgzimg=$Mgzimg.$SStr;

		}
		$EFlg=0;	
	
	}	




	#情報メッセージ

	#明細を初期化します
	$PistrMGZID=$MgzID;
	SQL_DEL_6915_MGZID();


	
	#広告を改行で分解取得する
	$Mgzsetseq=0;
	$Kseq=0;
	$Spoint=0;

	#$Mgzset = $Mgzset."\n";

	$PistrDQKSTR2=$Mgzset;
	COV_DQKSTR2();
	$Mgzsetz=$PistrDQKSTR2;

	$TLength=sub_p16strlength($Mgzsetz);

	$Mgzset="";
	$EFlg=0;
	while(1) {
		$Kseq++;
		$SStr=substr($Mgzsetz,$Spoint,1);
		$SStr2=substr($Mgzsetz,$Spoint,16);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){

			#最期に改行がなければ、改行とみなしレコード追加をする
			if ($Spoint >= 16){
				$SStr2=substr($Mgzsetz,$Spoint-15,16);

				if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
				}else{
					$Mgzsetseq++;

					#広告明細をインサート
					SQL_INS_6915_MGZID();


					$Mgzset="";
					$EFlg=1;
					$Spoint=$Spoint+15;

				}

			}

			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>" ){

			$Mgzsetseq++;

			#明細をインサート
			SQL_INS_6915_MGZID();


			$Mgzset="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Mgzset=$Mgzset.$SStr;

		}
		$EFlg=0;	
	
	}	



}
1;

