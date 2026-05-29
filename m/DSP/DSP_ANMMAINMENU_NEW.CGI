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
sub DSP_ANMMAINMENU_NEW {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();
	$PistrEMAIL=$Email;

	$rr=8;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		$YImagefile='warau';
	}elsif ($RndmsgID eq 1 ){
	#ごきげんななめ
		$YImagefile='karuibyoki';
	}elsif ($RndmsgID eq 2 ){
	#超ごきげんななめ
		$YImagefile='omoibyoki';
	}elsif ($RndmsgID eq 3 ){
	#ショック
		$YImagefile='syock';
	}elsif ($RndmsgID eq 4 ){
	#ショック
		$YImagefile='sinka';
	}else{
	#しらふ
		$YImagefile='';
	}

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



	GET_ANMINFOMSG();





	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();

	#ヘッダ表示
	##DSP_HEAD2();





##########コンテンツここから




	#メッセージの一覧を取得
	$PistrMEMBID=$MembID;
	SQL_CHK_6150_MSGIDALL();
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

		#print "        <tr> \n";
		#print "          <td  bgcolor=#FFFFFF>\n";

		#print "<br>\n";
		print "      <script language=JavaScript>\n";
		print "<!--\n";
		print "myLine = 9;                               // 乱数の数\n";
		print "myMes = new Array(                        // 画像の設定\n";
		print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/saiseinerua2.gif border=0 aligin=left >\"\n";
		print ");\n";
		print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
		print "document.write(myMes[myRnd]);             // タグを表示する\n";
		print "//-->\n";
		print "</script>\n";

		print "「$THname $TVMsgnam」\n";
		print "<br clear=all>\n";

		#print "          </td>\n";
		#print "        </tr> \n";

	}

	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#9966FF align=\"center\" height=\"10\" width=\"100%\">\n";



	if ($FMEICnt >0){

		#print "<br>\n";
		#print "<a href=\"$PCSSL_70/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >\n";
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
		print "          <td  bgcolor=#FF0000 > \n";
		print "\n";
		print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKNGSCLS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=#FFFFFF><b>バーチャルコネクションでは、[VCON MAIL]「バーチャルコネクション 会報誌」<br>\n";
		print "を受け取って頂く事によりメールアドレスの確認をしております。<br>\n";
		print "あなた様宛の[VCON NEWS]が不達になっております　「 $FMEICnt 回目」<br>\n";
		print "<br>\n";
		print "３回不達となった時点で自動退会となり、今まで貯めて頂いた<br>\n";
		print "ＧＰ、現在行っている懸賞の当選の権利等すべて抹消されます。<br>\n";
		print "（当選されて、発送準備中でも発送されません）ので、<br>\n";
		print "○登録情報の変更　よりメールアドレスの確認／変更<br>\n";
		print "をお願いします。<br>\n";
		print "<br>\n";
		print "<font size=3>警告の状態はココをクリックする事によって解除されます。</font></b></font></a><br>\n";
		print "\n";
		print "<br>\n";
		print "          </td>\n";
		print "        </tr>\n";

	}


	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){

		print "        <tr> \n";
		print "          <td  bgcolor=#FF0000>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●ＧＰをもっとアップ！するには？</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";

		print "        <tr>\n";
		print "          <td  bgcolor=#FF0000 > \n";

		print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
		print "<font size=\"2\" color=#FFFFFF><b>獲得できるＧＰを１０倍にアップできます！<br>\n";
		print "アップするためには、こちらから簡単に行えます！<br>\n";
		print "ＧＰをアップする登録へはこちらからです。<br>\n";
		print "</font></b></a><br>\n";
		print "          </td>\n";
		print "        </tr>\n";

	}
       	

	print "       </table>\n";





	print "\n";
	print "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\">\n";
	print "        <tr>\n";
	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\">\n";
	print "                <table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                  <tr>\n";
	##print "                    <td width=\"40\" height=\"100%\"><img src=\"images/sodate3pk.gif\" alt=\"育てゲームすぅぱぁ\" width=\"40\" height=\"40\"></td>\n";

	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCSSL_S960/$PCCGINAME_10?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/sodate3pk.gif\" alt=\"育てゲームすぅぱぁ\" width=\"40\" height=\"40\" border=\"0\" >\n";
	print "</a>\n";
	print "</td>\n";

	print "                    <td align=\"left\" valign=\"top\">各種ゲームを有利にするツクル君のアイテムを入手できる。</td>\n";
	print "                  </tr>\n";
	print "                </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">育てゲームすぅぱぁ</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！\" width=\"40\" height=\"40\"></td>\n";




