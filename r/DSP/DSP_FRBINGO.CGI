#!/usr/local/bin/perl
##########################################
#  ギャンブル大帝ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_FRBINGO {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
$GpMax=100000;
	if ($Fidkitaigp > 1){
		##1000 GP固定
		$Fidkitaigp=$GpMax;
	}

##ただし、帰属会員でREGKBN=0ならば、100000BPとします

$GpMax=1000000;
       	if ($Regkbn eq 0){
		##100000 GP固定
		$Fidkitaigp=$GpMax;
	}


	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC2();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		DSP_INPUTERRMSG();

	}else{
	#ビンゴが行われていた。

#今回のビンゴカード
		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$BingoID = $ref->{'BINGOID'};
	       	$Hcnt = $ref->{'HCNT'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$Fidn = $ref->{'FIDN'};
	       	$Lcline1 = $ref->{'LCLINE1'};
	       	$Lcline2 = $ref->{'LCLINE2'};


	}

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();
#	if ($Trktim < '22:00:00' and $Trktim > '12:59:59' ){
#	#if ($Trktim < '20:00:00' and $Trktim > '18:59:59' ){
#		$InputErrMsg1 = "すでに、ビンゴ抽選が開始されています。<br>現在は、ビンゴカードを購入することができません。<br>ビンゴカードを購入できる時間帯 22:00～13:00 で購入、または取り消ししてください。";
#		DSP_INPUTERRMSG();
#		exit;
#	}


#	if ($Trktim >= '19:00:00' and $Trktim <= '19:59:59' ){
#		$InputErrMsg1 = "昼の部は締め切られました。現在は、夜の部のビンゴの準備をしています。<br>現在は、ビンゴカードを購入、または取り消しすることができません。<br>ビンゴカードを購入できる時間帯 08:00～18:59 で購入、または取り消ししてください。20:00～（翌日）06:59 で新規参加が可能\です。";
#		DSP_INPUTERRMSG();
#		exit;
#
#	}
#	if ($Trktim >= '07:00:00' and $Trktim <= '07:59:59' ){
#		$InputErrMsg1 = "夜の部は締め切られました。現在は、昼の部のビンゴの準備をしています。<br>現在は、ビンゴカードを購入、または取り消しすることができません。<br>ビンゴカードを購入できる時間帯 20:00～（翌日）06:59 で購入、または取り消ししてください。08:00～18:59 で新規参加が可能\です。";
#		DSP_INPUTERRMSG();
#		exit;
#	}


	if ($Trktim >= '21:08:00' and $Trktim <= '21:59:59' ){
		$InputErrMsg1 = "今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを購入、または取り消しすることができません。<br>ビンゴカードを購入できる時間帯 22:00～（翌日）20:59 で購入、または取り消ししてください。";
		DSP_INPUTERRMSG();
		exit;
	}

#	#かけたＧＰの合計を計算する
#	if ( $Fidkitaigp =~ /[^0-9]/ ) {
#	#}else{
#		$InputErrMsg1 = "あなたのかけるＧＰを半角数字で入力してください。";
#		DSP_INPUTERRMSG();
#		exit;
#	}

	#if ( $Fidkitaigp < 0 ) {
	if ( $Fidkitaigp < 1 ) {
	#取り消します。
		#現在行われているビンゴのＩＤを取得します。
		SQL_CHK_3410_BINGOIDDESC1();
		if ($intRet eq 0){
		#ビンゴは、行われていない

			$InputErrMsg1 = "ビンゴは、行われていません。<br>";
			DSP_INPUTERRMSG();

		}else{
		#ビンゴが行われていた。

			#レース結果の作成を行います。
			$ref = $sth->fetchrow_hashref();
			#最大シーケンス番号を取得します。
		       	$BingoID = $ref->{'BINGOID'};
		       	$Hcnt = $ref->{'HCNT'};
		       	$Maxhcnt = $ref->{'MAXHCNT'};
		       	$Fidn = $ref->{'FIDN'};

		}

		#一旦自分がかけたＧＰを初期化します。
		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_DEL_3440_BINGOID();
		SQL_DEL_3430_BINGOIDMEMBID();



		print "Content-type: text/html\n\n";

		#ヘッダ表示
		DSP_HEAD();

		print "\n";
		print "\n";

		$PistrTRIMSTR = $Hname;
		COV_TRIMSTR();
		$Hname=$PistrTRIMSTR;


		$PistrTAGSTR = $Hname;
		COV_TAGSTR();
		$THname=$PistrTAGSTR;


		print "<center><img border=0 src=$PCIMAGFILE/bingo.gif><br></center> \n";
	        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
		print "</center> \n";

		print "<br>\n";
		print "\n";


		print "<center>\n";


		print "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";

		print "        <tr> \n";
		print "          <td width=\"50%\" bgcolor=#00CC00>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●メールでビンゴ</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";
		print "        <tr> \n";
		print "          <td width=\"50%\">\n";

	##今回分のレースを表示します。
		print "<br>\n";
		print "<br>\n";
		print "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";

		print "        <tr> \n";
		print "          <td width=\"50%\" bgcolor=#00CC00>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●今回のメールでビンゴを取り消しました。</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";
		print "        <tr> \n";
		print "          <td width=\"50%\">\n";


		#現在行われているレースのＩＤを取得します。
		SQL_CHK_3410_BINGOIDDESC1();
		if ($intRet eq 0){
		#レースは、行われていない
			print "<font size=\"3\"><b>メールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		}else{
		#レースが行われていた。


			$Keibanam = "第 $BingoID 回メールでビンゴ。 $now";

			print "      <center>\n";

			print "<table width=330 border=1  bgcolor=#FFFFFF bordercolor=#00CC00>\n";
			print "<tr>\n";
			print " <td bgcolor=#00CC00 width=300 >\n";
			print "  <font size=\"3\" color=#FFFFFF><b> $Keibanam </b></font>\n";
			print " </td>\n";
			print "</tr>\n";
			print "</table>\n";

			print "<table >\n";
			print "<tr>\n";
			print " <td >\n";


			print " </td>\n";
			print " <td >\n";

			print "       <table border=1  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";
			print "        <tr> \n";
			print "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
			print "          <td width=\"50%\" height=\"5\" > <font size=\"2\">$THname </font></td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
			print "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Email </font></td>\n";
			print "        </tr>\n";
			#print "        <tr> \n";
			#print "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>Ｒｅｑ</font> </td>\n";
			#print "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Vp Req </font></td>\n";
			#print "        </tr>\n";
			print "        <tr> \n";
			print "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>ＢＰ</font> </td>\n";
			print "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Gp BP </font></td>\n";
			print "        </tr>\n";
			print "      </table>\n";

			print " </td>\n";
			print "</tr>\n";
			print "</table>\n";

			print "<center>\n";

			#print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
			##print "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
			#print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
			###print "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
			#print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
			print "<font size=\"2\"  color=#0000FF ><b>取り消しました。あなたは、今回のビンゴに参加していません。</b></font><br>\n";

			print "      </center>\n";

			print "      <br>\n";



		}

		print "          </td>\n";
		print "        </tr>\n";
		print "       </table>\n";


		print "          </td>\n";
		print "        </tr>\n";


		print "       </table>\n";


		print "</center>\n";

		print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
		print "	<INPUT TYPE=hidden NAME=AC >\n";
		print "	<INPUT TYPE=hidden NAME=SC >\n";
		print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

		print "<center>\n";
		print "<br>\n";
		print "                        このページは、このまま閉じてください。\n";
		#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
		print "</center>\n";
		print "	</FORM>\n";
		print "<br>\n";
		print "<br>\n";

		#フッタ表示
		DSP_FUTTA();

		exit;

		#$InputErrMsg1 = "あなたのかけるＧＰを 0 以上で入力してください。";
		#DSP_INPUTERRMSG();
		#exit;
	}


#	if ( $Fidkitaigp > 100000 ) {
#		$InputErrMsg1 = "あなたのかけるＧＰを 100000 以下で入力してください。";
#		DSP_INPUTERRMSG();
#		exit;
#	}
#
#
#	if ( $Fidkitaigp > $Gp ) {
#		$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $Gp を超えています。<br>";
#		$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
#		DSP_INPUTERRMSG();
#	}

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		DSP_INPUTERRMSG();

	}else{
	#ビンゴが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$BingoID = $ref->{'BINGOID'};
	       	$Hcnt = $ref->{'HCNT'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$Fidn = $ref->{'FIDN'};

	}

	#一旦自分がかけたＧＰを初期化します。
	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_DEL_3440_BINGOID();
	SQL_DEL_3430_BINGOIDMEMBID();

	$Bingosu=0;
	$Lcline1=0;
	$Lcline2=0;
	$Bingo1=0;
	$Bingo2=0;
	$Bingo3=0;


##ラッキーライン増設ここから
				$Lcline3=0;
				$Lcline4=0;
##ラッキーライン増設ここまで

				$Lcline1get=0;
				$Lcline2get=0;
				$Lcline3get=0;
				$Lcline4get=0;

	SQL_INS_3430_BINGOIDMEMBID();

	$r=100;
	while(1){
		$r++;

		if ($r > 125  ){
			last;
		}
		$no=substr($r,1,2);
		$Fidn=0;
		@Fields = ('b'.$no);
		foreach (@Fields) {
		$Fidn = $in{$_};
		}

		$FID=$r-100;
		$Fidh=0;

		#かけたＧＰが、1以上の場合のみ追加します。
		if ( $FID > 0 ) {


			#追加します。
			SQL_INS_3440_BINGOIDFID();

		}else{

			#一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_3440_BINGOID();
			SQL_DEL_3430_BINGOIDMEMBID();

			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
			#$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。$FID ,$no,$r ";
			#$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
			DSP_INPUTERRMSG();

		}

		if ( $Fidn < 1 or $Fidn > 25 ) {

			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（01～25の範囲の必要があります。） ";
			DSP_INPUTERRMSG();
		}

	}


	#ためしにオープンしてみて、番号が重複していないかを確認する
	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3440_BINGOIDMEMBIDFIDNCOUNT();
	while($ref = $sth->fetchrow_hashref()) {

	       	$FID = $ref->{'FID'};
	       	$Fidn = $ref->{'FIDN'};
	       	$FidCount = $ref->{'C1'};

		#２桁に調整する
		$Fidn = substr($Fidn+100,1,2);


		if ( $FidCount < 1 ) {

			#一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_3440_BINGOID();
			SQL_DEL_3430_BINGOIDMEMBID();

			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
			DSP_INPUTERRMSG();
		}

		if ( $FidCount > 1  ) {

			#一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_3440_BINGOID();
			SQL_DEL_3430_BINGOIDMEMBID();

			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
			DSP_INPUTERRMSG();
		}
	}

	#実際に、ＧＰの増減を行うのは、レース結果の作成時のみ
	#ここでは、まだＧＰの増減をしてはならない。
	#ＧＰをプールするという概念。



	#print "Content-type: text/html\n\n";

	#ヘッダ表示
	#DSP_HEAD();

	$printdsp .= "\n";
	$printdsp .= "\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	#$printdsp .= "<center><img border=0 src=$PCIMAGFILE/bingo.gif><br></center> \n";
        #$printdsp .= "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	#$printdsp .= "</center> \n";

	$printdsp .= "<br>\n";
	$printdsp .= "\n";


#	$printdsp .= "<center>\n";
#
#
#	$printdsp .= "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";
#
#	$printdsp .= "        <tr> \n";
#	$printdsp .= "          <td width=\"50%\" bgcolor=#00CC00>\n";
#	$printdsp .= "<font size=\"3\" color=#FFFFFF><b>●メールでビンゴ</b></font><br>\n";
#	$printdsp .= "          </td>\n";
#	$printdsp .= "        </tr> \n";
#	$printdsp .= "        <tr> \n";
#	$printdsp .= "          <td width=\"50%\">\n";

##今回分のレースを表示します。
#	$printdsp .= "<br>\n";
#	$printdsp .= "<br>\n";
	$printdsp .= "       <table border=0 width=600 bgcolor=#FFFFFF bordercolor=#00CC00  height=\"10\" >\n";

	$printdsp .= "        <tr> \n";
	$printdsp .= "          <td  bgcolor=#00CC00>\n";
	$printdsp .= "<font size=\"3\" color=#FFFFFF><b>●今回のメールでビンゴで、あなたの設定は、次のとおりです。</b></font><br>\n";
	$printdsp .= "          </td>\n";
	$printdsp .= "        </tr> \n";
	$printdsp .= "        <tr> \n";
	$printdsp .= "          <td >\n";


	#現在行われているレースのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC1();
	if ($intRet eq 0){
	#レースは、行われていない
		$printdsp .= "<font size=\"3\"><b>メールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

	}else{
	#レースが行われていた。


		$Keibanam = "第 $BingoID 回メールでビンゴ。 $now";

		$printdsp .= "      <center>\n";

		$printdsp .= "<table width=330 border=1  bgcolor=#FFFFFF bordercolor=#00CC00>\n";
		$printdsp .= "<tr>\n";
		$printdsp .= " <td bgcolor=#00CC00 width=300 >\n";
		$printdsp .= "  <font size=\"3\" color=#FFFFFF><b> $Keibanam </b></font>\n";
		$printdsp .= " </td>\n";
		$printdsp .= "</tr>\n";
		$printdsp .= "</table>\n";

		#$printdsp .= "<table >\n";
		#$printdsp .= "<tr>\n";
		#$printdsp .= " <td >\n";


		#$printdsp .= " </td>\n";
		#$printdsp .= " <td >\n";

		$printdsp .= "       <table border=1  bgcolor=#FFFFFF bordercolor=#00CC00  height=\"10\" >\n";
		$printdsp .= "        <tr> \n";
		$printdsp .= "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
		$printdsp .= "          <td width=\"50%\" height=\"5\" > <font size=\"2\">$THname </font></td>\n";
		$printdsp .= "        </tr>\n";
		$printdsp .= "        <tr> \n";
		$printdsp .= "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
		$printdsp .= "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Email </font></td>\n";
		$printdsp .= "        </tr>\n";
		#$printdsp .= "        <tr> \n";
		#$printdsp .= "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>Ｒｅｑ</font> </td>\n";
		#$printdsp .= "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Vp Req </font></td>\n";
		#$printdsp .= "        </tr>\n";
		$printdsp .= "        <tr> \n";
		$printdsp .= "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>ＢＰ</font> </td>\n";
		$printdsp .= "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Gp BP </font></td>\n";
		$printdsp .= "        </tr>\n";
		#$printdsp .= "        <tr> \n";
		#$printdsp .= "          <td width=\"50%\" height=\"5\" bgcolor=#00CC00> <font size=\"2\"color=#FFFFFF>かけたＢＰ</font> </td>\n";
		#$printdsp .= "          <td width=\"50%\" height=\"5\"> <font size=\"2\">$Fidkitaigp BP かけます</font></td>\n";
		#$printdsp .= "        </tr>\n";
		$printdsp .= "      </table>\n";

		#$printdsp .= " </td>\n";
		#$printdsp .= "</tr>\n";
		#$printdsp .= "</table>\n";

#		$printdsp .= "<center>\n";
#
#		$printdsp .= "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
#		#$printdsp .= "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
#		$printdsp .= "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
#		##$printdsp .= "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
#		$printdsp .= "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
#		$printdsp .= "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、0 ＧＰで再度登録してください。</b></font><br>\n";
#		$printdsp .= "<font size=\"2\"  color=#0000FF ><b>１ビンゴカード あたり、 $GpMax ＧＰまでが上限です。</b></font><br>\n";
#
#
#		if ( $Gp >  $GpMax * 1){
#			$Gp = $GpMax * 1;
#		}
#
#		$printdsp .= "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $Gp ＧＰまで </font> かけることが出来ます。</b></font><br>\n";

		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_3440_BINGOIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
			$printdsp .= "<font size=\"3\"><b>メールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		}else{
		#レースが行われていた。

			$Fidhx01='  ';
			$Fidhx02='  ';
			$Fidhx03='  ';
			$Fidhx04='  ';
			$Fidhx05='  ';
			$Fidhx06='  ';
			$Fidhx07='  ';
			$Fidhx08='  ';
			$Fidhx09='  ';
			$Fidhx10='  ';
			$Fidhx11='  ';
			$Fidhx12='  ';
			$Fidhx13='  ';
			$Fidhx14='  ';
			$Fidhx15='  ';
			$Fidhx16='  ';
			$Fidhx17='  ';
			$Fidhx18='  ';
			$Fidhx19='  ';
			$Fidhx20='  ';
			$Fidhx21='  ';
			$Fidhx22='  ';
			$Fidhx23='  ';
			$Fidhx24='  ';
			$Fidhx25='  ';

			while($ref = $sth->fetchrow_hashref()) {

			       	$FID = $ref->{'FID'};
			       	$Fidn = $ref->{'FIDN'};
			       	$Fidh = $ref->{'FIDH'};
			       	$Fidkitaigp = $ref->{'FIDKITAIGP'};

				#２桁に調整する
				$Fidn = substr($Fidn+100,1,2);


				if ($Fidh eq 0){
				#クローズ
					$Fidnx='  '; 
				}else{
				#オープン
					$Fidnx=$Fidn; 
				}

				#ビンゴカードのオープン状況を作成します。
				if ($FID eq 1){
					$Fidn01=$Fidn;
					$Fidh01=$Fidh;
					$Fidnx01=$Fidnx;
				}elsif ($FID eq 2){
					$Fidn02=$Fidn;
					$Fidh02=$Fidh;
					$Fidnx02=$Fidnx;
				}elsif ($FID eq 3){
					$Fidn03=$Fidn;
					$Fidh03=$Fidh;
					$Fidnx03=$Fidnx;
				}elsif ($FID eq 4){
					$Fidn04=$Fidn;
					$Fidh04=$Fidh;
					$Fidnx04=$Fidnx;
				}elsif ($FID eq 5){
					$Fidn05=$Fidn;
					$Fidh05=$Fidh;
					$Fidnx05=$Fidnx;
				}elsif ($FID eq 6){
					$Fidn06=$Fidn;
					$Fidh06=$Fidh;
					$Fidnx06=$Fidnx;
				}elsif ($FID eq 7){
					$Fidn07=$Fidn;
					$Fidh07=$Fidh;
					$Fidnx07=$Fidnx;
				}elsif ($FID eq 8){
					$Fidn08=$Fidn;
					$Fidh08=$Fidh;
					$Fidnx08=$Fidnx;
				}elsif ($FID eq 9){
					$Fidn09=$Fidn;
					$Fidh09=$Fidh;
					$Fidnx09=$Fidnx;
				}elsif ($FID eq 10){
					$Fidn10=$Fidn;
					$Fidh10=$Fidh;
					$Fidnx10=$Fidnx;
				}elsif ($FID eq 11){
					$Fidn11=$Fidn;
					$Fidh11=$Fidh;
					$Fidnx11=$Fidnx;
				}elsif ($FID eq 12){
					$Fidn12=$Fidn;
					$Fidh12=$Fidh;
					$Fidnx12=$Fidnx;
				}elsif ($FID eq 13){
					$Fidn13=$Fidn;
					$Fidh13=$Fidh;
					$Fidnx13=$Fidnx;
				}elsif ($FID eq 14){
					$Fidn14=$Fidn;
					$Fidh14=$Fidh;
					$Fidnx14=$Fidnx;
				}elsif ($FID eq 15){
					$Fidn15=$Fidn;
					$Fidh15=$Fidh;
					$Fidnx15=$Fidnx;
				}elsif ($FID eq 16){
					$Fidn16=$Fidn;
					$Fidh16=$Fidh;
					$Fidnx16=$Fidnx;
				}elsif ($FID eq 17){
					$Fidn17=$Fidn;
					$Fidh17=$Fidh;
					$Fidnx17=$Fidnx;
				}elsif ($FID eq 18){
					$Fidn18=$Fidn;
					$Fidh18=$Fidh;
					$Fidnx18=$Fidnx;
				}elsif ($FID eq 19){
					$Fidn19=$Fidn;
					$Fidh19=$Fidh;
					$Fidnx19=$Fidnx;
				}elsif ($FID eq 20){
					$Fidn20=$Fidn;
					$Fidh20=$Fidh;
					$Fidnx20=$Fidnx;
				}elsif ($FID eq 21){
					$Fidn21=$Fidn;
					$Fidh21=$Fidh;
					$Fidnx21=$Fidnx;
				}elsif ($FID eq 22){
					$Fidn22=$Fidn;
					$Fidh22=$Fidh;
					$Fidnx22=$Fidnx;
				}elsif ($FID eq 23){
					$Fidn23=$Fidn;
					$Fidh23=$Fidh;
					$Fidnx23=$Fidnx;
				}elsif ($FID eq 24){
					$Fidn24=$Fidn;
					$Fidh24=$Fidh;
					$Fidnx24=$Fidnx;
				}elsif ($FID eq 25){
					$Fidn25=$Fidn;
					$Fidh25=$Fidh;
					$Fidnx25=$Fidnx;
				}
			}


			$printdsp .= "★あなたのビンゴカード設定状況<br>\n";
			$printdsp .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
			$printdsp .= "    ┃$Fidn01┃┃$Fidn02┃┃$Fidn03┃┃$Fidn04┃┃$Fidn05┃<br>\n";
			$printdsp .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
			$printdsp .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
			$printdsp .= "    ┃$Fidn06┃┃$Fidn07┃┃$Fidn08┃┃$Fidn09┃┃$Fidn10┃<br>\n";
			$printdsp .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
			$printdsp .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
			$printdsp .= "    ┃$Fidn11┃┃$Fidn12┃┃$Fidn13┃┃$Fidn14┃┃$Fidn15┃<br>\n";
			$printdsp .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
			$printdsp .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
			$printdsp .= "    ┃$Fidn16┃┃$Fidn17┃┃$Fidn18┃┃$Fidn19┃┃$Fidn20┃<br>\n";
			$printdsp .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
			$printdsp .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
			$printdsp .= "    ┃$Fidn21┃┃$Fidn22┃┃$Fidn23┃┃$Fidn24┃┃$Fidn25┃<br>\n";
			$printdsp .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";

		}

		$printdsp .= "      </center>\n";

		$printdsp .= "      <br>\n";



	}

	$printdsp .= "          </td>\n";
	$printdsp .= "        </tr>\n";
	$printdsp .= "       </table>\n";

	$printdsp .= "<font size=\"3\"><b>それでは、抽選結果までお楽しみに・・・しばらくお待ちください。</b></font><br><br>\n";
	$printdsp .= "<font size=\"3\"><b>ビンゴ結果は、$THname 様の <br> $Email のアドレスへ通知されます。</b></font><br>\n";
	#$printdsp .= "<font size=\"3\"><b>また、ユーザールームからも最大で過去５回までのレース結果を確認できます。</b></font><br>\n";
	$printdsp .= "<font size=\"3\"><b>抽選メールは、８回目、１２回目、１５回目の合計３回配信されます。</b></font><br>\n";
	#$printdsp .= "<font size=\"3\"><b>22:00～13:00 までがビンゴカードを購入、または取り消しできる時間帯です。</b></font><br>\n";
	$printdsp .= "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br>\n";
