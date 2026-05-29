#!/usr/local/bin/perl
##########################################
#  ＳＧＭメインメニューを印字する  2000.03.25
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2
#	引数 OUT  なし
#	
#	備考	補足メッセージも印字
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_RGMMAINMENU {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	$PistrMEMBID=$MembID;
	SQL_CHK_6066_MEMBID();
	if ($intRet eq 0){
		$FMEICnt='0';
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$FMEICnt = $ref->{'CNT'};
	}


	$CMUrl='';
	$MMGp=$Gp;	
	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";
	DSP_CMRNDOM2();
	$Gp=$MMGp;	
	$CMUrl=$Url;

	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_6050_SUMMEMBIDMEMBIDTRKYM();
	if ($intRet eq 0){
		$GetMonGp = 0;
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref->{'SUMGETGP'};
	}

	$PistrOYAMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDREQMEMBID();
	if ($intRet >= 0){
		$Oyacnt = $intRet;
	}else{
		$Oyacnt = 0;
	}


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/mntmpmemb.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title>七福神のメールでビンゴ！</title>\n";
	print "<!-- #EndEditable --> \n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"robots\" content=\"index,follow\">\n";
	print "<meta name=\"description\" content=\"当たり放題懸賞！厳選サンプルツール集！i-mode対応のゲームツクル君が大人気！フリーウェアツールが満載！専用サーバ！ドメイン取得！フリーウェア満載。\">\n";
	print "<meta name=\"keywords\" content=\"専用サーバ,当たる,懸賞,サンプルツール,ツクル君,競馬,ケイバデン,ギャンブル大帝,ネットコネクション\n";
	print ",メールでビンゴ！,アイネットマコト,鶴丸誠,まこりん,プレゼント,コミュニケーション,悩み,デベロッパーツール,厳選サンプルツール集\n";
	print ",探し物,コミュニケーション,悩み,病気,人間関係,仕事,開発,インターネット,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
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
	print "    scrollbar-base-color: #009966;\n";
	print "    scrollbar-face-color: #009966;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #009966; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";
	print "</head>\n";
	print "<body bgcolor=\"#FFFFFF\" onLoad=\"prndatetime();\" onContextmenu=\"return false\">\n";
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=\"#FFFFFF\">\n";
	print "  <tr> \n";
	print "    <td width=\"250\"> \n";
	print "       <table border=1 width=\"250\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"1\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">$THname </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"1\"color=#FFFFFF>メールアドレス</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Email </font></td>\n";
	print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"1\"color=#FFFFFF>Ｒｅｑ</font> </td>\n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Vp Req </font></td>\n";
	#print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"1\"color=#FFFFFF>ＢＰ</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Gp BP </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "    <td width=\"200\"> \n";
	print "      <p><center><img src=\"images/userroom2.gif\" ><br><br><a href=\"index.htm\"><font size=\"2\" color=\"#6633FF\">ログアウトするにはここをクリック</font></a></center><br>\n";
	#print "        <font size=\"2\" color=\"#009966\">ユーザールームに戻る</font> </p>\n";
	print "         </p>\n";
	print "    </td>\n";
	print "    <td width=\"260\">\n";

	print "      <font color=#6633FF>\n";

#時刻別に、メッセージを表示する
#また、お正月、誕生日、お盆、のメッセージをご用意

	if ($hour >= '06' and  $hour <= '10'){

		print "「$THname 様 おはよう！」\n";

	}elsif ($hour >= '11' and  $hour <= '17'){

		print "「$THname 様 こんちは！」\n";
	}else{

		print "「$THname 様 こんばんわ！」\n";
	}

	print "      </font>\n";
	#print "      <p><img src=$PCIMAGFILE/userroom.gif ></p>\n";
	print "<br clear=all>\n";
	#print "<br>\n";



	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";


	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td><!-- #BeginEditable \"body2\" --> \n";
	print "      <table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "        <tr> \n";
	print "          <td width=\"150\" bgcolor=\"#009966\" align=\"left\" valign=\"top\"> <img src=\"images/private.gif\" width=\"156\" height=\"41\"><br>\n";
	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">・登録情報変更</font></a><br>\n";
	print "            <a href=\"index.htm\"><font size=\"2\" color=\"#FFFFFF\">・ログアウト</font></a><br>\n";
	print "            <a href=\"info.htm\"  target=\"_blank\"><font size=\"2\" color=\"#FFFFFF\">・お問い合わせ</font></a><br>\n";
	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">・退会</font></a><br>\n";
	print "            <img src=\"images/vcnservice.gif\" width=\"156\" height=\"41\"><br>\n";


	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" color=\"#FFFFFF\">・七福神のメールでビンゴ</font></a><br>\n";
#	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_HITORIGOTOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">・メールマガジン</font></a><br>\n";
	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGODM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">・七福神の予\告通知メール（日刊）</font></a><br>\n";
	print "            <br>\n";
	print "            <br>\n";
	#print "            <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" color=\"#FFFFFF\">・お友達を紹介する</font></a><br>\n";
	print "            <br>\n";
	print "            <p> \n";
	print "              <script language=JavaScript>\n";
	print "<!--\n";
	print "function prndatetime()\n";
	print "{\n";
	print "	youbi = new Array(\"日\",\"月\",\"火\",\"水\",\"木\",\"金\",\"土\");\n";
	print "	myDate = new Date();\n";
	print "	eyDate = new Date();\n";
	print "	jyDate = new Date();\n";
	print "\n";
	print "\n";
	print "	\n";
	print "	jisa=myDate.getTimezoneOffset()/60;\n";
	print "\n";
	print "	jyDate.setTime(myDate.getTime()+(jisa+9)*60*60*1000);\n";
	print "\n";
	print "	theJDate = jyDate.getDate();\n";
	print "	theJDay = youbi[jyDate.getDay()];\n";
	print "	theJFyear = jyDate.getFullYear();\n";
	print "	theJMonth = jyDate.getMonth() +1;\n";
	print "\n";
	print "	theJUTCH = jyDate.getHours();\n";
	print "	theJUTCM = jyDate.getMinutes();\n";
	print "	theJUTCS = jyDate.getSeconds();\n";
	print "\n";
	print "	theJUTCH = theJUTCH + 100;\n";
	print "	theJUTCM = theJUTCM + 100;\n";
	print "	theJUTCS = theJUTCS + 100;\n";
	print "\n";
	print "	theSTRJUTCH = new String(theJUTCH);\n";
	print "	theSTRJUTCM = new String(theJUTCM);\n";
	print "	theSTRJUTCS = new String(theJUTCS);\n";
	print "\n";
	print "	theJUTCH = theSTRJUTCH.substr(1,2);\n";
	print "	theJUTCM = theSTRJUTCM.substr(1,2);\n";
	print "	theJUTCS = theSTRJUTCS.substr(1,2);\n";
	print "\n";
	print "	eyDate.setTime(myDate.getTime()+(jisa+1)*60*60*1000);\n";
	print "\n";
	print "	theEDate = eyDate.getDate();\n";
	print "	theEDay = youbi[eyDate.getDay()];\n";
	print "	theEFyear = eyDate.getFullYear();\n";
	print "	theEMonth = eyDate.getMonth() +1;\n";
	print "\n";
	print "	theEUTCH = eyDate.getHours();\n";
	print "	theEUTCM = eyDate.getMinutes();\n";
	print "	theEUTCS = eyDate.getSeconds();\n";
	print "\n";
	print "\n";
	print "	jtime=\"\"+theJFyear+\"/\"+theJMonth+\"/\"+theJDate+\"\";\n";
	print "	jtime2=\"\"+\"(\"+theJDay+\")\"+theJUTCH+\":\"+theJUTCM+\":\"+theJUTCS;\n";
	print "\n";
	print "	etime=\"\"+theEFyear+\"/\"+theEMonth+\"/\"+theEDate+\"\";\n";
	print "	etime2=\"\"+\"(\"+theEDay+\")\"+theEUTCH+\":\"+theEUTCM+\":\"+theEUTCS;\n";
	print "\n";
	print "\n";
	print "	document.Form2.JTIME.value=jtime;\n";
	print "	document.Form2.JTIME2.value=jtime2;\n";
	print "\n";
	print "        an=navigator.appName;\n";
	print "        av=navigator.appVersion;\n";
	print "\n";
	print " if ((an.indexOf(\"Microsoft\")<0) ){\n";
	print "  document.Form2.JTIME.size=12;\n";
	print "  document.Form2.JTIME.size=12;\n";
	print " }else{\n";
	print "  document.Form2.JTIME.size=15;\n";
	print "  document.Form2.JTIME.size=15;\n";
	print " }\n";
	print "\n";
	print "  setTimeout(\"prndatetime()\",200);\n";
	print "\n";
	print "}\n";
	print "//-->\n";
	print "</script>\n";
	print "            </p>\n";
	print "            <form name=Form2>\n";
	print "              <center>\n";
	print "                <input type=text name=JTIME  size=15 \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #00CC00; background-color:#009966;\"\n";
	print " >\n";
	print "                <br>\n";
	print "                <input type=text name=JTIME2  size=15 \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #00CC00; background-color:#009966;\"\n";
	print " >\n";
	print "              </center>\n";
	print "            </form>\n";
	print "            <p><br>\n";
	print "              <script language=\"JavaScript\">\n";
	print "<!--\n";
	print "if( (navigator.appName == 'Microsoft Internet Explorer') && (navigator.appVersion >= \"4.0\" ) ){\n";
	print " document.writeln ('<a href=\"#\" onclick=\"window.external.addFavorite('+\"'http://anetm.com/r/','メールでビンゴ！');\"+'\"><font size=2 color=#FFFFFF>お気に入りに追加するにはここをクリック</font></a>');\n";
	print "}\n";
	print "function openWin(url,winName,features) \n";
	print "		{ \n";
	print "	     popWin = window.open(url,winName,features);\n";
	print "	     if(popWin.focus) popWin.focus();\n";
	print "	}\n";
	print "// -->\n";
	print "</script>\n";
	print "              <br>\n";
	print "              <br>\n";
	print "            </p>\n";
	print "            <a href=\"http://anetm.com/ATLINK/\" target=\"_blank\"> <font size=\"2\" color=\"#FFFFFF\">●２４時間３６５日の安心をあなたにAT-LINK専用サーバ・サービスお勧めのサーバです。 \n";
	print "            </font></a><br>\n";
	print "            <br>\n";
	print "            <img src=\"images/anetm.gif\" width=\"156\" height=\"41\"><br>\n";
	#print "            ・会社概要<br>\n";
	#print "            ・プライバシー・ポリシー <br>\n";
	print "            <img src=\"images/spacer16005.gif\" width=\"160\" height=\"5\"> </td>\n";
	print "          <td width=\"24\">  </td>\n";
	print "          <td width=\"529\" align=\"left\" valign=\"top\"> \n";

#	print "          <br> \n";


##########コンテンツここから

	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";



	if ($FMEICnt >0){

		#print "<br>\n";
		#print "<a href=\"$PCSSL_70/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" >\n";
		#print "<font size=\"4\" color=#0000FF> $FMEICnt 回宛名不明で、戻ってきました。<br>\n";
		#print "あなたのメールアドレスに、誤りがあるようです。修正をお願いいたします。（メールアドレスは、半角文字）<br>\n";
		#print "いますぐメールアドレスを修正するなら、ここをクリック。<br>このままほうっておくと、自動解約になります。！！<br></a>\n";
		#print "<br>\n";


		print "        <tr> \n";
		print "          <td width=\"50%\" bgcolor=#00CC00>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●メールアドレス戻りのお知らせ</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";

		print "        <tr>\n";
		print "          <td width=\"50%\"  > \n";
		print "<font size=\"2\" color=#FF0000>\n";
		print "<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKNGSCLS&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" >メールでビンゴ！では、「七福神のメールでビンゴ！ 通信」<br>\n";
		print "を受け取って頂く事によりメールアドレスの確認をしております。<br>\n";
		print "あなた様宛の「七福神のメールでビンゴ！ 通信」が不達になっております　「 $FMEICnt 回目」<br>\n";
		print "<br>\n";
		print "３回不達となった時点で自動退会となり、今まで貯めて頂いた<br>\n";
		print "ＢＰ、現在行っている懸賞の当選の権利等すべて抹消されます。<br>\n";
		print "（当選されて、発送準備中でも発送されません）ので、<br>\n";
		print "○登録情報の変更　よりメールアドレスの確認／変更<br>\n";
		print "をお願いします。<br>\n";
		print "<br>\n";
		print "不達の状態はココをクリックする事によって解除されます。</font></a><br>\n";
		print "</font >\n";
		print "<br>\n";
		print "          </td>\n";
		print "        </tr>\n";

	}







	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●七福神のメールでビンゴ！のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";

	print "          予\告通知メールでは、抽選番号を予\告して七福神のメールでビンゴ！のチャンスを拡大するサービスです。<br>\n";
	print "          この機能\を利用すると、毎日、次回行われる七福神のメールでビンゴの抽選番号が、予\告としてを知ることができます。<br>\n";


	print "          <img src=images/tosyo.gif width=60 height=60 align=\"left\">月間<a href=\"$PCSSL_20/info.htm#GP\" target=\"_blank\">ＢＰ</a>ランキングで、<br>\n";
	print "          <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\">図書券 2,000円分 を３名様にプレゼント！[2003/02/01から拡大]<br>\n";
	print "          １位 , ２位  , ３３位 の方（同順の場合は抽選です。）[2003/02/01から拡大]<br>\n";
	print "<br clear=\"all\">\n";
	print "          ビンゴカードの配置も自由自在！要望多数によりビンゴチャンス拡大！<br>\n";
	print "          ラッキービンゴラインで揃えると、ビッグボーナスに！<br>\n";
	print "<br>\n";
	print "参加はこちらから！</a><br>\n";
	print "          ＢＩＧボーナスＢＰが獲得できるプレミアム多数です！<img src=images/tsukurukujired70000000gp.gif border=\"0\"><br>\n";


	#$Vtextwork1='ツクル君のスピードくじ！付きＰＲ';
	#$Vtextwork2='━━━━━【特選記事】━━━━━';

	#$Vtext =~ s/$Vtextwork1/$Vtextwork2/ig;
	$TMelmagx=$Vtext;

	$PistrTAGSTR = $TMelmagx;
	COV_TAGSTR();
	$TMelmagx=$PistrTAGSTR;
	$WStrMelmagx=$TMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=sub_p16strlength($WStrMelmagx);



	while(1) {
		$Kseq++;
		$SStr=substr($WStrMelmagx,$Spoint,1);
		$SStr2=substr($WStrMelmagx,$Spoint,7);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;


		$WStrMelmagx1='';

		if ($SStr2 eq 'http://' ){

			#$Spoint=$Spoint+11;
			$Spoint=$Spoint-2;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				$Spoint=$Spoint+$SLength;
				$SStr=substr($WStrMelmagx,$Spoint,1);

				$SStr2=substr($WStrMelmagx,$Spoint,4);
				$SStr3=substr($WStrMelmagx,$Spoint,2);
				if ($SStr eq ' ' or $SStr3 eq '　' or $SStr2 eq '<br>'){
					last;
				}

				$WStrMelmagx1.= $SStr;

			}

			#$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank> $WStrMelmagx1 </a>";
#			$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank onMouseMove=\"status=$AdcontID\"> もっと詳しく見てみる </a>";

			#$WStrMelmagx1.= $SStr;

		}else{

			$WStrMelmagx1=$SStr;

		}

		$WStrMelmagx2 .= $WStrMelmagx1;
	
	}	


	$TMelmagx=$WStrMelmagx2;



	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#FFFFFF>\n";
	print "<a href=\"$CMUrl\" target=_blank onMouseMove=\"status=$AdcontID\"><font size=\"2\" face=\"ＭＳ ゴシック\" color=#009966>";
	print "$TMelmagx <br>";
	print "</a></font>";
	print "          </td>\n";
	print "        </tr> \n";


	print "          </td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●ＢＰランキングのお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";


	#今月の懸賞対象
	$SDaynam=$year.$mon.'01';
	$EDaynam=$year.$mon.'31';
	#print "          <center>　\n";
	#if ($MembID eq '000000000M'){
	#	print "                      今月の懸賞対象<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&as=$MembID\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
	#}else{
		print "                      今月の懸賞対象<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">BPランキングTOP100</font></a><br>\n";
	#}
	#print "                      今月の<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
	#print "          　</center>\n";


	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		print "                      <a href=\"$PCSSL_20/gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＢＰランキング当選者の発表\</font></a><br>\n";
		print "          メールにて、あわせてご連絡させていただきました。<br>\n";
		print "          該当された方は、あわせてご確認いただきますようお願いいたします。<br>\n";
	}


	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$now\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>/\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPWRSRANK2&x=$now\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングワースト1000</font></a><br>\n";


	print "<br>\n";

	print "          </td>\n";
	print "        </tr>\n";






	print "       </table>\n";