##めくりっこ２！

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_PGM3510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "めくりっこは、行われていません。<br>";
		##DSP_INPUTERRMSG();

		$PgmID="";
		$Gamemsg ="開催されていません。";

	}else{
	#ビンゴが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$PgmID = $ref->{'PGMID'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$StageID = $ref->{'STAGEID'};
	       	$QuizID = $ref->{'QUIZID'};


		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_PGM3530_PGMIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
	
			$Gamemsg ="$PgmID 回開催中！";

		}else{
		#レースが行われていた。
			$ref = $sth->fetchrow_hashref();
	
		       	$Winkoma = $ref->{'WINKOMA'};
		       	$Quizcnt = $ref->{'QUIZCNT'};
		       	$Trkymd = $ref->{'TRKYMD'};
		       	$Trktim = $ref->{'TRKTIM'};

			if ($Winkoma >0){
				#$InputErrMsg1 = "本日のチャレンジは終了いたしました。次回までお待ちください。";
				#DSP_INPUTERRMSG();

				$Gamemsg ="$Trkymd $Trktim 挑戦！";

			}else{

				$Gamemsg ="$PgmID 回開催中！";

			}

		}

	}


	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCSSL_S260/$PCCGINAME_04?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";
	
	print "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">めくりっこ２</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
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
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">メールでビンゴ！</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/kakekkopk.gif\" alt=\"かけっこ！\" width=\"40\" height=\"40\"></td>\n";

	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GYANROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/kakekkopk.gif\" alt=\"かけっこ！\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">１着を当てるゲーム！単純なだけに、読みきれば勝利確実！</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">かけっこ！</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          </tr>\n";
	print "        <tr>\n";
	print "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/panelpk.gif\" alt=\"パネラー\" width=\"40\" height=\"40\"></td>\n";



##パネラー！

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_JGM3510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "めくりっこは、行われていません。<br>";
		##DSP_INPUTERRMSG();

		$PgmID="";
		$Gamemsg ="開催されていません。";

	}else{
	#ビンゴが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$PgmID = $ref->{'PGMID'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$StageID = $ref->{'STAGEID'};
	       	$QuizID = $ref->{'QUIZID'};


		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_JGM3530_PGMIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
	
			$Gamemsg ="$PgmID 回開催中！";

		}else{
		#レースが行われていた。
			$ref = $sth->fetchrow_hashref();
	
		       	$Winkoma = $ref->{'WINKOMA'};
		       	$Quizcnt = $ref->{'QUIZCNT'};
		       	$Trkymd = $ref->{'TRKYMD'};
		       	$Trktim = $ref->{'TRKTIM'};

			if ($Winkoma >0){
				#$InputErrMsg1 = "本日のチャレンジは終了いたしました。次回までお待ちください。";
				#DSP_INPUTERRMSG();

				$Gamemsg ="$Trkymd $Trktim 挑戦！";

			}else{

				$Gamemsg ="$PgmID 回開催中！";

			}

		}

	}
	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCSSL_S660/$PCCGINAME_07?yID=$sec$mon$mday&SC=DSP_JGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/panelpk.gif\" alt=\"パネラー\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">パネラー</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/yonaosipk.gif\" alt=\"世直し旅\" width=\"40\" height=\"40\"></td>\n";



