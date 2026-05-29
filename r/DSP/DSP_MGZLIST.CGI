#!/usr/local/bin/perl
##########################################
#  メールマガジンリスト表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZLIST {



	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/ytemp3.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title>わらしべネット</title>\n";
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
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	print "<p> <br>\n";
	print "  <!-- #BeginEditable \"body1\" --><!-- #EndEditable --> </p>\n";
	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td width=\"14\" align=\"left\" valign=\"top\">   </td>\n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" -->\n";
	print "      <p><b><font color=\"#6666FF\">メールマガジンの配信。</font></b><br>\n";
	print "        <br>\n";
	print "        <font size=\"2\" color=\"#6666FF\">配信したいメールマガジンをお選びください。<br>\n";
	print "        </font> </p>\n";


#登録しているメールマガジンすべてを表示します。
	SQL_CHK_6910_ALL();
	$sthm = $sth;


	if ($intRet eq 0){
	#ＮＧ

		print "配信できるメールマガジンはありません。<br>\n";
	}
	else {

		print "      <table border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#6699FF\" width=\"660\">\n";
		print "        <tr bgcolor=\"#6666FF\"> \n";
		print "          <td width=\"51\"><font color=\"#FFFFFF\" size=\"2\">MGZID</font></td>\n";
		print "          <td width=\"75\"><font color=\"#FFFFFF\" size=\"2\">登録<br>\n";
		print "            日付時刻</font></td>\n";
		print "          <td width=\"212\"><font color=\"#FFFFFF\" size=\"2\">メールマガジン</font></td>\n";
		print "          <td width=\"172\"><font color=\"#FFFFFF\" size=\"2\">配信数</font></td>\n";
		print "          <td width=\"138\"><font color=\"#FFFFFF\" size=\"2\">詳細</font></td>\n";
		print "        </tr>\n";



		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

			#オーダー情報を取得
	        	$VMgzID = $ref->{'MGZID'};
	        	$VEmail = $ref->{'EMAIL'};
	        	$VMelmagnam = $ref->{'MELMAGNAM'};
	        	$VBigmsg = $ref->{'BIGMSG'};
	        	$VSimei = $ref->{'SIMEI'};
	        	$VUrl = $ref->{'URL'};
		       	$VHksyuki = $ref->{'HKSYUKI'};
		       	$VHkmon = $ref->{'HKMON'};
		       	$VHktue = $ref->{'HKTUE'};
		       	$VHkweb = $ref->{'HKWEB'};
		       	$VHkthu = $ref->{'HKTHU'};
		       	$VHkfri = $ref->{'HKFRI'};
		       	$VHksat = $ref->{'HKSAT'};
		       	$VHksun = $ref->{'HKSUN'};
		       	$VNkyymd = $ref->{'NKYYMD'};
		       	$VNkytim = $ref->{'NKYTIM'};

			#発行部数

			$PistrMGZID=$VMgzID;
			SQL_CHK_6017_MGZIDCOUNT();
			if ($intRet eq 0){
			       	$VHcount = 0;
			}else{
				$ref = $sth->fetchrow_hashref();
			       	$VHcount = $ref->{'HCOUNT'};
			}


			$PistrMGZID=$VMgzID;
			SQL_CHK_6037_MGZIDCOUNT();
			if ($intRet eq 0){
			       	$VFreeHcount = 0;
			}else{
				$ref = $sth->fetchrow_hashref();
			       	$VFreeHcount = $ref->{'HCOUNT'};
			}



			print "        <tr> \n";
			print "          <td width=\"51\" height=\"16\"> \n";
			print "            <p>$VMgzID</p>\n";
			print "          </td>\n";
			print "          <td width=\"75\" height=\"16\"> \n";
			print "            <p>$VNkyymd $VNkytim</p>\n";
			print "          </td>\n";
			print "          <td width=\"212\" height=\"16\"> \n";
			print "            <p><a href=\"$PCCGINAME_00?SC=DSP_MGZTRK&MGZID=$VMgzID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$VMelmagnam</a></p>\n";
			print "          </td>\n";
			print "          <td width=\"172\" height=\"16\">$VHcount <br> <font color=#FF0000> $VFreeHcount </font></td>\n";
			print "          <td width=\"138\" height=\"16\"><a href=\"$PCCGINAME_00?SC=DSP_MGZDMTRKLIST&MGZID=$VMgzID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">配信予\約<br>履歴</a></td>\n";
			print "        </tr>\n";
		}
		print "      </table>\n";

	}

	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";

	print "      <p>   </p>\n";
	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<p>  </p>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";


}
1;

