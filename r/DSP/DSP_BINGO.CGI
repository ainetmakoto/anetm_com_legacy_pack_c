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
sub DSP_BINGO {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	if($Regkbn eq $PCREGKBNID_01){

		if ($Fidkitaigp > 1){
			##1000 GP固定
			##$Fidkitaigp=1000;
			$Fidkitaigp=100000;
		}
	}else{
		if ($Fidkitaigp > 1){
			##$Fidkitaigp=100000;
			$Fidkitaigp=1000000;
		}
	}


#	if ($Trktim < '22:00:00' and $Trktim > '12:59:59' ){
#	#if ($Trktim < '20:00:00' and $Trktim > '18:59:59' ){
#		$InputErrMsg1 = "すでに、ビンゴ抽選が開始されています。<br>現在は、ビンゴカードを参加手続きすることができません。<br>ビンゴカードを参加手続きできる時間帯 22:00～13:00 で参加手続き、または取り消ししてください。";
#		DSP_INPUTERRMSG();
#		exit;
#	}


#	if ($Trktim >= '19:00:00' and $Trktim <= '19:59:59' ){
#		$InputErrMsg1 = "昼の部は締め切られました。現在は、夜の部のビンゴの準備をしています。<br>現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br>ビンゴカードを参加手続きできる時間帯 08:00～18:59 で参加手続き、または取り消ししてください。20:00～（翌日）06:59 で新規参加が可能\です。";
#		DSP_INPUTERRMSG();
#		exit;
#
#	}
#	if ($Trktim >= '07:00:00' and $Trktim <= '07:59:59' ){
#		$InputErrMsg1 = "夜の部は締め切られました。現在は、昼の部のビンゴの準備をしています。<br>現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br>ビンゴカードを参加手続きできる時間帯 20:00～（翌日）06:59 で参加手続き、または取り消ししてください。08:00～18:59 で新規参加が可能\です。";
#		DSP_INPUTERRMSG();
#		exit;
#	}


	if ($Trktim >= '21:08:00' and $Trktim <= '21:59:59' ){
		$InputErrMsg1 = "今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br>ビンゴカードを参加手続きできる時間帯 22:00～（翌日）20:59 で参加手続き、または取り消ししてください。";
		DSP_INPUTERRMSG();
		exit;
	}

	#かけたＧＰの合計を計算する
	if ( $Fidkitaigp =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "あなたのかけるＧＰを半角数字で入力してください。";
		DSP_INPUTERRMSG();
		exit;
	}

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

##ヘッダ２を表示
		require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
		DSP_HEADF();




		print "<font size=\"3\" color=#FF6600><b>●今回の七福神のメールでビンゴを取り消しました。</b></font><br>\n";


		#現在行われているレースのＩＤを取得します。
		SQL_CHK_3410_BINGOIDDESC1();
		if ($intRet eq 0){
		#レースは、行われていない
			print "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		}else{
		#レースが行われていた。


			$Keibanam = "第 $BingoID 回七福神のメールでビンゴ。 $now";

			print "  <font size=\"3\" color=#FF6600><b> $Keibanam </b></font><br>\n";

#			print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
#			#print "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
#			print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
#			##print "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
#			print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
			print "<font size=\"3\"  color=#0000FF ><b>取り消しました。あなたは、今回のビンゴに参加していません。</b></font><br>\n";

			print "      <br>\n";



		}



		print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
		print "	<INPUT TYPE=hidden NAME=AC >\n";
		print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
		print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

		print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

		print "<center>\n";
		print "                        このページは、このまま閉じてください。\n";
#		print "<br>\n";
#		#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
		print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
		print ">\n";
		print "</center>\n";
		print "	</FORM>\n";
		print "<br>\n";

##フッタ２を表示
		require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
		DSP_FUTTAF();

		exit;

		#$InputErrMsg1 = "あなたのかけるＢＰを 0 以上で入力してください。";
		#DSP_INPUTERRMSG();
		#exit;
	}


	if ( $Fidkitaigp > 1000000 ) {
		$InputErrMsg1 = "あなたのかけるＢＰを 1000000 以下で入力してください。";
		DSP_INPUTERRMSG();
		exit;
	}


#	if ( $Fidkitaigp > $Gp ) {
#		$InputErrMsg1 = "あなたのかけるＢＰの合計が、 $Gp を超えています。<br>";
#		$InputErrMsg2 = "あなたのかけるＢＰの確認をしてください。";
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

	$Lcline3=0;
	$Lcline4=0;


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



	print "Content-type: text/html\n\n";