##世直し旅！

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_YGM3510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "めくりっこは、行われていません。<br>";
		##DSP_INPUTERRMSG();

		$PgmID="";
		$Gamemsg ="開催されていません。";

	}else{
	#ビンゴが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$PgmID = $ref->{'PGMID'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$StageID = $ref->{'STAGEID'};
	       	$QuizID = $ref->{'QUIZID'};


		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_YGM3530_PGMIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
	
			$Gamemsg ="$PgmID 回開催中！";

		}else{
		#レースが行われていた。
			$ref = $sth->fetchrow_hashref();
	
		       	$Winkoma = $ref->{'WINKOMA'};
		       	$Quizcnt = $ref->{'QUIZCNT'};
		       	$Trkymd = $ref->{'TRKYMD'};
		       	$Trktim = $ref->{'TRKTIM'};

			if ($Winkoma >0){
				#$InputErrMsg1 = "本日のチャレンジは終了いたしました。次回までお待ちください。";
				#DSP_INPUTERRMSG();

				$Gamemsg ="$Trkymd $Trktim 挑戦！";

			}else{

				$Gamemsg ="$PgmID 回開催中！";

			}

		}

	}
	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCSSL_S760/$PCCGINAME_08?yID=$sec$mon$mday&SC=DSP_YGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/yonaosipk.gif\" alt=\"世直し旅\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">世直し旅</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！すぅぱぁ\" width=\"40\" height=\"40\"></td>\n";





##めくりっこ！すぅぱぁ

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_PG33510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "めくりっこは、行われていません。<br>";
		##DSP_INPUTERRMSG();

		$PgmID="";
		$Gamemsg ="開催されていません。";

	}else{
	#ビンゴが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$PgmID = $ref->{'PGMID'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$StageID = $ref->{'STAGEID'};
	       	$QuizID = $ref->{'QUIZID'};


		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_PG33530_PGMIDMEMBID();
		if ($intRet eq 0){
		#レースは、行われていない
	
			$Gamemsg ="$PgmID 回開催中！";

		}else{
		#レースが行われていた。
			$ref = $sth->fetchrow_hashref();
	
		       	$Winkoma = $ref->{'WINKOMA'};
		       	$Quizcnt = $ref->{'QUIZCNT'};
		       	$Trkymd = $ref->{'TRKYMD'};
		       	$Trktim = $ref->{'TRKTIM'};

			if ($Winkoma >0){
				#$InputErrMsg1 = "本日のチャレンジは終了いたしました。次回までお待ちください。";
				#DSP_INPUTERRMSG();

				$Gamemsg ="$Trkymd $Trktim 挑戦！";

			}else{

				$Gamemsg ="$PgmID 回開催中！";

			}

		}

	}

	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCSSL_S460/$PCCGINAME_11?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！すぅぱぁ\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">めくりっこ２すぅぱぁ</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "            <tr>\n";
	print "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "                <tr>\n";
	##print "                  <td width=\"40\" height=\"100%\"><img src=\"images/quizpk.gif\" alt=\"カルトクイズ\" width=\"40\" height=\"40\"></td>\n";

	print "                    <td width=\"40\" height=\"100%\">\n";
	print "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_WEBSELKEN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	print "<img src=\"images/quizpk.gif\" alt=\"カルトクイズ\" width=\"40\" height=\"40\" border=\"0\">\n";
	print "</a>\n";
	print "</td>\n";

	print "                  <td align=\"left\" valign=\"top\">様々なジャンルからの選択形式のクイズを毎日１問。</td>\n";
	print "                </tr>\n";
	print "              </table></td>\n";
	print "            </tr>\n";
	print "            <tr>\n";
	print "              <td bgcolor=\"#9966FF\"><font color=\"#FFFFFF\">カルトクイズ</font></td>\n";
	print "            </tr>\n";
	print "          </table></td>\n";
	print "          </tr>\n";
	print "      </table>	\n";
	print "	<br>\n";
	print "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#9966FF\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	print "	  <tr>\n";
	print "	    <td width=\"33%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "	      <tr>\n";
	print "	        <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong>入賞されますとプレゼント！</strong></span></td>\n";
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
	print "	    <td width=\"33%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "          <tr>\n";
	print "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong>ゲームでＧＰを獲得してねっ！</strong></span></td>\n";
	print "          </tr>\n";
	print "          <tr>\n";
	print "            <td height=\"100%\" align=\"left\" valign=\"top\">上記ゲームは、ＧＰ（グローバルポイント）という当サイト共通の通貨利用します。ＧＰ（グローバルポイント）は、上記ゲームを御遊戯頂くことで、消費、または獲得頂けます。ＧＰ（グローバルポイント）を貯めてランキング入賞を目指して下さい。</td>\n";
	print "          </tr>\n";
	print "        </table></td>\n";
	print "	    <td width=\"34%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	print "          <tr>\n";
	print "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong>姉妹サイトもよろしくっ！</strong></span></td>\n";
	print "          </tr>\n";
	print "          <tr>\n";
	print "            <td height=\"100%\" align=\"left\" valign=\"top\">七福神のメールでビンゴ！<br>\n";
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

	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#9966FF align=\"center\" height=\"10\" width=\"100%\">\n";









