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
sub DSP_RGMMAINMENU_NEW {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();
	$PistrEMAIL=$Email;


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


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();

	#ヘッダ表示
	##DSP_HEAD2();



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

	#print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font> </td>\n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></td>\n";


	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966><font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font></td>\n";
	print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></a></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	if ($Nowrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています</b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}

	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "    <td width=\"200\"> \n";
	print "      <p><center><img src=\"images/userroom2.gif\" ><br><br><a href=\"index.htm\"><font size=\"2\" color=\"#6633FF\">ログアウトするにはここをクリック</font></a></center><br>\n";
	#print "        <font size=\"2\" color=\"#009966\">ユーザールームに戻る</font> </p>\n";
	print "         </p>\n";
	print "    </td>\n";
	print "    <td width=\"260\">\n";

	print "      <script language=JavaScript>\n";
	print "<!--\n";
	print "myLine = 9;                               // 乱数の数\n";
	print "myMes = new Array(                        // 画像の設定\n";
	print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityosyocka1.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityosyocka2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityosyocka3.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityosyocka4.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/saiseisyocka2.gif border=0 >\"\n";
	print ");\n";
	print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	print "document.write(myMes[myRnd]);             // タグを表示する\n";

	print "function openWin(url,winName,features) { \n";
	print "	     popWin = window.open(url,winName,features);\n";
	print "	     if(popWin.focus) popWin.focus();\n";
	#print "	\n";
	#print "	}\n";
	print "	}\n";




	print "//-->\n";
	print "</script>\n";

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



##########コンテンツここから







	print "\n";
	print "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\">\n";
	print "        <tr>\n";


	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"40\" height=\"40\"></td>\n";




	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC2();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		##DSP_INPUTERRMSG();

		$Gamemsg ="開催されていません。";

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

##ラッキーライン増設ここから
	       	$Lcline3 = $ref->{'LCLINE3'};
	       	$Lcline4 = $ref->{'LCLINE4'};
##ラッキーライン増設ここまで

	       	$TyusenF1 = $ref->{'F1'};
	       	$TyusenF2 = $ref->{'F2'};
	       	$TyusenF3 = $ref->{'F3'};
	       	$TyusenF4 = $ref->{'F4'};
	       	$TyusenF5 = $ref->{'F5'};
	       	$TyusenF6 = $ref->{'F6'};
	       	$TyusenF7 = $ref->{'F7'};
	       	$TyusenF8 = $ref->{'F8'};
	       	$TyusenF9 = $ref->{'F9'};
	       	$TyusenF10 = $ref->{'F10'};
	       	$TyusenF11 = $ref->{'F11'};
	       	$TyusenF12 = $ref->{'F12'};
	       	$TyusenF13 = $ref->{'F13'};
	       	$TyusenF14 = $ref->{'F14'};
	       	$TyusenF15 = $ref->{'F15'};

#前回のビンゴカード
		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$ZENKAIBingoID = $ref->{'BINGOID'};
	       	$ZENKAIHcnt = $ref->{'HCNT'};
	       	$ZENKAIMaxhcnt = $ref->{'MAXHCNT'};
	       	$ZENKAIFidn = $ref->{'FIDN'};
	       	$ZENKAILcline1 = $ref->{'LCLINE1'};
	       	$ZENKAILcline2 = $ref->{'LCLINE2'};

##ラッキーライン増設ここから
	       	$ZENKAILcline3 = $ref->{'LCLINE3'};
	       	$ZENKAILcline4 = $ref->{'LCLINE4'};
##ラッキーライン増設ここまで


		$PistrBINGOID = $ZENKAIBingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_3440_BINGOIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない

			$Gamemsg = "$ZENKAIBingoID回 不参加。<br>\n";

		}else{

			$Gamemsg = "$ZENKAIBingoID回 抽選中。<br>\n";
		}



		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_3440_BINGOIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない

			$Gamemsg .= "$BingoID回 参加可能\。<br>\n";

		}else{

			$Gamemsg .= "$BingoID回 参加済み。<br>\n";
		}

	}



	




	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#009900\"><font color=\"#FFFFFF\">メールでビンゴ！</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";


