#!/usr/local/bin/perl
##########################################
#  懸賞検索結果表示  2000.09.14
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBKENSAKOK {

##仮登録テーブル、本登録テーブルをそれぞれ検索します。


	if ($AC eq 'end') {
	#完了ボタン


		#ＤＵＰメニュー印字
		$InputErrMsg1 = "ありがとうございました。メッセージ登録が完了しました。";
		$InputErrMsg2 = "";
		require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
		DSP_ANMMAINMENU();
	}



#####まず本登録テーブルから

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$Hname=$PistrSINGQSTR;


	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	if (length($Email) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6010.".EMAIL Like '".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '%".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '%".$Email."'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '".$Email."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6010.".EMAIL Like '".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '%".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '%".$Email."'";
			$Kensak .= " OR ".$PCTABLE_6010.".EMAIL Like '".$Email."'";
			$Kensak .= ")";
		}
	}

	if (length($Hname) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6010.".HNAME Like '".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '%".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '%".$Hname."'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '".$Hname."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6010.".HNAME Like '".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '%".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '%".$Hname."'";
			$Kensak .= " OR ".$PCTABLE_6010.".HNAME Like '".$Hname."'";
			$Kensak .= ")";
		}
	}



	#最後の入会日付時刻以上をみます。
	if (length($Sjyoken1) eq 0 or length($Sjyoken2) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "  (CONCAT(".$PCTABLE_6010.".NKYYMD ";
			$Kensak .= " , ".$PCTABLE_6010.".NKYTIM )";
			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";

		}else{
			$Kensak .= " AND (CONCAT(".$PCTABLE_6010.".NKYYMD ";
			$Kensak .= " , ".$PCTABLE_6010.".NKYTIM )";
			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";
		}
	}




	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";
	print "<title>バーチャルユーザーの問い合わせを対応するサーチ編</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "\n";
	print "<meta name=\"description\" content=\"お得な\">\n";
	print "<meta name=\"keywords\" content=\"探し物,コミュニケーション,開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
	print "\n";
	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";



	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<FORM ACTION=\"$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr valign=\"top\"> \n";
	print "    <td> <br>\n";
	print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	print "        <tr> \n";
	#print "          <td colspan=\"2\" height=\"13\"><font size=\"2\">｜<a href=\"$PCCGINAME_00?SC=DSP_MEMBKENSAK\"> \n";
	#print "            検索ページへ</a>｜</font></td>\n";
	print "<td><INPUT TYPE=button NAME=AEnd VALUE=ユーザールームに戻る onClick=doIt('DSP_ANMMAINMENU','')></td>\n";
	print "<td><INPUT TYPE=button NAME=AEnd VALUE=検索に戻る onClick=doIt('DSP_MEMBKENSAK','')></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <p>　</p>\n";
	print "      <p align=\"center\">　</p>\n";
	print "      <blockquote>\n";






	print "        <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";






	$r=0;
	$rflg=0;
	if ($Maxseq eq 0 or length($Maxseq) eq 0){
		#無制限
		$rflg=1;


	}else{

	}


	$PistrKENSAK = $Kensak;
	SQL_CHK_6010_ALLKENSAK2();
	$sthm = $sth;

	#最初の検索か？
	if ($Maxseq4 eq 1){

		$Maxseq2=$intRet;
	}

	if ($intRet eq 0){

		print "★正会員マスタに該当しませんでした。<br>\n";
	}


	while($ref = $sthm->fetchrow_hashref()) {

		$r++;

		if ($rflg eq 0){
			if ($r >$Maxseq){
				last;
			}
		}

		print "          <tr> \n";
		print "            <td >\n";

		$VPzpoint=0;

        	$VMembID = $ref->{'MEMBID'};
        	$VEmail = $ref->{'EMAIL'};
        	$VHname = $ref->{'HNAME'};
        	$VPass = $ref->{'PASS'};
        	$VYbnno = $ref->{'YBNNO'};
        	$VGp = $ref->{'GP'};
        	$VVp = $ref->{'VP'};
        	$VSexID = $ref->{'SEXID'};
        	$VHemail = $ref->{'HEMAIL'};
        	$VBirthdaynen = $ref->{'BIRTHDAYNEN'};
        	$VMonthID = $ref->{'MONTHID'};
        	$VDayID = $ref->{'DAYID'};
        	$VSyokuID = $ref->{'SYOKUID'};
        	$VAdrkenID = $ref->{'ADRKENID'};
        	$VOyamembID = $ref->{'OYAMEMBID'};


	       	$VLogin = $ref->{'LOGIN'};
	       	$VNkyymd = $ref->{'NKYYMD'};
	       	$VNkytim = $ref->{'NKYTIM'};

	       	$VMembsts = $ref->{'MEMBSTS'};

	       	$VTrkymd = $ref->{'TRKYMD'};
	       	$VTrktim = $ref->{'TRKTIM'};


		##各条件ここから############################

		$PistrMONTHID=$VMonthID;
		SQL_CHK_6380_MONTHID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VMonthID = $ref->{'MONTHID'};
	        	$VMonthnam = $ref->{'MONTHNAM'};
		}

		$PistrDAYID=$VDayID;
		SQL_CHK_6390_DAYID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VDayID = $ref->{'DAYID'};
	        	$VDaynam = $ref->{'DAYNAM'};
		}

		$PistrSEXID=$VSexID;
		SQL_CHK_6310_SEXID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VSexID = $ref->{'SEXID'};
	        	$VSexnam = $ref->{'SEXNAM'};
		}

		$PistrSYOKUID=$VSyokuID;
		SQL_CHK_6400_SYOKUID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VSyokuID = $ref->{'SYOKUID'};
	        	$VSyokunam = $ref->{'SYOKUNAM'};
		}


		$PistrADRKENID=$VAdrkenID;
		SQL_CHK_6330_ADRKENID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VAdrkenID = $ref->{'ADRKENID'};
	        	$VAdrkennam = $ref->{'ADRKENNAM'};
		}






		##各条件ここまで############################




		#リンク
		#ログインできるのは、MEMBSTS=10 のときだけ
		if ($VMembsts eq $PCMEMBSTS_10){		
			print "<a href=\"$PCCGINAME_00?SC=DSP_MEMBLOGINCHK&EMAIL=$VEmail&PASS=$VPass&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">\n";
		}

		print "<br>\n";
		
		#ここで、概略を表示します
		#メールアドレス
		$PistrTAGSTR = $VEmail;
		COV_TAGSTR();
		$TVEmail=$PistrTAGSTR;

		#ハンドル名
		$PistrTAGSTR = $VHname;
		COV_TAGSTR();
		$TVHname=$PistrTAGSTR;

		#パスワード
		$PistrTAGSTR = $VPass;
		COV_TAGSTR();
		$TVPass=$PistrTAGSTR;


		#ＧＰ
		$PistrTAGSTR = $VGp;
		COV_TAGSTR();
		$TGp=$PistrTAGSTR;

		#ログイン回数
		$PistrTAGSTR = $VLogin;
		COV_TAGSTR();
		$TLogin=$PistrTAGSTR;

		#入会日付
		$PistrTAGSTR = $VNkyymd;
		COV_TAGSTR();
		$TNkyymd=$PistrTAGSTR;

		#入会時刻
		$PistrTAGSTR = $VNkytim;
		COV_TAGSTR();
		$TNkytim=$PistrTAGSTR;

		#最終更新日付
		$PistrTAGSTR = $VTrkymd;
		COV_TAGSTR();
		$TTrkymd=$PistrTAGSTR;

		#最終更新時刻
		$PistrTAGSTR = $VTrktim;
		COV_TAGSTR();
		$TTrktim=$PistrTAGSTR;

		if ($VMembsts eq $PCMEMBSTS_10){		
			print "<font size=5><b>正式に登録されております。</b></font><br>\n";
		}else{
			print "<font size=5 color=#FF0000><b>脱会されております。</b></font><br>\n";
		}
		print "■ハンドル名 ：$TVHname \n";
		print "<br>\n";

		print "■メールアドレス：$TVEmail\n";
		print "<br>\n";

		print "■パスワード：$TVPass\n";
		print "<br>\n";

		print "■ＧＰ：$TGp\n";
		print "<br>\n";

		print "■ログイン：$TLogin\n";
		print "<br>\n";

		print "■入会：$TNkyymd $TNkytim\n";
		print "<br>\n";

		print "■最終更新履歴：$TTrkymd $TTrktim\n";
		print "<br>\n";

		print "■■■オプション項目の設定状況■■■\n";
		print "<br>\n";
		print "■職業：$VSyokunam\n";
		print "<br>\n";
		print "■都道府県：$VAdrkennam\n";
		print "<br>\n";
		if ($VMembsts eq $PCMEMBSTS_10){		
			print "<font size=5><b>ログインする</b></font>\n";
		}

		print "<br>\n";
		print " \n";



		if ($VMembsts eq $PCMEMBSTS_10){		
			print "            </a>\n";
		}


		#ポイント付与リンク
		#ログインできるのは、MEMBSTS=10 のときだけ
		#if ($VMembsts eq $PCMEMBSTS_10){		
		#	print "<a href=\"$PCCGINAME_00?SC=DSP_MEMBVPUPD&MEMBID=$VMembID&NYMD=$VNkyymd&NTIM=$VNkytim\"  target=\"_blank\">\n";
		#	print "<font size=5 color=#FF0000><b>Ｒｅｑを付与、または減算するには、ここをクリック！！</b></font>\n";
		#	print "            </a>\n";
		#}
		print "<br>\n";
		print " \n";



		#if ($VMembsts eq $PCMEMBSTS_10){		
			print "<a href=\"$PCCGINAME_00?SC=DSP_MEMBINFO&MEMBID=$VMembID&NYMD=$VNkyymd&NTIM=$VNkytim&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">\n";
			print "<font size=5 color=#FF0000><b>問い合わせツールを使用するには、ここをクリック！！</b></font>\n";
			print "            </a>\n";
		#}

		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td >\n";
		print "        <hr color=#00FF00 size=15>\n";
		print "            </td>\n";
		print "          </tr>\n";

	}