##保持しているコイン
	print "        <tr> \n";
	print "          <td  bgcolor=#9966FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●現在保持しているコイン（$now 現在）</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";

	$Kigengirestr="<font color=\"#FF0000\">期限切れ</font>";
	$Kigenaristr="<font color=\"#0000FF\">有効</font>";

	$PistrMEMBID=$MembID;
	SQL_CHK_6052_MEMBID();
	$sthrr=$sth;
	$Hojicoinsu=0;
	if ($intRet eq 0){
		print "保持しているコインはありません。<br>\n";
	}else{
	#レースが行われていた。
		while($ref = $sthrr->fetchrow_hashref()) {

		       	$GetcoinID = $ref->{'GETCOINID'};
		       	$Getcoinzanmax = $ref->{'GETCOINZANMAX'};
		       	$Getcoinzannow = $ref->{'GETCOINZANNOW'};

			if ($PCCOINID_1000 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号４こまでチャンス";
			}
			if ($PCCOINID_1001 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号５こまでチャンス";
			}
			if ($PCCOINID_1002 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号６こまでチャンス";
			}
			if ($PCCOINID_1003 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号７こまでチャンス";
			}
			if ($PCCOINID_1004 eq $GetcoinID){
				$Coinname="ビンゴ配当２倍チャンス";
			}
			if ($PCCOINID_2000 eq $GetcoinID){
				$Coinname="かけっこ配当２倍チャンス";
			}
			if ($PCCOINID_2001 eq $GetcoinID){
				$Coinname="かけっこ２着でもボーナスチャンス";
			}
			if ($PCCOINID_2002 eq $GetcoinID){
				$Coinname="かけっこビリでもボーナスチャンス";
			}
			if ($PCCOINID_3000 eq $GetcoinID){
				$Coinname="めくりっこ２！配当２倍チャンス（すぅぱぁも含む）";
			}
			if ($PCCOINID_3001 eq $GetcoinID){
				$Coinname="めくりっこ２！パーフェクトチャンス！（すぅぱぁも含む）（勝利後、盤面がすべて黒こまになります）";
			}
			if ($PCCOINID_4000 eq $GetcoinID){
				$Coinname="クイズ配当２倍チャンス";
			}
			if ($PCCOINID_5000 eq $GetcoinID){
				$Coinname="パネラー配当２倍チャンス";
			}
			if ($PCCOINID_6000 eq $GetcoinID){
				$Coinname="世直し旅配当２倍チャンス";
			}

			if ($Getcoinzannow > 0){
				$Hojicoinsu++;
				print "$Coinname $Kigenaristr あと $Getcoinzannow 日\n";
			}else{
				print "$Coinname $Kigengirestr\n";
			}
			print "<br>\n";

		}

	}

	print "<br>\n";



	print "          </td>\n";
	print "        </tr>\n";
























	print "        <tr> \n";
	print "          <td  bgcolor=#9966FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●ツクル君のメールでビンゴ！のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";

	#print "<br>\n";
	print "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">\n";
	print "<font color=#9966FF>予\告通知メールでは、抽選番号を予\告してツクル君のメールでビンゴ！のチャンスを拡大するサービスです。<br>\n";
	print "この機能\を利用すると、毎日、次回行われるツクル君のメールでビンゴの抽選番号が、予\告としてを知ることができます。<br>\n";
	print "ビンゴ抽選番号の予\告を知るには、ここをクリック！<br>\n";
	print "スピードくじもついてチャンス大幅拡大！</font></a><br>\n";

	print "<br>\n";



	print "          </td>\n";
	print "        </tr>\n";


	print "        <tr> \n";
	print "          <td  bgcolor=#9966FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●ＧＰランキングのお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";


	print "        <a href=\"#\" onClick=\"openWin('$PCSSL_S560/$PCCGINAME_06?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><img src=\"$PCIMAGFILE/yosei".$YImagefile."a2.gif\" width=\"32\" height=\"32\" border=0></a>\n";

	print "<a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"4\">今月の懸賞対象GPランキングTOP300</font></a><br>\n";
	#print "ランキングの表\示形式が変わりました。<br>\n";
	#print "高負荷に伴いまして、各時刻 15分,45分で 集計更新される形式となりました。（30分ごと）<br>\n";
	print "各時刻 15分,45分で 集計更新される形式です。順位で1000位を超える方は、「1000位超過」と表\示します。<br>\n";
	print "締めである月末は23:59に集計され、下記のランキングで確認できます。<br>\n";
	print "<a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象GPランキングTOP300</font></a><br>\n";
	##print "※2004/02/01より開始します。<br>\n";


	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		#print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPRNKCOV&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\と交換は、ここ</font></a><br>\n";
		#print "                      <a href=\"gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		#print "                      <a href=\"gprank20011101.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		print "                      <a href=\"gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		print "メールにて、あわせてご連絡させていただきました。<br>\n";
		print "該当された方は、あわせてご確認いただきますようお願いいたします。<br>\n";
	}




	#print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP100</font></a>/\n";
	print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>/\n";
	#print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPWRSRANK&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングワースト100</font></a>/\n";
	#print "                      <a href=\"$PCCGINAME_00?SC=DSP_GPWRSRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングワースト1000</font></a><br>\n";

	#print "          <br>\n";
	#print "          <br>\n";



	print "       <table border=1 width=\"80%\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#9999FF align=\"left\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9966FF><font size=\"2\"color=#FFFFFF>今月獲得ＧＰ</font></td>\n";
	print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp GP </font></a></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9966FF><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	if ($Nowrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています</b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}

	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>前回集計時順位 と GP</font> </td>\n";

	if ($Oldrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">集計しています</font></td>\n";
	}elsif ($Oldrank < 1){
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">$Oldgp GPで<br> $Oldrank 位でした</font></td>\n";
	}

	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>前月集計時順位 と GP</font> </td>\n";

	if ($Zenrank eq -2){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">集計しています</font></a></td>\n";
	}elsif ($Zenrank < 1){
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></a></td>\n";
	}else{
		print "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">$Zengp GPで<br> $Zenrank 位でした</font></a></td>\n";
	}

	print "        </tr>\n";



	print "      </table>\n";






	print "          </td>\n";
	print "        </tr>\n";



	print "        <tr> \n";
	print "          <td  bgcolor=#9966FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●お友達紹介のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td >\n";
	#print "          ★「オーナープレゼント」を開始しました。2002/10 からスタートしています。<br>\n";
	#print "          （今回は 10月 11月 12月 から抽選します。）<br>\n";
	print "          紹介を受けた方がランキングで賞品を獲得されますと、<br>\n";
	print "          紹介していただいた方にも賞品（図書券 2000円分）を抽選で1名様にプレゼントします。<br>\n";
	print "          (^^)/ 知らないうちに賞品が当たるかも！<br>\n";
	print "<br>\n";
	print "<a href=\"ongprank.htm\" target=\"_blank\">昨年度の当選者</a><br>\n";
	print "<br>\n";
	print "          あなた様は <font color=#3333FF><b>$Oyacnt</b></font>人のオーナーになっています。（当選権利に関係ない人も含まれます。）<br>\n";
	print "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大60名の中で</font>累積GPの多い方」に当たります。（同順の場合は抽選です。）<br>\n";
	print "          今回の締め切り 2005/12/31 発表\は 2006/01/02 です。<br>\n";
	print "<br>\n";
	print "          <a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";

	print "          <br>\n";
	print "          </td>\n";
	print "        </tr>\n";






	print "        <tr> \n";
	print "          <td  bgcolor=#9966FF>\n";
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
	print "          キャンペーン懸賞第１０弾！<br>\n";
	print "          サービス拡大キャンペーンとしまして、<br>\n";
	print "          現在登録されている方全員を対象として、抽選で５名様に<br>\n";
	print "          全国共通商品券 ５０００円分をプレゼントいたします。<br>\n";
	print "          </b></font>\n";
	#print "          ※ 総 額 ５万円相当の景品を予\定しています。<br>\n";
	print "          ※ 締切 2005/12/31<br>\n";
	print "          ※ 発表\ 2006/01/02<br>\n";
	print "          ※ 当選者へは、HPで発表\およびメールにてご連絡差し上げます<br>\n";
	#print "          ※ キャンペーンは終了しました。<br>\n";
	print "         </td></tr></table>\n";
	print "          <hr>\n";
	#print "          <a href=\"kensyo20010831.htm\" target=\"_blank\"><font size=5>前回の抽選結果の発表\</font></a><br>\n";
	#print "          <font size=2>開設第３弾の抽選結果の発表\ </font><br>\n";
	print "          <a href=\"kensyo20050228.htm\" target=\"_blank\"><font size=2>開設第９弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20040930.htm\" target=\"_blank\"><font size=2>開設第８弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20040531.htm\" target=\"_blank\"><font size=2>開設第７弾の抽選結果の発表\</font></a><br>\n";
	print "          <a href=\"kensyo20031231.htm\" target=\"_blank\"><font size=2>開設第６弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20030731.htm\" target=\"_blank\"><font size=2>開設第５弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20030331.htm\" target=\"_blank\"><font size=2>開設第４弾の抽選結果の発表\</font></a><br>\n";
	print "          <a href=\"kensyo20020630.htm\" target=\"_blank\"><font size=2>開設第３弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20011231.htm\" target=\"_blank\"><font size=2>開設第２弾の抽選結果の発表\</font></a>/\n";
	print "          <a href=\"kensyo20010831.htm\" target=\"_blank\"><font size=2>開設第１弾の抽選結果の発表\</font></a>\n";
	print "          <br>\n";
	print "          <font size=2>メールにて、あわせてご連絡させていただきました。<br>\n";
	print "          該当された方は、あわせてご確認いただきますようお願いいたします。</font><br>\n";
	#print "          <font size=2 color=#0000FF>※いよいよ第６弾、近日開催予\定</font><br>\n";
	print "          <br>\n";

	print "          </td>\n";
	print "        </tr>\n";





	print "       </table>\n";


