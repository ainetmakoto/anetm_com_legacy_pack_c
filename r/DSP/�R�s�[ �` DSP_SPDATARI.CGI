#!/usr/local/bin/perl
##########################################
#  懸賞メインフレーム表示  2000.09.14
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_SPDATARI {

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;



	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";
	print "<title>七福神のメールでビンゴ！</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

	print "<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #00FF00; font-size: 12px; text-decoration: underline ;}\n";
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633FF;\n";
	print "    scrollbar-face-color: #6633FF;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #9999FF; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";

	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\" leftmargin=\"1\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "<a href=\"$PCSSL_20/\" target=\"_blank\">\n";

	#print "<font size=2 color=#6633FF>バーチャルコネクションサービスのスピードくじ。訪問してくれて、ありがとうございます。</font><br>\n";
	#print "<font size=2 color=#6633FF>$THname 様の 今回のツクル君のスピードくじ <font size=2><b> 大当たり </b></font>  </font><font size=2 color=#6633FF> 期待度 <font size=3>$Maxseq2 %</font> </font>\n";
	#print "<font size=1>ユーザールームへログインして確認して交換してね！（期限切れあり）</font><br>\n";


	print "<font size=2 color=#6633FF>「七福神のメールでビンゴ！」ツクル君のスピードくじ！　ご訪問して頂き、ありがとうございます。</font>\n";


	#メッセージの一覧を取得
#	$PistrMEMBID=$MembID;
#	SQL_CHK_6150_MSGIDALL();
	SQL_CHK_6140_MSGIDALL();

	#レコード件数の乱数で、ループして決定する
	if ($intRet eq 0){
		#print "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$VMsgnam = "最近・・・";
		$Reccount=0;
		$rr=$intRet;
		#乱数
		$RndmsgID = int(rand $rr);

		while($ref = $sth->fetchrow_hashref()) {
			if ($RndmsgID eq $Reccount ){
		        	$VMsgnam = $ref->{'MSGNAM'};
			}
			$Reccount++;
		}

		$PistrTAGSTR = $VMsgnam;
		COV_TAGSTR();
		$TVMsgnam=$PistrTAGSTR;

#		print "        <tr> \n";
#		print "          <td width=\"50%\" bgcolor=#FFFFFF>\n";
#
#		#print "<br>\n";
#		print "      <script language=JavaScript>\n";
#		print "<!--\n";
#		print "myLine = 9;                               // 乱数の数\n";
#		print "myMes = new Array(                        // 画像の設定\n";
#		print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 aligin=left >\",\n";
#		print "  \"<img src=$PCIMAGFILE/saiseinerua2.gif border=0 aligin=left >\"\n";
#		print ");\n";
#		print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
#		print "document.write(myMes[myRnd]);             // タグを表示する\n";
#		print "//-->\n";
#		print "</script>\n";

		print "「$THname $TVMsgnam」\n";
#		print "<br clear=all>\n";
#
#		print "          </td>\n";
#		print "        </tr> \n";

	}


	print "<br>\n";

	print "<table width=100%>\n";
	print "<tr>\n";
	print "<td width=40%>\n";


	if ($Maxseq2 eq 100){
		$Atarinam='大当たり';
	}else{
		$Atarinam='当たり';
	}

	if ($Maxseq4 eq 0){
		$Atarityusennam='今回の抽選結果';
	}else{
		$Atarityusennam='この抽選は、再現です。';
	}

	print "<font size=2 color=#6633FF> $THname 様の 今回の<font size=2><b> $Atarinam </b></font></font><font size=2 color=#009966> 高額期待度 <font size=3 color=#9966FF><b>$Maxseq2</b></font> %</font>  \n";

##ここをアニメーションにして、ドキドキを再現！

##アニメーションは、固定のイメージファイルを複数用意する。


	print "</td>\n";
#	print "</tr>\n";
#	print "<tr>\n";
	print "<td width=60%>\n";

	if ($Maxseq3 eq 1){

		print "<img src=\"$PCIMAGFILE/tsukurukujired1gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}elsif ($Maxseq3 eq 100000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired100000gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}elsif ($Maxseq3 eq 1000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired1000000gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}elsif ($Maxseq3 eq 3000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired3000000gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}elsif ($Maxseq3 eq 7000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired7000000gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}elsif ($Maxseq3 eq 70000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired7000000gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}else{

		print "<img src=\"$PCIMAGFILE/tsukurukujired1gp.gif\" border=0><font size=1>※この訪問と同時に、ＢＰは加算されています。 $Atarityusennam</font><br>\n";

	}

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";


	print "</body>\n";
	print "</html>\n";





}
1;