###管理者でのログインのときは、
	if ($MembID eq "000000000M"){


		print "        <hr color=#00FF00 size=15>\n";
		print "        <h3>メールでビンゴ！</h3>\n";
		#print "        <font color=#FF0000> $Trkymd $Trktim 時点のフレッツアイ申\し込み情報を取得します。</font>\n";

		print "        <table width=\"60%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#009966\">\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >バーチャルユーザー検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";


		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZTRK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >メールマガジン新規登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZLIST&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_GPRANK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID target=\"_blank\" >期間指定ＲＰランキング検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（期間指定ＲＰランキング検索でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "        </table>\n";


	}


##########コンテンツここまで
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";

#	print "      <table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
#	print "        <tr> \n";
#	print "          <td width=\"150\" bgcolor=\"#009966\"><img src=\"images/spacer16005.gif\" width=\"160\" height=\"5\"> \n";
#	print "          </td>\n";
#	print "          <td width=\"24\">  </td>\n";
#	print "          <td width=\"529\"> \n";
#	print "            <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
#	print "              <tr> \n";
#	print "                <td width=\"33%\"> <a href=\"http://warashi.com/y/\"  target=\"_blank\"> \n";
#	print "                  <font face=\"ＭＳ Ｐゴシック, Osaka\" size=\"2\" color=\"#009966\">夢が動き出す！</font><br>\n";
#	print "                  <img src=\"http://warashi.com/y/images/warbnr10060.gif\" alt=\"(^^)/自動アフィリエイト、ボーナスくじ、福の神オーナー... 夢が動き出す！ここをクリック!\" border=\"0\"> \n";
#	print "                  </a> <br>\n";
#	print "                </td>\n";
#	print "                <td width=\"33%\"> <a href=\"http://px.a8.net/svt/ejp?a8mat=6KBTN+679LEI+PU+5YRHD\" target=\"_blank\"> \n";
#	print "                  <font face=\"ＭＳ Ｐゴシック, Osaka\" size=\"2\" color=\"#009966\">１０００万円大当たりチャンス</font><br>\n";
#	print "                  <img border=\"0\" width=\"100\" height=\"60\" alt=\"Click Here!\" src=\"http://ad.a8.net/svt/bgt?aid=011026139375&wid=002&eno=01&mid=s00000000093001002000&mc=1\"></a> \n";
#	print "                  <img border=\"0\" width=\"1\" height=\"1\" src=\"http://ad.a8.net/0.gif?a8mat=6KBTN+679LEI+PU+5YRHD\"> \n";
#	print "                  <br>\n";
#	print "                </td>\n";
#	print "                <td width=\"33%\"> <a href=\"http://www.accesstrade.net/at/c.html?rk=010001a00003sn\" target=\"_blank\"> \n";
#	print "                  <font face=\"ＭＳ Ｐゴシック, Osaka\" size=\"2\" color=\"#009966\">いま大人気！</font><br>\n";
#	print "                  <img src=\"http://www.accesstrade.net/at/r.html?rk=010001a00003sn\" alt=\"夢の高確率！懸賞サイト「ドリームプライズ」\" border=\"0\"> \n";
#	print "                  </a> <br>\n";
#	print "                </td>\n";
#	print "              </tr>\n";
#	print "            </table>\n";
#	print "          </td>\n";
#	print "        </tr>\n";
#	print "      </table>\n";
	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr bgcolor=\"#666666\"> \n";
	print "    <td><font color=\"#FFFFFF\" size=\"2\">「メールでビンゴ！」の注意点</font></td>\n";
	print "  </tr>\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td> <font size=\"2\" color=\"#333333\">●メールでビンゴ！は、エンターテイメントをお楽しみいただきながら、\n";
	print "賞品を争奪していただくサービスです。どうぞ、お気軽にお楽しみください。なお、メールでビンゴ！は、\n";
	print "アイネットマコトにより広告収益をベースに運営しております。 \n";
	print "      </font></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<br>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";








exit;

}

1;
