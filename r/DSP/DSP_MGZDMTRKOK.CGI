#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRKOK {


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MGZDMDATAINS.CGI";
	CHK_MGZDMDATAINS();

		$PistrMGZID=$MgzID;
		SQL_CHK_6910_MGZID();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし



	        	$Email = '';
	        	$Melmagnam = '';
	        	$Bigmsg = '';
	        	$Simei = '';
	        	$Url = 'http://';
		       	$Hksyuki = '';
		       	$Hkmon = '0';
		       	$Hktue = '0';
		       	$Hkweb = '0';
		       	$Hkthu = '0';
		       	$Hkfri = '0';
		       	$Hksat = '0';
		       	$Hksun = '0';

			$Mgzimg='';
			$Mgzset='';
		



		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};



		}

$Mfrom=$Email;

	#登録メールを配信します。（ただし、予約状態）（マガジンイメージを送信します）
	require "$PCMOJPATH/MAIL/MAIL_MGZDMTRK.CGI";
	MAIL_MGZDMTRK();



	#仮登録完了の表示（メールを送信、メールをクリックのアナウンスを記述する）



	$PistrTAGSTR = $Melmagnam;
	COV_TAGSTR();
	$TMelmagnam=$PistrTAGSTR;

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/ytemp5.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title> Thank you!登録が終了いたしました。</title>\n";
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
	print "<table width=\"700\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#6600FF\">\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --> \n";
	print "      <div align=\"center\">\n";
	print "        <p><font color=\"#FF66CC\">$TMelmagnam様  確認メールを（$Mfrom）宛てに送信いたしました。</font><br>\n";

	print "        <font size=\"5\"color=\"#FF00FF\">ご利用、ありがとうございます。</font><br>\n";
	#print "        <p><font color=\"#FF66CC\">管理者へ「ルール違反」通知メール発信が、完了しました。</font><br>\n";
	#print "      <font size=\"2\">確認メールが届かない方は、メールアドレス入力ミスが考えられますので</font><br>\n";
	#print "      <font size=\"2\"><a href=\"mailto:$PCEMAIL_R100\">$PCEMAIL_R100</a>　へお問い合わせください。 </font><br>\n";


	print "      <br>\n";

	print "              <center>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";

	print "      </div>\n";

	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";


}
1;