##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();


	print "\n";
	print "\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	print "<font size=\"3\" color=#FF6600><b>●今回の七福神のメールでビンゴで、あなたの設定は、次のとおりです。</b></font><br>\n";



	#現在行われているレースのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC1();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

	}else{
	#レースが行われていた。


		$Keibanam = "第 $BingoID 回七福神のメールでビンゴ。 $now";

		print "  <font size=\"3\" color=#FF6600><b> $Keibanam </b></font><br>\n";

#		print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
#		#print "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
#		print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
#		##print "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
#		print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
#		print "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、0 ＧＰで再度登録してください。</b></font><br>\n";
#		print "<font size=\"2\"  color=#0000FF ><b>１ビンゴカード あたり、 $GpMax ＧＰまでが上限です。</b></font><br>\n";
#
#
#		if ( $Gp >  $GpMax * 1){
#			$Gp = $GpMax * 1;
#		}
#
#		print "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $Gp ＧＰまで </font> かけることが出来ます。</b></font><br>\n";

		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_3440_BINGOIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
			print "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		}else{
		#レースが行われていた。

	$Fidn01=0;
	$Fidn02=0;
	$Fidn03=0;
	$Fidn04=0;
	$Fidn05=0;
	$Fidn06=0;
	$Fidn07=0;
	$Fidn08=0;
	$Fidn09=0;
	$Fidn10=0;
	$Fidn11=0;
	$Fidn12=0;
	$Fidn13=0;
	$Fidn14=0;
	$Fidn15=0;
	$Fidn16=0;
	$Fidn17=0;
	$Fidn18=0;
	$Fidn19=0;
	$Fidn20=0;
	$Fidn21=0;
	$Fidn22=0;
	$Fidn23=0;
	$Fidn24=0;
	$Fidn25=0;

		while($ref = $sth->fetchrow_hashref()) {

		       	$FID = $ref->{'FID'};
		       	$Fidn = $ref->{'FIDN'};
		       	$Fidh = $ref->{'FIDH'};
		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

			#２桁に調整する
			$Fidn = substr($Fidn+100,1,2);



			if ($Fidh eq 0){
			#クローズ
				$Fidnx=$Fidn*1; 
				$Fidnopenx=$Fset2; 
			}else{
			#オープン
				$Fidnx=200; 
				$Fidnopenx=$Fset4; 
				##$Fidnxximg=$Fset4;

			}

			#ビンゴカードのオープン状況を作成します。
			if ($FID eq 1){
				$Fidn01=$Fidnx;
				$Fidh01=$Fidh;
			}elsif ($FID eq 2){
				$Fidn02=$Fidnx;
				$Fidh02=$Fidh;
			}elsif ($FID eq 3){
				$Fidn03=$Fidnx;
				$Fidh03=$Fidh;
			}elsif ($FID eq 4){
				$Fidn04=$Fidnx;
				$Fidh04=$Fidh;
			}elsif ($FID eq 5){
				$Fidn05=$Fidnx;
				$Fidh05=$Fidh;
			}elsif ($FID eq 6){
				$Fidn06=$Fidnx;
				$Fidh06=$Fidh;
			}elsif ($FID eq 7){
				$Fidn07=$Fidnx;
				$Fidh07=$Fidh;
			}elsif ($FID eq 8){
				$Fidn08=$Fidnx;
				$Fidh08=$Fidh;
			}elsif ($FID eq 9){
				$Fidn09=$Fidnx;
				$Fidh09=$Fidh;
			}elsif ($FID eq 10){
				$Fidn10=$Fidnx;
				$Fidh10=$Fidh;
			}elsif ($FID eq 11){
				$Fidn11=$Fidnx;
				$Fidh11=$Fidh;
			}elsif ($FID eq 12){
				$Fidn12=$Fidnx;
				$Fidh12=$Fidh;
			}elsif ($FID eq 13){
				$Fidn13=$Fidnx;
				$Fidh13=$Fidh;
			}elsif ($FID eq 14){
				$Fidn14=$Fidnx;
				$Fidh14=$Fidh;
			}elsif ($FID eq 15){
				$Fidn15=$Fidnx;
				$Fidh15=$Fidh;
			}elsif ($FID eq 16){
				$Fidn16=$Fidnx;
				$Fidh16=$Fidh;
			}elsif ($FID eq 17){
				$Fidn17=$Fidnx;
				$Fidh17=$Fidh;
			}elsif ($FID eq 18){
				$Fidn18=$Fidnx;
				$Fidh18=$Fidh;
			}elsif ($FID eq 19){
				$Fidn19=$Fidnx;
				$Fidh19=$Fidh;
			}elsif ($FID eq 20){
				$Fidn20=$Fidnx;
				$Fidh20=$Fidh;
			}elsif ($FID eq 21){
				$Fidn21=$Fidnx;
				$Fidh21=$Fidh;
			}elsif ($FID eq 22){
				$Fidn22=$Fidnx;
				$Fidh22=$Fidh;
			}elsif ($FID eq 23){
				$Fidn23=$Fidnx;
				$Fidh23=$Fidh;
			}elsif ($FID eq 24){
				$Fidn24=$Fidnx;
				$Fidh24=$Fidh;
			}elsif ($FID eq 25){
				$Fidn25=$Fidnx;
				$Fidh25=$Fidh;
			}
		}


##
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


##FLASH
		print "\n";
		print "<!-- URL's used in the movie-->\n";
		print "<!-- text used in the movie-->\n";
		print "<!--Copy Right(c) 2003 AiNetMakoto.All right reselved.-->\n";
		print "<OBJECT classid=\"clsid:D27CDB6E-AE6D-11cf-96B8-444553540000\"\n";
		print " codebase=\"http://download.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,0,0\"\n";
		print " WIDTH=\"120\" HEIGHT=\"120\" id=\"bingov1\" ALIGN=\"\">\n";
		print " <PARAM NAME=movie VALUE=\"$PCSSL_20/bingov1.swf?$Li1&amp;$t1\">\n";
		print " <PARAM NAME=flashvars VALUE=\"$Li1&amp;$t1\" >\n";
		print " <PARAM NAME=quality VALUE=high>\n";
		print " <PARAM NAME=bgcolor VALUE=#FFFFFF>\n";
		print " <EMBED src=\"$PCSSL_20/bingov1.swf?$Li1&amp;$t1\"\n";
		print "  quality=high bgcolor=#FFFFFF  WIDTH=\"120\" HEIGHT=\"120\" NAME=\"bingov1\" ALIGN=\"\"\n";
		print "  TYPE=\"application/x-shockwave-flash\" PLUGINSPAGE=\"http://www.macromedia.com/go/getflashplayer\"\n";
		print "  flashvars=\"$Li1&amp;$t1\"\n";
		print " >\n";
		print " </EMBED>\n";
		print "</OBJECT>\n";

		#print "                </td>\n";
		}



	}

	#print "          </td>\n";
	#print "        </tr>\n";
	#print "       </table>\n";


	print "<br>\n";
	print "<br>\n";


	print "<font size=\"3\"><b>それでは、抽選結果までお楽しみに・・・しばらくお待ちください。</b></font><br><br>\n";
	print "<font size=\"3\"><b>ビンゴ結果は、$THname 様の <br> $Email のアドレスへ通知されます。</b></font><br>\n";
	#print "<font size=\"3\"><b>また、ユーザールームからも最大で過去５回までのレース結果を確認できます。</b></font><br>\n";
	print "<font size=\"3\"><b>抽選メールは、８回目、１２回目、１５回目の合計３回配信されます。</b></font><br>\n";
	#print "<font size=\"3\"><b>22:00～13:00 までがビンゴカードを参加手続き、または取り消しできる時間帯です。</b></font><br>\n";
	print "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br>\n";
