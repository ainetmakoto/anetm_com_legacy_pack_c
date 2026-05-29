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
sub DSP_NEWMEMBTRKOK {


#	if ($Kiyakuok eq 'SINAI'){
#
#		$Urlnam = $PCHOME_10;
#		#print "Location: $Urlnam\n\n";
#
#		print "Content-type: text/html\n\n";
#		print "<HTML>\n";
#		print "<HEAD>\n";
#		print "<TITLE>メインメニュー</TITLE>\n";
#		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#		#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Urlnam>\n";
#		print "	<SCRIPT language=JavaScript>\n";
#		print " <!--\n";
#		print "		document.location.href = '$Urlnam';\n";
#		print "	//-->\n";
#		print "	</SCRIPT>\n";
#		print "</HEAD>\n";
#		print "<body >\n";
#		#print "<a href=\"$Urlnam\">１０秒たっても 表\示されない場合、ここをクリックして下さい。</a><br>\n";
#
#		print "</body>\n";
#		print "</HTML>\n";
#		exit;
#	}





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






	##ＰＣ環境(HTML)利用のスイッチをＯＮ
	$Imode=$PCKANKYO_00;



	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_KMEMBDATAINS.CGI";
	CHK_KMEMBDATAINS();


#############本登録をします。

	require "$PCMOJPATH/DSP/NEWMB.CGI";
	NEWMB();

#############本登録をします。

#VCON NEWSのメールマガジンは必須。


	$MgzID=$PCMGZID_01;
	SQL_INS_6017_MEMBID();

	$YKOKUMGZChk=$in{'YKOKUMGZ'};
	if ($YKOKUMGZChk eq 'on' or $YKOKUMGZChk eq 1){
	##予告マガジンを購読します

		$MgzID=$PCMGZID_02;
		SQL_INS_6017_MEMBID();
	}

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

###スピードプロモーションからの誘導の場合は、スピードプロモーションオーナーをつけます
###スピードプロモーションオーナーの場合は、自分で設定した広告の掲載が可能となります

	
#アフィリエイトで取得した親メンバーID
$AdpmembID=$adspd;


	if ( sub_p16strlength($AdpmembID) eq 0 ) {
	##スピードプロモーションへ登録しているオーナーであるときは、スピードプロモーションでのオーナー認識もつけます

		if ( sub_p16strlength($OyamembID) eq 0 or $OyamembID eq $PCSYSTEMUSER_99  or $OyaEmail eq '') {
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
	if ( sub_p16strlength($AdpmembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (sub_p16strlength($AdpmembID) eq 0){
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

	if (sub_p16strlength($AdpmembID) eq 0){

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





	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	#ヘッダ表示
	DSP_HEAD();

	print "        <div align=\"center\"><br>\n";
	print "          <br>\n";
	print "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご登録ありがとうございました。</font></b></font><br>\n";
	print "          <br>\n";
	print "        <p><font color=\"#FF66CC\">確認メールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";
	print "<br />\n";
	print "携帯など、メールアドレスの受信設定で制限されている方は、「 \@anetm.com 」からのメールを許可してください。<br />\n";
	print "<br />\n";
	print "          <br>\n";
	print  "<br>\n";
	print  "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	print  "<h1>\n";
	print  "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	print  "</h1>\n";
	print  "<br>\n";
	print  "<br>\n";
	print  "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	print  "<h1>\n";
	print  "<a href=\"https://market.android.com/details?id=com.anetm.www.sevenbingo&feature=search_result\" target=\"_blank\">Adroid アプリ版のダウンロード</a><br>\n";
	print  "</h1>\n";
	print  "<br>\n";
	print  "<br>\n";
	print "          <br>\n";
	print "          <a href=\"index.htm\">戻る</a><br>\n";
	print "          <br>\n";
	print "        </div>\n";


	#フッタ表示
	DSP_FUTTA();


exit;

}
1;

