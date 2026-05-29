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
sub CHK_MGZDMDATAINS {

	#予約情報の初期化
	
	$Msubject=$Mailtitle;
	$Mfrom=$Mailfrom;
	$Mgzcnt=0;
	$Odersts=$PCODERSTS_50;
	$Strymd=$Maxseq9;
	$Strtim=$Maxseq10;
	$Endymd='配信待ち';
	$Endtim='配信待ち';


$MailtypeID=110;

	#採番方法は、マガジンごとのシーケンス番号です。
	$PistrMGZID=$MgzID;
	SQL_CHK_6930_MAXMGZSEQ();

	if ($intRet eq 0){

		$Mgzseq = '1';

	}
	else {

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$Mgzseq = $ref->{'MAXMGZSEQ'};
		$Mgzseq = $Mgzseq + 1;

	}


	#メールマガジンメッセージ

	#明細を初期化します
	$PistrMGZID=$MgzID;
	$PistrMGZSEQ=$Mgzseq;
	SQL_DEL_6931_MGZIDMGZSEQ();


	
	#メールマガジンを改行で分解取得する
	$Melmagseq=0;
	$Kseq=0;
	$Spoint=0;


	$PistrDQKSTR2=$Melmagx;
	COV_DQKSTR2();
	$Melmagxz=$PistrDQKSTR2;

	$TLength=sub_p16strlength($Melmagxz);

	$Melmagx="";
	$EFlg=0;
	while(1) {
		$Kseq++;
		$SStr=substr($Melmagxz,$Spoint,1);
		$SStr2=substr($Melmagxz,$Spoint,16);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){

			#最期に改行がなければ、改行とみなしレコード追加をする
			if ($Spoint >= 16){
				$SStr2=substr($Melmagxz,$Spoint-15,16);

				if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
				}else{
					$Melmagseq++;

					#メールマガジン明細をインサート
					SQL_INS_6931_MGZIDMGZSEQ();


					$Melmagx="";
					$EFlg=1;
					$Spoint=$Spoint+15;

				}

			}

			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>" ){

			$Melmagseq++;

			#明細をインサート
			SQL_INS_6931_MGZIDMGZSEQ();


			$Melmagx="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Melmagx=$Melmagx.$SStr;

		}
		$EFlg=0;	
	
	}	






##マガジンの予約情報を追加します。

	$PistrMGZID=$MgzID;
	$PistrMGZSEQ=$Mgzseq;
	SQL_CHK_6930_MGZIDMGZSEQ();

	if ($intRet eq 0){
	#ユーザー該当なし

		SQL_INS_6930_MGZIDMGZSEQ();

		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6930_MGZIDMGZSEQ();

		if ($intRet eq 0){

			$Mgzcnt=0;
	
		       	$Strymd = '';
		       	$Strtim = '';

		       	$Endymd = '';
		       	$Endtim = '';

			$MailtypeID = '';

			$Msubject='';
			$Mfrom = '';

		}else{

			$ref = $sth->fetchrow_hashref();

		       	$Strymd = $ref->{'STRYMD'};
		       	$Strtim = $ref->{'STRTIM'};

		       	$Endymd = $ref->{'ENDYMD'};
		       	$Endtim = $ref->{'ENDTIM'};

			$MailtypeID = $ref->{'MAILTYPEID'};

			$Msubject = $ref->{'MSUBJECT'};
			$Mfrom = $ref->{'MFROM'};

		}


#		$PistrMAILTYPEID=$MailtypeID;
#		SQL_CHK_6480_MAILTYPEID();
#		while($ref = $sth->fetchrow_hashref()) {
#	        	$Mailtypenam = $ref->{'MAILTYPENAM'};
#		}

	}else{

	}


	#マガジン情報を獲得します。
	#引数に値をセット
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



}
1;