#	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
#	print "            <tr>\n";
#	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
#	print "                <tr>\n";
#	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/kakekkopk.gif\" alt=\"かけっこ！\" width=\"40\" height=\"40\"></td>\n";
#
#	print "                    <td width=\"40\" height=\"100%\">\n";
#	print "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GYANROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
#	print "<img src=\"images/kakekkopk.gif\" alt=\"かけっこ！\" width=\"40\" height=\"40\" border=\"0\">\n";
#	print "</a>\n";
#	print "</td>\n";
#
#	print "                  <td align=\"left\" valign=\"top\">１着を当てるゲーム！単純なだけに、読みきれば勝利確実！</td>\n";
#	print "                </tr>\n";
#	print "              </table></td>\n";
#	print "            </tr>\n";
#	print "            <tr>\n";
#	print "              <td bgcolor=\"#009900\"><font color=\"#FFFFFF\">かけっこ！</font></td>\n";
#	print "            </tr>\n";
#	print "          </table></td>\n";


	print "          </tr>\n";

	print "      </table>	\n";
	print "	<br>\n";
	print "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#009900\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	print "	  <tr>\n";
	print "	    <td width=\"33%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "	      <tr>\n";
	print "	        <td bgcolor=\"#009900\"><span class=\"style1\"><strong>入賞されますとプレゼント！</strong></span></td>\n";
	print "	        </tr>\n";
	print "	      <tr>\n";
	print "	        <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	print "	          <table width=\"100%\" border=\"0\">\n";
	print "                <tr>\n";
	print "                  <td width=\"68\" height=\"49\"><img src=\"images/tosyoms.gif\" alt=\"ピーターラビットの図書カード\" width=\"68\" height=\"49\" border=\"0\"></td>\n";
	print "                  <td>上記ゲームを御遊戯（無料）頂いてランキングに入賞されますと、図書券をプレゼントします。</td>\n";
	print "                </tr>\n";
	print "              </table>\n";
	print "	          <br>\n";
	print "	          お気軽にご参加ください。（参加する）<br>\n";
	print "	          過去の当選者一覧。<br></td>\n";
	print "	        </tr>\n";
	print "	      </table></td>\n";
	print "	    <td width=\"33%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "          <tr>\n";
	print "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong>ゲームでＢＰを獲得してねっ！</strong></span></td>\n";
	print "          </tr>\n";
	print "          <tr>\n";
	print "            <td height=\"100%\" align=\"left\" valign=\"top\">上記ゲームは、ＢＰ（ビンゴポイント）という当サイト共通の通貨利用します。ＢＰ（ビンゴポイント）は、上記ゲームを御遊戯頂くことで、消費、または獲得頂けます。ＢＰ（ビンゴポイント）を貯めてランキング入賞を目指して下さい。</td>\n";
	print "          </tr>\n";
	print "        </table></td>\n";
	print "	    <td width=\"34%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "          <tr>\n";
	print "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong>姉妹サイトもよろしくっ！</strong></span></td>\n";
	print "          </tr>\n";
	print "          <tr>\n";
	print "            <td height=\"100%\" align=\"left\" valign=\"top\">バーチャルコネクション<br>\n";
	print "              知りたがりぃ！？<br>\n";
	print "              ピース名鑑</td>\n";
	print "          </tr>\n";
	print "        </table></td>\n";
	print "	    </tr>\n";
	print "	  </table>\n";
	print "	<br>\n";
	print "	<br>\n";

	print "	<br>\n";
	print "	<br>\n";
























	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" width=\"100%\">\n";


	print "        <tr> \n";
	print "          <td  bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●重要なお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";

	print "いつも御遊戯頂いて大変有難うございます。<br>\n";
	print "七福神のビンゴバトラーは、10/31 を持ちましてサービスを停止とさせて頂きます。<br>\n";

	print "詳細は、今後当ホームページ等でお知らせをさせて頂きます。今しばらくお待ち下さい。<br>\n";
	print "ご協力とご理解をお願い致します。<br>\n";

	print "          </td>\n";
	print "        </tr>\n";


	if ($FMEICnt >0){

		#print "<br>\n";
		#print "<a href=\"$PCSSL_70/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" >\n";
		#print "<font size=\"4\" color=#0000FF> $FMEICnt 回宛名不明で、戻ってきました。<br>\n";
		#print "あなたのメールアドレスに、誤りがあるようです。修正をお願いいたします。（メールアドレスは、半角文字）<br>\n";
		#print "いますぐメールアドレスを修正するなら、ここをクリック。<br>このままほうっておくと、自動解約になります。！！<br></a>\n";
		#print "<br>\n";


		print "        <tr> \n";
		print "          <td  bgcolor=#FF0000>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●緊急！のお知らせ</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";

		print "        <tr>\n";
		print "          <td  bgcolor=#FF0000  > \n";
		print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKNGSCLS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=#FFFFFF><b>メールでビンゴ！では、「七福神のメールでビンゴ！ 通信」<br>\n";
		print "を受け取って頂く事によりメールアドレスの確認をしております。<br>\n";
		print "あなた様宛の「七福神のメールでビンゴ！ 通信」が不達になっております　「 $FMEICnt 回目」<br>\n";
		print "<br>\n";
		print "３回不達となった時点で自動退会となり、今まで貯めて頂いた<br>\n";
		print "ＢＰ、現在行っている懸賞の当選の権利等すべて抹消されます。<br>\n";
		print "（当選されて、発送準備中でも発送されません）ので、<br>\n";
		print "○登録情報の変更　よりメールアドレスの確認／変更<br>\n";
		print "をお願いします。<br>\n";
		print "<br>\n";
		print "<font size=3>警告の状態はココをクリックする事によって解除されます。</font></b></font></a><br>\n";
		print "<br>\n";
		print "          </td>\n";
		print "        </tr>\n";

	}


	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){

		print "        <tr> \n";
		print "          <td  bgcolor=#FF0000>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●ＢＰをもっとアップ！するには？</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";

		print "        <tr>\n";
		print "          <td  bgcolor=#FF0000 > \n";

		print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
		print "<font size=\"2\" color=#FFFFFF><b>獲得できるＢＰを１０倍にアップできます！<br>\n";
		print "アップするためには、こちらから簡単に行えます！<br>\n";
		print "ＢＰをアップする登録へはこちらからです。<br>\n";
		print "</font></b></a><br>\n";
		print "          </td>\n";
		print "        </tr>\n";

	}
       	





	print "        <tr> \n";
	print "          <td  bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●七福神のメールでビンゴ！のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";

	#print "<br>\n";
	print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">\n";
	print "<font color=#009900>予\告通知メールでは、抽選番号を予\告して七福神のメールでビンゴ！のチャンスを拡大するサービスです。<br>\n";
	print "この機能\を利用すると、毎日、次回行われる七福神のメールでビンゴの抽選番号が、予\告としてを知ることができます。<br>\n";
	print "ビンゴ抽選番号の予\告を知るには、ここをクリック！<br>\n";
	print "スピードくじもついてチャンス大幅拡大！</font></a><br>\n";

	print "<br>\n";

	print "          <img src=images/tosyom.gif width=60 height=60 align=\"left\">月間<a href=\"info.htm#GP\" target=\"_blank\">ＢＰ</a>ランキングで、<br>\n";