#	print "<font size=\"3\">昼の部、夜の部の双方とも参加することも可能\です。<br>\n";
	print "<br>\n";
#	print "スケジュールは、<br>\n";
#	print "昼の部<br>\n";
#	print "参加できる時間帯 08:00～18:59<br>抽選 21:00 →（翌日）00:00 → 07:00<br>\n";
#	print "<br>\n";
#	print "夜の部<br>\n";
#	print "参加できる時間帯 20:00～（翌日）06:59<br>抽選 09:00 → 13:00 → 19:00</font><br>\n";
#	print "<br>\n";
	print "スケジュールは、<br>\n";
	print "参加できる時間帯 22:00～（翌日）20:59<br>抽選 11:00 → 14:00 → 21:00<br>\n";
	print "<br>\n";


#	print "          </td>\n";
#	print "        </tr>\n";


#	print "       </table>\n";
#	if ($Trktim >= '08:00:00' and $Trktim <= '19:59:59' ){
#		print "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回ツクル君のメールでビンゴは、昼の部のスケジュールで行われます。</b></font><br><br>\n";
#	}
#	if (($Trktim >= '20:00:00' and $Trktim <= '23:59:59') or ($Trktim >= '00:00:00' and $Trktim <= '07:59:59') ){
#		print "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回ツクル君のメールでビンゴは、夜の部のスケジュールで行われます。</b></font><br><br>\n";
#	}


#	print "</center>\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center>\n";
	print "                        このページは、このまま閉じてください。\n";
#	print "<br>\n";
#	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	print ">\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();


}
1;

