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
	if ( length($OyamembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($OyamembID) eq 0){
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

	if (length($OyamembID) eq 0){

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


	$MgzID=$PCMGZID_03;
	SQL_INS_6017_MEMBID();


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


	if ( length($AdpmembID) eq 0 ) {
	##スピードプロモーションへ登録しているオーナーであるときは、スピードプロモーションでのオーナー認識もつけます

		if ( length($OyamembID) eq 0 or $OyamembID eq $PCSYSTEMUSER_99  or $OyaEmail eq '') {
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
	if ( length($AdpmembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($AdpmembID) eq 0){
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

	if (length($AdpmembID) eq 0){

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





##現在のイベント状況をチェックしてリンク先を変えます。


	$rr=1;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		$YImagefile='warau';
#	}elsif ($RndmsgID eq 1 ){
#	#ごきげんななめ
#		$YImagefile='karuibyoki';
#	}elsif ($RndmsgID eq 2 ){
#	#超ごきげんななめ
#		$YImagefile='omoibyoki';
#	}elsif ($RndmsgID eq 3 ){
#	#ショック
#		$YImagefile='syock';
	}else{
	#しらふ
		$YImagefile='';
	}

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	#ヘッダ表示
	DSP_HEAD();

	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=ADPMEMBID value=\"$AdpmembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

##メンバー基本情報

	print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";




	print "        <font size=\"5\"color=\"#FF00FF\">ご登録ありがとうございます！</font><br>\n";
	print "        <hr>\n";
	print "        <p><font color=\"#FF66CC\"> ●</font>登録された $THnameさんには、下記以外にもサービスをご用意しております。是非ご活用ください。<br>\n";
	print "        <p>◆iモード対応のキャラクター育てゲーム「ツクル君」</p>\n";
	print "        <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
	print "          <tr> \n";
	print "            <td height=\"111\"> \n";
	print "              <div align=\"center\"><a href=./><img src=\"$PCIMAGFILE/tukuru2seityosirafu.gif\" border=0></a></div>\n";
	print "            </td>\n";
	#print "            <td valign=\"middle\" height=\"111\"> \n";
	#print "              <div align=\"center\"> \n";
	#print "                <p><font size=\"3\">◆i モード対応育てゲーム◆</font><br>\n";
	#print "                  <font size=\"3\"><b><font size=\"4\">ツクル君の育てゲーム</font></b></font> <br>\n";
	#print "                  <font size=\"3\">\n";
	#print "                  ツクル君を上手に育てて<br>\n";
	#print "                  たくさんの<b>GP</b>を 貯めて<br>\n";
	#print "                  商品をGETしよう！<br>\n";
	#print "                  </font>\n";
	#print "                  </p>\n";
	#print "              </div>\n";
	#print "            </td>\n";
	print "          </tr>\n";
	print "        </table>\n";



	print "        <p><font color=\"#FF66CC\">確認メールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";

	print "              <div align=\"center\"><a href=./login.htm>ログインページへ</a></div>\n";

	print "            </FORM>\n";


	#フッタ表示
	DSP_FUTTA();






exit;

}
1;