#	$printdsp .= "<font size=\"3\">昼の部、夜の部の双方とも参加することも可能\です。<br>\n";
	$printdsp .= "<br>\n";
#	$printdsp .= "スケジュールは、<br>\n";
#	$printdsp .= "昼の部<br>\n";
#	$printdsp .= "参加できる時間帯 08:00～18:59<br>抽選 21:00 →（翌日）00:00 → 07:00<br>\n";
#	$printdsp .= "<br>\n";
#	$printdsp .= "夜の部<br>\n";
#	$printdsp .= "参加できる時間帯 20:00～（翌日）06:59<br>抽選 09:00 → 13:00 → 19:00</font><br>\n";
#	$printdsp .= "<br>\n";
	$printdsp .= "スケジュールは、<br>\n";
	$printdsp .= "参加できる時間帯 22:00～（翌日）20:59<br>抽選 11:00 → 14:00 → 21:00<br>\n";
	$printdsp .= "<br>\n";


#	$printdsp .= "          </td>\n";
#	$printdsp .= "        </tr>\n";
#
#
#	$printdsp .= "       </table>\n";
#	if ($Trktim >= '08:00:00' and $Trktim <= '19:59:59' ){
#		$printdsp .= "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回ツクル君のメールでビンゴは、昼の部のスケジュールで行われます。</b></font><br><br>\n";
#	}
#	if (($Trktim >= '20:00:00' and $Trktim <= '23:59:59') or ($Trktim >= '00:00:00' and $Trktim <= '07:59:59') ){
#		$printdsp .= "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回ツクル君のメールでビンゴは、夜の部のスケジュールで行われます。</b></font><br><br>\n";
#	}


#	$printdsp .= "</center>\n";

	$printdsp .= "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	$printdsp .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$printdsp .= "	<INPUT TYPE=hidden NAME=SC >\n";
	$printdsp .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$printdsp .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$printdsp .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

#	$printdsp .= "<center>\n";
	$printdsp .= "<br>\n";
	$printdsp .= "                        このページは、このまま閉じてください。\n";
	#$printdsp .= " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
#	$printdsp .= "</center>\n";
	$printdsp .= "	</FORM>\n";
	$printdsp .= "<br>\n";
	$printdsp .= "<br>\n";



}
1;