##########コンテンツここまで








###管理者でのログインのときは、
	if ($MembID eq "000000000M"){


		print "        <hr color=#00FF00 size=15>\n";
		print "        <h3>バーチャルコネクション</h3>\n";
		#print "        <font color=#FF0000> $Trkymd $Trktim 時点のフレッツアイ申\し込み情報を取得します。</font>\n";

		print "        <table width=\"60%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >バーチャルユーザー検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";


		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZTRK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >メールマガジン新規登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZLIST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >一斉メール配信</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールアドレス、ハンドル名の一斉メール配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_ADDADCONTENT&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >成果報酬 スピードくじ広告の登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_CLKMGZMSGTRK&CLKMGZID=10&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >VCONクリック広告の登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（クリック広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_CLKMGZMSGTRK&CLKMGZID=20&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >七福神クリック広告の登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（クリック広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_GPRANK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >期間指定ＧＰランキング検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（期間指定ＧＰランキング検索でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SPDMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >スピードくじの再送</a></font></b></font><br>\n";
		print "                <font size=\"2\">（スピードくじの再送でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_DTMEMBTRK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">デベロッパーツールの登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（デベロッパーキットのソ\ース登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MEMBMAKWEBTEST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">ツクル君のカルトクイズ新規登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（ツクル君のカルトクイズ新規登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		#print "          <tr> \n";
		#print "            <td> \n";
		#print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		#print "            </td>\n";
		#print "            <td> \n";
		#print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=BAT_NEWMEMBTRKOK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">ツクル君のカルトクイズ新規登録</a></font></b></font><br>\n";
		#print "                <font size=\"2\">（ツクル君のカルトクイズ新規登録でーす。） </font></div><br>\n";
		#print "            </td>\n";
		#print "          </tr>\n";

		print "        </table>\n";


	}











