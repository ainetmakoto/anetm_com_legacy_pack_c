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
sub CHK_DTDMDATAINS {




	#採番方法は、シーケンス番号です。
	SQL_CHK_6185_ALL();


	if ($intRet eq 0){

		$OderID = 1;
		#すばやく更新
		SQL_INS_6185_ODERID();

	}
	else {


		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$MaxoderID = $ref->{'ODERID'};
		$MaxoderID = $MaxoderID + 1;

		$OderID = $MaxoderID;
		#すばやく更新
		SQL_UPD_6185_ODERID();

	}	


	#オーダーステータスは、掲載中
	$Odersts=$PCODERSTS_60;

	#返信回数
	$Dmcount=0;


################
	#６分経過しないと１００％で宝箱はからです。
	$PistrADDTIME = -0.01;
	COV_TIME();


	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$ODRtrk=$Kymd.$Ktim;


	#直前で、時刻を見て、６分以内の場合は、更新しません。
	#リクエステムユーザーIDで登録します。
	$PistrMEMBID=$MembID;
	SQL_CHK_6180_MEMBIDYMDTIM();
	if ($intRet eq 0){

	       	$Nowtrkymd = '00000000';
	       	$Nowtrktim = '00:00:00';
	}
	else {
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$Nowtrkymd = $ref->{'TRKYMD'};
	       	$Nowtrktim = $ref->{'TRKTIM'};

	}	



	$NOWtrk=$Nowtrkymd.$Nowtrktim;



	if ( $ODRtrk gt $NOWtrk ){

		#オーダーとして登録します。
		SQL_INS_6180_ODERID();

		#明細情報を登録します。


		#デベロッパーツール募集メッセージ

		#明細を初期化します
		$PistrODERID=$OderID;
		SQL_DEL_6181_ODERID();


		
		#広告を改行で分解取得する
		$Melmagseq=0;
		$Kseq=0;
		$Spoint=0;

		#$Melmag = $Melmag."\n";

		$PistrDQKSTR2=$Melmagx;
		COV_DQKSTR2();
		$Melmagxz=$PistrDQKSTR2;



		$TLength=length($Melmagxz);

		$Melmagx="";
		$EFlg=0;
		while(1) {
			$Kseq++;
			$SStr=substr($Melmagxz,$Spoint,1);
			$SStr2=substr($Melmagxz,$Spoint,16);
			$SLength=length($SStr);

			if ($Spoint >= $TLength  ){

				#最期に改行がなければ、改行とみなしレコード追加をする
				if ($Spoint >= 16){
					$SStr2=substr($Melmagxz,$Spoint-15,16);

					if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
					}else{
						$Melmagseq++;

						#広告明細をインサート
						SQL_INS_6181_ODERID();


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
				SQL_INS_6181_ODERID();


				$Melmagx="";
				$EFlg=1;
				$Spoint=$Spoint+15;

			}

			if ($EFlg eq 0){

				$Melmagx=$Melmagx.$SStr;

			}
			$EFlg=0;	
		
		}	

		#デベロッパーツール検索条件限定テーブル（公開許可テーブル）
		#オーダーとして登録します。
		###SQL_INS_6183_ODERID();




	}else{

		$InputErrMsg1 = "もうしばらくおまちください。";
		DSP_INPUTERRMSG();

	}


}
1;
