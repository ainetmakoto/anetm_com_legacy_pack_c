#!/usr/local/bin/perl
##########################################
#  メッセージ表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_ADDADCONTENTOK {

	$Spdkuji = $in{'SPDKUJI'};
	$Dmsubject = $in{'DMSUBJECT'};

	if ($AC eq 'AEND') {
	#完了ボタン


		#ＤＵＰメニュー印字
		$InputErrMsg1 = "ありがとうございました。メッセージ登録が完了しました。";
		$InputErrMsg2 = "";
		require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
		DSP_RGMMAINMENU();


	}elsif ($AC eq 'AINS') {
	#登録ボタン

		$InputErrMsg3="";
		#if (length($AdcontID) eq 0 ) {
		#	$InputErrMsg1 = "メッセージ番号がスペースです。";
		#	$InputErrMsg2 = "スペースは登録できません。";
		#	DSP_INPUTERRMSG();
		#}

		$MaxnetID = 0;

		if (length($AdcontID) eq 0 ) {
		#ＮＥＴＩＤを採番します。

			SQL_CHK_6190_ADCONTIDALLORDERADCONTID();

			if ($intRet eq 0){

				$AdcontID = 1;
				####$AdcontID = substr($AdcontID + 100000000,1,8);

			}
			else {

				SQL_CHK_6190_MAXADCONTID();

				$ref = $sth->fetchrow_hashref();
				#最大シーケンス番号を取得します。
			       	$MaxnetID = $ref->{'MAXADCONTID'};
				if (length($MaxnetID) eq 0 ){
					$AdcontID = 1;
					####$AdcontID = substr($AdcontID + 100000000,1,8);
				}else{
					$MaxnetID = $MaxnetID + 1;
					$AdcontID = $MaxnetID;
					####$AdcontID = substr($AdcontID + 100000000,1,8);
				}
			}	
		}


		if ( $AdcontID =~ /[^0-9]/ ) {
		#}else{
			$InputErrMsg1 = "メッセージ番号を半角数字で入力してください。";
			DSP_INPUTERRMSG();
		}
		#if (length($Adcontdatenam) eq 0 ) {
		#	$InputErrMsg1 = "日付メッセージがスペースです。";
		#	$InputErrMsg2 = "スペースは登録できません。";
		#	DSP_INPUTERRMSG();
		#}
		#if (length($Adcontwrtnam) eq 0 ) {
		#	$InputErrMsg1 = "編集者メッセージがスペースです。";
		#	$InputErrMsg2 = "スペースは登録できません。";
		#	DSP_INPUTERRMSG();
		#}


		$PistrSINGQSTR2 = $Melmagx;
		COV_SINGQSTR2();
		$Melmagx=$PistrSINGQSTR2;


		$PistrADCONTID = $AdcontID;
		#メンバーＩＤのチェック
		SQL_CHK_6190_ADCONTID();
		if ($intRet eq 0){
		#新規追加


			SQL_INS_6190_ADCONTID();

	        	$Adcontdatenam = '';
	        	$Adcontwrtnam = '';
	        	$Url = '';
        		$Spdkuji = '';
	        	$Dmsubject = '';

		}
		else {
		#更新

			SQL_UPD_6190_ADCONTID();

	        	$Adcontdatenam = '';
	        	$Adcontwrtnam = '';
	        	$Url = '';
		       	$Spdkuji = '';
	        	$Dmsubject = '';

		}


		#デベロッパーツール募集メッセージ

		#明細を初期化します
		$PistrADCONTID=$AdcontID;
		SQL_DEL_6191_ADCONTID();


		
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
						SQL_INS_6191_ADCONTID();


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
				SQL_INS_6191_ADCONTID();


				$Melmagx="";
				$EFlg=1;
				$Spoint=$Spoint+15;

			}

			if ($EFlg eq 0){

				$Melmagx=$Melmagx.$SStr;

			}
			$EFlg=0;	
		
		}	

		$AdcontID='';

	#print "Content-type: text/html\n\n";
	#print "<HTML>\n";
	#print "<HEAD>\n";
	#print "<TITLE>メインメニュー</TITLE>\n";
	#print "<body>\n";
	#print "ここまで$query<br>\n";
	#print "</body>\n";
	#print "</HTML>\n";


		$AC='';


		#共通メッセージ登録印字
		require "$PCMOJPATH/DSP/DSP_ADDADCONTENT.CGI";
		DSP_ADDADCONTENT();

	}else {
	#削除ボタン

		$PistrADCONTID = $AdcontID;
		#削除
		SQL_DEL_6190_ADCONTID();

		#明細を初期化します
		$PistrADCONTID=$AdcontID;
		SQL_DEL_6191_ADCONTID();

		$AdcontID='';
	
        	$Adcontdatenam = '';
        	$Adcontwrtnam = '';
        	$Url = '';
        	$Spdkuji = '';
        	$Dmsubject = '';


		$AC='';

		#共通メッセージ登録印字
		require "$PCMOJPATH/DSP/DSP_ADDADCONTENT.CGI";
		DSP_ADDADCONTENT();
	}
}
1;