#####仮登録ＤＢ

	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	if (length($Email) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_6000.".EMAIL Like '".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '%".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '%".$Email."'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '".$Email."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6000.".EMAIL Like '".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '%".$Email."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '%".$Email."'";
			$Kensak .= " OR ".$PCTABLE_6000.".EMAIL Like '".$Email."'";
			$Kensak .= ")";
		}
	}

	if (length($Hname) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_6000.".HNAME Like '".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '%".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '%".$Hname."'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '".$Hname."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6000.".HNAME Like '".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '%".$Hname."%'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '%".$Hname."'";
			$Kensak .= " OR ".$PCTABLE_6000.".HNAME Like '".$Hname."'";
			$Kensak .= ")";
		}
	}



	#最後の入会日付時刻以上をみます。
	if (length($Sjyoken1) eq 0 or length($Sjyoken2) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak = "  (CONCAT(".$PCTABLE_6000.".NKYYMD ";
			$Kensak .= " , ".$PCTABLE_6000.".NKYTIM )";
			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";

		}else{
			$Kensak .= " AND (CONCAT(".$PCTABLE_6000.".NKYYMD ";
			$Kensak .= " , ".$PCTABLE_6000.".NKYTIM )";
			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";
		}
	}





	$r=0;
	$rflg=0;
	if ($Maxseq eq 0 or length($Maxseq) eq 0){
		#無制限
		$rflg=1;


	}else{

	}


	$PistrKENSAK = $Kensak;
	SQL_CHK_6000_ALLKENSAK2();
	$sthm = $sth;

	#最初の検索か？
	if ($Maxseq4 eq 1){

		$Maxseq2=$Maxseq2+$intRet;
	}


	if ($intRet eq 0){

		print "☆仮会員マスタに該当しませんでした。<br>\n";
	}

	while($ref = $sthm->fetchrow_hashref()) {

		$r++;

		if ($rflg eq 0){
			if ($r >$Maxseq){
				last;
			}
		}

		print "          <tr> \n";
		print "            <td >\n";

		$VPzpoint=0;

        	$VMembID = $ref->{'MEMBID'};
        	$VEmail = $ref->{'EMAIL'};
        	$VHname = $ref->{'HNAME'};
        	$VPass = $ref->{'PASS'};
        	$VYbnno = $ref->{'YBNNO'};
        	$VGp = $ref->{'GP'};
        	$VVp = $ref->{'VP'};
        	$VSexID = $ref->{'SEXID'};
        	$VHemail = $ref->{'HEMAIL'};
        	$VBirthdaynen = $ref->{'BIRTHDAYNEN'};
        	$VMonthID = $ref->{'MONTHID'};
        	$VDayID = $ref->{'DAYID'};
        	$VSyokuID = $ref->{'SYOKUID'};
        	$VAdrkenID = $ref->{'ADRKENID'};
        	$VOyamembID = $ref->{'OYAMEMBID'};


	       	$VLogin = $ref->{'LOGIN'};
	       	$VNkyymd = $ref->{'NKYYMD'};
	       	$VNkytim = $ref->{'NKYTIM'};

	       	$VMembsts = $ref->{'MEMBSTS'};

	       	$VTrkymd = $ref->{'TRKYMD'};
	       	$VTrktim = $ref->{'TRKTIM'};


		##各条件ここから############################

		$PistrMONTHID=$VMonthID;
		SQL_CHK_6380_MONTHID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VMonthID = $ref->{'MONTHID'};
	        	$VMonthnam = $ref->{'MONTHNAM'};
		}

		$PistrDAYID=$VDayID;
		SQL_CHK_6390_DAYID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VDayID = $ref->{'DAYID'};
	        	$VDaynam = $ref->{'DAYNAM'};
		}

		$PistrSEXID=$VSexID;
		SQL_CHK_6310_SEXID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VSexID = $ref->{'SEXID'};
	        	$VSexnam = $ref->{'SEXNAM'};
		}

		$PistrSYOKUID=$VSyokuID;
		SQL_CHK_6400_SYOKUID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VSyokuID = $ref->{'SYOKUID'};
	        	$VSyokunam = $ref->{'SYOKUNAM'};
		}


		$PistrADRKENID=$VAdrkenID;
		SQL_CHK_6330_ADRKENID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$VAdrkenID = $ref->{'ADRKENID'};
	        	$VAdrkennam = $ref->{'ADRKENNAM'};
		}



		##各条件ここまで############################




		#リンク
		#ログインできるのは、NKYYMD=TRKYMD NKYTIM=TRKTIM のときだけ
		#print "<a href=\"$PCCGINAME_00?SC=DSP_MEMBLOGINCHK&EMAIL=$VEmail&PASS=$VPass\"  target=\"_blank\">\n";

		print "<br>\n";
		
		#ここで、概略を表示します
		#メールアドレス
		$PistrTAGSTR = $VEmail;
		COV_TAGSTR();
		$TVEmail=$PistrTAGSTR;

		#ハンドル名
		$PistrTAGSTR = $VHname;
		COV_TAGSTR();
		$TVHname=$PistrTAGSTR;

		#パスワード
		$PistrTAGSTR = $VPass;
		COV_TAGSTR();
		$TVPass=$PistrTAGSTR;


		#ＧＰ
		$PistrTAGSTR = $VGp;
		COV_TAGSTR();
		$TGp=$PistrTAGSTR;

		#ログイン回数
		$PistrTAGSTR = $VLogin;
		COV_TAGSTR();
		$TLogin=$PistrTAGSTR;

		#入会日付
		$PistrTAGSTR = $VNkyymd;
		COV_TAGSTR();
		$TNkyymd=$PistrTAGSTR;

		#入会時刻
		$PistrTAGSTR = $VNkytim;
		COV_TAGSTR();
		$TNkytim=$PistrTAGSTR;

		#最終更新日付
		$PistrTAGSTR = $VTrkymd;
		COV_TAGSTR();
		$TTrkymd=$PistrTAGSTR;

		#最終更新時刻
		$PistrTAGSTR = $VTrktim;
		COV_TAGSTR();
		$TTrktim=$PistrTAGSTR;

		print "<font size=5 color=#FF0000><b>仮登録状態です。</b></font><br>\n";
		print "■ハンドル名 ：$TVHname \n";
		print "<br>\n";

		print "■メールアドレス：$TVEmail\n";
		print "<br>\n";

		print "■パスワード：$TVPass\n";
		print "<br>\n";

		print "■ＧＰ：$TGp\n";
		print "<br>\n";

		print "■ログイン：$TLogin\n";
		print "<br>\n";

		print "■入会：$TNkyymd $TNkytim\n";
		print "<br>\n";

		print "■最終更新履歴：$TTrkymd $TTrktim\n";
		print "<br>\n";

		print "■■■オプション項目の設定状況■■■\n";
		print "<br>\n";
		print "■職業：$VSyokunam\n";
		print "<br>\n";
		print "■都道府県：$VAdrkennam\n";
		print "<br>\n";
		print "<font size=2 color=#FF0000>\n";
		print "<br>\n";
		print "１．正式登録のお願いのメールは届きましたか？\n";
		print "<br>\n";
		print "２．正式登録のお願いメールが、$TVEmail　宛てに\n";
		print "<br>\n";
		print "　　届いていれば、そのメール中に記述されている\n";
		print "<br>\n";
		print "　　ＵＲＬをクリックして下さい。\n";
		print "<br>\n";
		print "３．お客様がクリックされたＵＲＬは、途中で切れていませんか？\n";
		print "<br>\n";
		print "\n";
		print "<br>\n";
		print "\n";
		print "<br>\n";
		print "※以下のＵＲＬで、正式登録が完了します。\n";
		print "<br>\n";
		print "ただし\n";
		print "<br>\n";
		print "これをやると、メールアドレスのコミュニケーションが\n";
		print "<br>\n";
		print "正しいかどうかわかりませんので、必ず上記の確認を行って\n";
		print "<br>\n";
		print "くださいますようお願いいたします。\n";
		print "<br>\n";
		print "<a href=\"$PCCGINAME_00?SC=MB&MEMBID=$VMembID\"  target=\"_blank\"> $PCCGINAME_00?SC=MB&MEMBID=$VMembID </a>\n";
		print "<br>\n";
		print "<br>\n";
		print "<font color=#0000FF>また、仮、正式双方に存在する場合は、以下のＵＲＬをクリックして下さい。<br></font>\n";
		print "<br>\n";
		print "<a href=\"$PCCGINAME_00?SC=MR&MEMBID=$VMembID\"  target=\"_blank\"> $PCCGINAME_00?SC=MR&MEMBID=$VMembID  </a>\n";
		print "<br>\n";
		print "</font>\n";



		print "<br>\n";
		print " \n";



		#print "            </a>\n";

		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td >\n";
		print "        <hr color=#00FF00 size=15>\n";
		print "            </td>\n";
		print "          </tr>\n";

	}



	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_MEMBKENSAKOK\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
