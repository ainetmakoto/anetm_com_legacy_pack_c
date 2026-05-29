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
sub DSP_RWREGOK {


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


COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);


	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}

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

		require "$PCMOJPATH/DSP/NEWMB.CGI";
		NEWMB();

	#############本登録をします。

	#VCON NEWSのメールマガジンは必須ではありません。


		$PistrMEMBID = $MembID;
		SQL_UPD_6010_REGKBN();


		#$MgzID=$PCMGZID_03;
		#SQL_INS_6017_MEMBID();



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
		       	$Regkbn = $ref->{'REGKBN'};

		}

	}else{

		$ref = $sth->fetchrow_hashref();
	       	$MembID = $ref->{'MEMBID'};
	       	$Pass = $ref->{'PASS'};
	       	$Email = $ref->{'EMAIL'};
		$Hname = $ref->{'HNAME'};
	       	$XNkyymd = $ref->{'NKYYMD'};
	       	$XNkytim = $ref->{'NKYTIM'};
	       	$Regkbn = $ref->{'REGKBN'};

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

	}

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
	print "        <p><font color=\"#FF66CC\"> ●ご利用ありがとうございます！</font><br></p>\n";

	print "        <p><font color=\"#FF66CC\">受付完了確認メールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";
	print "      $printdsp<br>\n";

	print "              <div align=\"center\"><a href=./login.htm>ログインページへ</a></div>\n";

	print "            </FORM>\n";

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doSaveCookie(strobjName,obj)\n";
	print "{\n";
	print "   objName = strobjName;\n";
	print "   objDay = 7;\n";
	print "\n";
	print "   objPATHName = \"/r/\";\n";
	#print "   objPATHName = \"/test/r/\";\n";
	print "   objDOMAINName = \"anetm.com\";\n";
	print "\n";
	print "   setDay = new Date();\n";
	print "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	print "   strDay = setDay.toGMTString();\n";
	print "\n";
	print " \n";
	print "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
	print "\n";
	print "\n";
	print "}\n";
	print "\n";
	print "doSaveCookie('EMAIL','$Email');\n";
	print "\n";
	print "\n";


###フレームを呼び出します。
#
#	print "	setTimeout(\"doDSPPAGE()\", 3000);\n";
#
#	print "function doDSPPAGE()\n";
#	print "{\n";
#	#print "document.location.href = 'http://warashi.com/m/mf.htm';\n";
#	print "document.location.href = 'http://requestem.com/m/mf.htm';\n";
#	print "}\n";
#
#	#print "document.location.href = 'http://warashi.com/test/m/mf.htm';\n";
	print "//-->\n";
	print "</script>\n";



	#フッタ表示
	DSP_FUTTA();






exit;

}
1;

