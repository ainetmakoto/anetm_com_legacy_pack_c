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



	print "<html><!-- #BeginTemplate \"/Templates/etmpspd.dwt\" -->\n";
	print "<head>\n";
	print "<title>スピードくじ</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633CC;\n";
	print "    scrollbar-face-color: #6633CC;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #6633CC; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr bgcolor=\"#9966FF\" align=\"center\" valign=\"middle\"> \n";
	print "    <td background=\"images/backspd.gif\"> \n";
	print "      <table width=\"650\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#FFFFFF\" height=\"100%\">\n";
	print "        <tr>\n";
	print "          <td align=\"left\" valign=\"top\" width=\"26\" height=\"100%\"> \n";
	print "            <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\" width=\"25\">\n";
	print "              <tr>\n";
	print "                <td height=\"25\" width=\"25\"><img src=\"images/tablemaru2_r1_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "              <tr>\n";
	print "                <td height=\"100%\">  </td>\n";
	print "              </tr>\n";
	print "              <tr>\n";
	print "                <td height=\"25\" width=\"25\"><img src=\"images/tablemaru2_r2_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "            </table>\n";
	print "            \n";
	print "          </td>\n";
	print "          <td align=\"left\" valign=\"top\" height=\"100%\" width=\"599\"><!-- #BeginEditable \"body\" -->\n";


	print "<a href=\"/\" target=\"_blank\">\n";
	print "<font size=2 color=#6633FF>「バーチャルコネクション」ツクル君のスピードくじ！</font>\n";
	print "</a>\n";


	if ($Maxseq2 eq 100){
		$Atarinam='大当たり';
	}else{
		$Atarinam='当たり';
	}

	print "            <font size=2 color=#6633FF> $THname 様の 今回の<font size=2><b> $Atarinam </b></font></font> <br>\n";
	print "            <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "              <tr> \n";



	print "                <td width=\"120\">\n";


	if ($Maxseq4 eq 0){
		$Atarityusennam='今回の抽選結果';
	}else{
		$Atarityusennam='この抽選は、再現です。';
	}

	print "<font size=2 color=#009966> 高額期待度 <font size=3 color=#9966FF><b>$Maxseq2</b></font> %</font>  \n";

	print "                </td>\n";
	#print "                <td width=\"120\">高額期待度５０％</td>\n";


##ここをアニメーションにして、ドキドキを再現！

##アニメーションは、固定のイメージファイルを複数用意する。

	print "                <td width=\"200\">\n";
	if ($Maxseq3 eq 1){

		print "<img src=\"$PCIMAGFILE/tsukurukujired1gp.gif\" border=0>\n";

	}elsif ($Maxseq3 eq 100000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired100000gp.gif\" border=0>\n";

	}elsif ($Maxseq3 eq 1000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired1000000gp.gif\" border=0>\n";

	}elsif ($Maxseq3 eq 3000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired3000000gp.gif\" border=0>\n";

	}elsif ($Maxseq3 eq 7000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired7000000gp.gif\" border=0>\n";

	}elsif ($Maxseq3 eq 70000000){

		print "<img src=\"$PCIMAGFILE/tsukurukujired7000000gp.gif\" border=0>\n";

	}else{

		print "<img src=\"$PCIMAGFILE/tsukurukujired1gp.gif\" border=0>\n";

	}

	print "                </td>\n";
	#print "                <td width=\"200\"><img src=\"images/tsukurukujired70000000gp.gif\" width=\"192\" height=\"32\"></td>\n";




	print "                <td><font size=2 color=#6633FF>ご訪問頂きありがとうございます！</font><br>\n";
	print "<font size=1>※この訪問と同時に、ＧＰは加算されています。 $Atarityusennam</font></td>\n";
	print "              </tr>\n";
	print "            </table>\n";
#	print "<br>「また携帯がつながらないや」\n";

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

#		print "ツクル君「$THname $TVMsgnam」\n";
		print "<font size=2 color=#6633FF>「 $TVMsgnam 」</font>\n";
#		print "<br clear=all>\n";
#
#		print "          </td>\n";
#		print "        </tr> \n";

	}


	print "            <!-- #EndEditable --></td>\n";
	print "          <td align=\"right\" valign=\"top\" width=\"25\" height=\"100%\"> \n";
	print "            <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\" width=\"25\">\n";
	print "              <tr>\n";
	print "                <td height=\"25\" width=\"25\"><img src=\"images/tablemaru2_r1_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "              <tr>\n";
	print "                <td height=\"100%\">  </td>\n";
	print "              </tr>\n";
	print "              <tr>\n";
	print "                <td height=\"25\" width=\"25\"><img src=\"images/tablemaru2_r2_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "            </table>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";

	print "            <form action=j.cgi method=POST name=Form>\n";
	print "	<INPUT TYPE=hidden NAME=EMAIL value=\"$Email\" >\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "   objName = \"EMAIL\";\n";
	print "   objDay = 7;\n";
	print "   \n";
	print "   setDay = new Date();\n";
	print "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	print "   strDay = setDay.toGMTString();\n";
	print "   document.cookie = objName + \"=\" + escape('$Email');\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "            </form>\n";

	print "</body>\n";
	print "<!-- #EndTemplate --></html>\n";






}
1;