##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();

	#フッタ表示
	#DSP_FUTTA();








exit;

}

1;



sub GET_ANMINFOMSG {



	$INOMSGAdcontID=1;
	$INOMSGVmail="";


	$PistrADCONTID=$INOMSGAdcontID;
	SQL_CHK_6196_ADCONTID();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$INOMSGVmail .= "\n";
		}

	       	$INOMSGMelmagx = $ref->{'MELMAGX'};
		$INOMSGVmail .= "$INOMSGMelmagx";

	}

	#$PistrTAGSTR = $INOMSGVmail;
	#COV_TAGSTR();
	#$INOMSGVmail=$PistrTAGSTR;

	$INOMSGMelmagx=$INOMSGVmail;

	$INOMSGZMelmagx=$INOMSGMelmagx;






	#$Vtextwork1='ツクル君のスピードくじ！付きＰＲ';
	#$Vtextwork2='━━━━━【特選記事】━━━━━';

	#$Vtext =~ s/$Vtextwork1/$Vtextwork2/ig;
	#$TMelmagx=$Vtext;

	$TINOMSGMelmagx=$INOMSGMelmagx;

	$PistrTAGSTR = $TINOMSGMelmagx;
	COV_TAGSTR();
	$TINOMSGMelmagx=$PistrTAGSTR;
	$WStrMelmagx=$TINOMSGMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=length($WStrMelmagx);



	while(1) {
		$Kseq++;
		$SStr=substr($WStrMelmagx,$Spoint,1);
		$SStr2=substr($WStrMelmagx,$Spoint,7);
		$SLength=length($SStr);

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
				if ($SStr eq ' ' or $SStr3 eq '　' or $SStr2 eq '<br />'){
					last;
				}

				$WStrMelmagx1.= $SStr;

			}

			#$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank> $WStrMelmagx1 </a>";
			$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank onMouseMove=\"status=$INOMSGAdcontID\">$WStrMelmagx1</a>";

			#$WStrMelmagx1.= $SStr;

		}else{

			$WStrMelmagx1=$SStr;

		}

		$WStrMelmagx2 .= $WStrMelmagx1;
	
	}	


	$TINOMSGMelmagx=$WStrMelmagx2;



	$Infomsgtagpc= "$TINOMSGMelmagx <br />";







}

1;