##検索条件を保持します。
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$Email\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$Hname\" >\n";

	#何件ごとに出すのか？
	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$Maxseq >";




	#最初の検索で、最大で何件あるかを保持します。
	print "<INPUT TYPE=hidden NAME=MAXSEQ2 value=$Maxseq2 >";


	#入会日付順の場合。
	$Sjyoken1=$VNkyymd;
	$Sjyoken2=$VNkytim;


	#最後の条件を抜き出す
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";




	#print "          </tr>\n";
	print "        </table>\n";

	#１ページあたりの表示件数で、現在のレコード番号を取得します。
	#最大件数より小さい場合は、次の表示を実行します。
	if ($Maxseq2 > $Maxseq*$Maxseq4  and $rflg eq 0){

		print "                  <input type=\"submit\" name=\"Submit3\" value=\"次の $Maxseq件を表\示\">\n";

	}

	#ページをインクリメント
	$Maxseq4++;

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ4 value=$Maxseq4 >";


	print "</FORM>\n";

	print "        <p>　</p>\n";
	print "      </blockquote>\n";
	print "      <p>　 </p>\n";
	print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	print "        <tr> \n";
	#print "          <td colspan=\"2\" height=\"13\"><font size=\"2\">｜<a href=\"$PCCGINAME_00?SC=DSP_MEMBKENSAK\"> \n";
	#print "            検索ページへ</a>｜</font></td>\n";
	print "<td><INPUT TYPE=button NAME=AEnd VALUE=ユーザールームに戻る onClick=doIt('DSP_ANMMAINMENU','')></td>\n";
	print "<td><INPUT TYPE=button NAME=AEnd VALUE=検索に戻る onClick=doIt('DSP_MEMBKENSAK','')></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <p>　</p>\n";
	print "<hr>\n";
	print "Copyright(c)2001 Ai Net Makoto. All rights reserved.\n";
	print "      <blockquote> \n";
	print "        <blockquote> \n";
	print "          <blockquote> \n";
	print "            <p>　</p>\n";
	print "          </blockquote>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

