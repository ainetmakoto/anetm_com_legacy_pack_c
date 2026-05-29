#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_CLKMGZMSGTRKOK {

	#めるまが５行広告
	@Fields = ('MELMAGX1');
	foreach (@Fields) {
	$Melmagx1 = $in{$_};
	}

	#めるまが５行広告
	@Fields = ('MELMAGX2');
	foreach (@Fields) {
	$Melmagx2 = $in{$_};
	}

	#めるまが５行広告
	@Fields = ('MELMAGX3');
	foreach (@Fields) {
	$Melmagx3 = $in{$_};
	}

#ヘッダ部
$Mgzseq=1;
$Melmagx=$Melmagx1;


	#明細を初期化します
	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=$Mgzseq;
	$PistrSTRYMD=$Strymd;
	SQL_DEL_6662_CLKMGZIDMGZSEQSTRYMD();


	
	#メールマガジンを改行で分解取得する
	$Melmagseq=0;
	$Kseq=0;
	$Spoint=0;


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

					#メールマガジン明細をインサート
					SQL_INS_6662_CLKMGZIDMGZSEQ();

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
			SQL_INS_6662_CLKMGZIDMGZSEQ();


			$Melmagx="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Melmagx=$Melmagx.$SStr;

		}
		$EFlg=0;	
	
	}	













#記事中部
$Mgzseq=2;
$Melmagx=$Melmagx2;


	#明細を初期化します
	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=$Mgzseq;
	$PistrSTRYMD=$Strymd;
	SQL_DEL_6662_CLKMGZIDMGZSEQSTRYMD();


	
	#メールマガジンを改行で分解取得する
	$Melmagseq=0;
	$Kseq=0;
	$Spoint=0;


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

					#メールマガジン明細をインサート
					SQL_INS_6662_CLKMGZIDMGZSEQ();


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
			SQL_INS_6662_CLKMGZIDMGZSEQ();


			$Melmagx="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Melmagx=$Melmagx.$SStr;

		}
		$EFlg=0;	
	
	}	











#フッタ部
$Mgzseq=3;
$Melmagx=$Melmagx3;


	#明細を初期化します
	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=$Mgzseq;
	$PistrSTRYMD=$Strymd;
	SQL_DEL_6662_CLKMGZIDMGZSEQSTRYMD();


	
	#メールマガジンを改行で分解取得する
	$Melmagseq=0;
	$Kseq=0;
	$Spoint=0;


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

					#メールマガジン明細をインサート
					SQL_INS_6662_CLKMGZIDMGZSEQ();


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
			SQL_INS_6662_CLKMGZIDMGZSEQ();


			$Melmagx="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Melmagx=$Melmagx.$SStr;

		}
		$EFlg=0;	
	
	}	

	print "Content-type: text/html\n\n";

	print " \n";
	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/deffree.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title>ありがとうございました！</title>\n";
	print "<!-- #EndEditable --> \n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"keywords\" content=\"アフリエイトマジック,成果報酬,エンターテイメントツール,メールマガジン支援,発行者,広告主,\">\n";
	print "<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FFFF00; font-size: 12px; text-decoration: underline ;}\n";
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
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<table width=\"700\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#6600FF\">\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --> \n";
	print "      <div align=\"center\"><font size=\"3\"><b><font color=\"#3333FF\">登録しました。</font></b></font>\n";
	print "<br>\n";


	#print "$Warasts<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";

	
	#メインメニューを表示する
	##require "$PCMOJPATH/DSP/DSP_PRZMGZMAINMENU.CGI";
	##DSP_PRZMGZMAINMENU();


exit;

}
1;