#if ($MembID eq '0000045610'){
#
#	print "          <a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM2&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font color=#009900>図書カード 2,000円分 を３名様にプレゼント！\n";
#}else{
	print "          <a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font color=#009900>図書カード 2,000円分 を３名様にプレゼント！\n";

#}
	print "          １位 , ２位  , ３３位 の方（同順の場合は抽選です。）\n";
	#print "          今回は、さらに当選枠が２倍に！<br>\n";
	#print "          １００位、１５０位、２００位の方へもプレゼントします！<br>\n";
	print "          ビンゴカードの配置も自由自在！要望多数によりビンゴチャンス拡大！\n";
	print "          ラッキービンゴラインで揃えると、ビッグボーナスに！</font><br>\n";
	print "参加はこちらから！</a>\n";
	print "<br clear=\"all\">\n";
	print "          ＢＩＧボーナスＢＰが獲得できるプレミアム多数です！<img src=images/tsukurukujired70000000gp.gif border=\"0\"><br>\n";


	print "          </td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td  bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●ＢＰランキングのお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";


#	#今月の懸賞対象
#	$SDaynam=$year.$mon.'01';
#	$EDaynam=$year.$mon.'31';
#	#print "          <center>　\n";
#	#if ($MembID eq '000000000M'){
#	#	print "                      今月の懸賞対象<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
#	#}else{
#		#print "                      今月の懸賞対象<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">BPランキングTOP100</font></a><br>\n";
#		print "                      今月の懸賞対象<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=300&RANKID=$PCRANKID_00&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">BPランキングTOP300</font></a><br>\n";
#	#}
#	#print "                      今月の<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
#	#print "          　</center>\n";

	print "<a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"4\">今月の懸賞対象BPランキングTOP300</font></a><br>\n";
	#print "ランキングの表\示形式が変わりました。<br>\n";
	#print "高負荷に伴いまして、各時刻 15分,45分で 集計更新される形式となりました。（30分ごと）<br>\n";
	#print "あわせて順位をユーザールームトップで表\示するようにしております。1000位を超える方は、「1000位超過」と表\示します<br>\n";
	print "各時刻 15分,45分で 集計更新される形式です。順位で1000位を超える方は、「1000位超過」と表\示します。<br>\n";
	print "締めである月末は23:59に集計され、下記のランキングで確認できます。<br>\n";
	print "<a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象BPランキングTOP300</font></a><br>\n";
	##print "※2004/02/01より開始します。<br>\n";


	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		print "                      <a href=\"gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＢＰランキング当選者の発表\</font></a><br>\n";
		print "          メールにて、あわせてご連絡させていただきました。<br>\n";
		print "          該当された方は、あわせてご確認いただきますようお願いいたします。<br>\n";
		print "<br>ご当選された方は、\n";
		print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBSYOHIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"3\" color=\"#009900\"><b><u>賞品当選情報</u></b></font></a><br>\n";
		print "より、賞品の発送先のご住所、および当選のコメントを添えて、事務局までご申\請をお願い致します。<br>※個人情報の取り扱いをより堅固に行うため、メールで住所等をお尋ねさせて頂く運用を廃止させて頂きました。ご協力をお願い致します。<br>\n";
	}


	print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
	##print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPWRSRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングワースト1000</font></a><br>\n";

	print "<br>\n";


	print "       <table border=1 width=\"80%\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00CC00 align=\"left\" height=\"10\" >\n";
	
	print "        <tr> \n";

	#print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font> </td>\n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></td>\n";


	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966><font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font></td>\n";
	print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></a></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	if ($Nowrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています</b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}

	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"2\"color=#FFFFFF>前回集計時順位 と BP</font> </td>\n";

	if ($Oldrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">集計しています</font></td>\n";
	}elsif ($Oldrank < 1){
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">$Oldgp BPで<br> $Oldrank 位でした</font></td>\n";
	}
	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#009966> <font size=\"2\"color=#FFFFFF>前月集計時順位 と BP</font> </td>\n";

	if ($Zenrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">集計しています</font></a></td>\n";
	}elsif ($Zenrank < 1){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></a></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">$Zengp BPで<br> $Zenrank 位でした</font></a></td>\n";
	}
	print "        </tr>\n";

	print "      </table>\n";


	print "          </td>\n";
	print "        </tr>\n";



	print "        <tr> \n";
	print "          <td  bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●お友達紹介のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";
	#print "          ★「オーナープレゼント」を開始しました。2002/10 からスタートしています。<br>\n";
	#print "          （今回は 10月 11月 12月 から抽選します。）<br>\n";
	print "          紹介を受けた方がランキングで賞品を獲得されますと、<br>\n";
	print "          紹介していただいた方にも賞品（図書カード 2000円分）を抽選で1名様にプレゼントします。<br>\n";
	print "          (^^)/ 知らないうちに賞品が当たるかも！<br>\n";
	print "<br>\n";
	print "<a href=\"ongprank.htm\" target=\"_blank\">昨年度の当選者</a><br>\n";
	print "<br>\n";
	print "          あなた様は <font color=#3333FF><b>$Oyacnt</b></font>人のオーナーになっています。（当選権利に関係ない人も含まれます。）<br>\n";
	print "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大36名の中で</font>累積BPの多い方」に当たります。（同順の場合は抽選です。）<br>\n";
	print "          今回の締め切り 2005/12/31 発表\は 2006/01/02 です。<br>\n";
	print "<br>\n";
	print "          <a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";

	print "          <br>\n";
	print "          </td>\n";
	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td  bgcolor=#00CC00>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●キャンペーン懸賞のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";

	print "         <table><tr><td>\n";
	##print "		<img src=$PCIMAGFILE/syohinken3.jpg border=0 >\n";
	print "		<img src=$PCIMAGFILE/canpen2.gif border=0 >\n";
	print "		</td><td>\n";
	print "          <font size=2><b>\n";
	print "          キャンペーン懸賞第４弾！<br>\n";
	print "          サービス感謝キャンペーンとしまして、<br>\n";
	print "          現在登録されている方全員を対象として、抽選で３名様に<br>\n";
	print "          全国共通商品券 ５０００円分をプレゼントいたします。<br>\n";
	print "          </b></font>\n";
	#print "          ※ 総 額 ５万円相当の景品を予\定しています。<br>\n";
	print "          ※ 締切 2007/03/31<br>\n";
	print "          ※ 発表\ 2007/04/02<br>\n";
	print "          ※ 当選者へは、HPで発表\およびメールにてご連絡差し上げます<br>\n";
	#print "          ※ キャンペーンは終了しました。<br>\n";
	print "         </td></tr></table>\n";
#	print "          <hr>\n";
#	#print "          <a href=\"kensyo20010831.htm\" target=\"_blank\"><font size=5>前回の抽選結果の発表\</font></a><br>\n";
#	#print "          <font size=2>開設第３弾の抽選結果の発表\ </font><br>\n";
#	print "          <a href=\"kensyo20040531.htm\" target=\"_blank\"><font size=2>開設第７弾の抽選結果の発表\</font></a><br>\n";
#	print "          <a href=\"kensyo20031231.htm\" target=\"_blank\"><font size=2>開設第６弾の抽選結果の発表\</font></a>/\n";
#	print "          <a href=\"kensyo20030731.htm\" target=\"_blank\"><font size=2>開設第５弾の抽選結果の発表\</font></a>/\n";
#	print "          <a href=\"kensyo20030331.htm\" target=\"_blank\"><font size=2>開設第４弾の抽選結果の発表\</font></a><br>\n";
#	print "          <a href=\"kensyo20020630.htm\" target=\"_blank\"><font size=2>開設第３弾の抽選結果の発表\</font></a>/\n";
#	print "          <a href=\"kensyo20011231.htm\" target=\"_blank\"><font size=2>開設第２弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20041130.htm\" target=\"_blank\"><font size=2>第１弾の抽選結果の発表\</font></a>\n";
	print "          <a href=\"kensyo20050331.htm\" target=\"_blank\"><font size=2>第２弾の抽選結果の発表\</font></a>\n";
	print "          <a href=\"kensyo20060331.htm\" target=\"_blank\"><font size=2>第３弾の抽選結果の発表\</font></a>\n";
	print "          <br>\n";
	print "          <font size=2>メールにて、あわせてご連絡させていただきました。<br>\n";
	print "          該当された方は、あわせてご確認いただきますようお願いいたします。</font><br>\n";
#	#print "          <font size=2 color=#0000FF>※いよいよ第６弾、近日開催予\定</font><br>\n";
	print "          <br>\n";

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
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >バーチャルユーザー検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";


		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZTRK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >メールマガジン新規登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZLIST&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_GPRANK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam target=\"_blank\" >期間指定ＲＰランキング検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（期間指定ＲＰランキング検索でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SYOHINHASSOLIST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >賞品発送一覧</a></font></b></font><br>\n";
		print "                <font size=\"2\">（賞品発送一覧でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SPDMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >スピードくじの再送</a></font></b></font><br>\n";
		print "                <font size=\"2\">（スピードくじの再送でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		#print "          <tr> \n";
		#print "            <td> \n";
		#print "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		#print "            </td>\n";
		#print "            <td> \n";
		#print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=BAT_NEWMEMBTRKOK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam target=\"_blank\" >期間指定ＲＰランキング検索</a></font></b></font><br>\n";
		#print "                <font size=\"2\">（期間指定ＲＰランキング検索でーす。） </font></div><br>\n";
		#print "            </td>\n";
		#print "          </tr>\n";

		print "        </table>\n";


	}


##########コンテンツここまで




##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();

	#フッタ表示
	#DSP_FUTTA();





exit;

}

1;
