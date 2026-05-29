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
sub DSP_ANMMAINMENU {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();
	$PistrEMAIL=$Email;
       	$AdrkenID = $ref->{'ADRKENID'};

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


	require "$PCMOJPATH/DSP/CHK_TENKI.CGI";
	CHK_TENKI();


	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();

	#ヘッダ表示
	##DSP_HEAD2();





##ログインしていれば、宛名不明の対応としないようにする
	if ($FMEICnt >0){

		#宛名不明テーブルから削除します。
		SQL_DEL_6066_MEMBID();

	}

	$RColormod = ' bgcolor=#9966FF ';
	$RColormodSub = '#9966FF';

	$htmlmaindatas .= "		<script language=JavaScript>\n";
	$htmlmaindatas .= "<!--\n";
	$htmlmaindatas .= "function tdSel(obj,bc){ \n";
	$htmlmaindatas .= "	if (!obj.contains(event.fromElement)){ \n";
	$htmlmaindatas .= "		obj.style.cursor = 'default'; \n";
	##$htmlmaindatas .= "		obj.bgColor =  \"#99FFFF\"; \n";
	$htmlmaindatas .= "		obj.bgColor =  \"#FF9900\"; \n";
	$htmlmaindatas .= "	} \n";
	#$htmlmaindatas .= "	document.Form.MAXSEQ8.value = obj.ID;\n";
	$htmlmaindatas .= "}\n";
	$htmlmaindatas .= "function tdUnsel(obj,bc){ \n";
	$htmlmaindatas .= "	if (!obj.contains(event.toElement)){ \n";
	$htmlmaindatas .= "		obj.style.cursor = 'default'; \n";
	$htmlmaindatas .= "		obj.bgColor = bc; \n";
	$htmlmaindatas .= "	}\n";
	$htmlmaindatas .= "}\n";

	$htmlmaindatas .= "function tdUnsel2(obj,cc){ \n";
	$htmlmaindatas .= "	if (!obj.contains(event.toElement)){ \n";
	$htmlmaindatas .= "		bb = new String(cc);\n";
	$htmlmaindatas .= "		obj.style.cursor = 'default'; \n";
	$htmlmaindatas .= "		obj.bgColor = \"#\" + bb ; \n";
	#$htmlmaindatas .= "		obj.bgColor = \"#CCCCCC\"; \n";
	$htmlmaindatas .= "	}\n";
	$htmlmaindatas .= "}\n";
	$htmlmaindatas .= "//-->\n";
	$htmlmaindatas .= "</script>\n";

###緊急のお知らせ
#
#	$htmlmaindatas .= "             <table width=\"100%\"   border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#FF0000\">\n";
#	$htmlmaindatas .= "	      <tr>\n";
#	$htmlmaindatas .= "	        <td bgcolor=\"#FF0000\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">緊急のお知らせ</font></strong></span></td>\n";
#	$htmlmaindatas .= "	        </tr>\n";
#	$htmlmaindatas .= "	      <tr>\n";
#	$htmlmaindatas .= "	        <td height=\"100%\" align=\"left\" valign=\"top\">\n";
#	$htmlmaindatas .= "	          \n";
#	$htmlmaindatas .= "緊急のお知らせはありません	         \n";
#	$htmlmaindatas .= "	        </tr>\n";
#	$htmlmaindatas .= "	     </table>\n";



###緊急のお知らせ

if ($Email eq 'k-maeda@mqb.biglobe.ne.jp' and $Trkymd<'20090208'){

	$htmlmaindatas .= "             <table width=\"100%\"   border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#FF0000\">\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td bgcolor=\"#FF0000\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">緊急のお知らせ</font></strong></span></td>\n";
	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "	          \n";
	$htmlmaindatas .= "この表\示は、前田様 のみ表\示されております内容であります。<br /><br />\n";
	$htmlmaindatas .= "お問い合わせのお返事は、\n";
	$htmlmaindatas .= "１月２２日（火曜日）19:51 よりメールにて都度差し上げておりますが、\n";
	$htmlmaindatas .= "お受け取りになられていないとの事でしたので、こちらより臨時措置としまして、ご案内を差し上げております。<br />\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "サーバからはメール配送は正常に完了しておりました事を確認させて頂きました。<br />\n";
	##$htmlmaindatas .= "まだお客様のお手元にメールが届いていないようでございましたら、\n";
	$htmlmaindatas .= "考えられる原因としましては、\n";
	$htmlmaindatas .= "お客様がいつもご確認されている受信フォルダに存在していない場合、\n";
	$htmlmaindatas .= "迷惑メールフォルダに存在しているか、\n";
	$htmlmaindatas .= "またはアンチウィルスによって、スパムと判断されている場合があります。<br />\n";
	$htmlmaindatas .= "この場合は、お客様側の設定をご確認されてください。<br />\n";
	$htmlmaindatas .= "そのほかで考えられる原因としましては、\n";
	$htmlmaindatas .= "メールの遅延の問題が想定されます。<br />\n";
	$htmlmaindatas .= "その場合は、お使いのプロバイダ様へご確認頂ければ幸いです。<br />\n";
	$htmlmaindatas .= "また、本ユーザールームからも過去２日間のメールを受信できる状態とさせて頂いております。<br />\n";
	$htmlmaindatas .= "「ゲーム等の結果メール確認」または、ユーザールーム左メニュー「メール」よりご確認をなされてください。<br />\n";
	$htmlmaindatas .= "2009.02.05 12:40<br />\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "Feb  6 05:05:23 sv qmail: 1233864323.233685 starting delivery 177255777: msg 173168<br />\n";
	$htmlmaindatas .= "”【予\告 第 2489 回】ツクル君のメールでビンゴ！ 2009/02/05(木) 号 ”も正常配送されておりました。<br />\n";
	$htmlmaindatas .= "本日も、正常に弊社サーバよりメール配送はされております事確認させて頂きました。<br />\n";
	$htmlmaindatas .= "お客様の「ゲーム等の結果メール確認」からも確認が出来ました。<br />\n";
	$htmlmaindatas .= "今回のお客様の現象は、弊社側の問題ではなく、お客様側の環境によるものか、プロバイダ様の環境によるものが考えられます。<br />\n";
	$htmlmaindatas .= "よくある事例ですが、迷惑メールフォルダに存在していたり、アンチウィルスソ\フトによって、スパムと判断されている場合です。<br />\n";
	$htmlmaindatas .= "これは、今まで受信フォルダで受け取れていたメールが突然受信フォルダで受信できなくなり、確認してみると迷惑メールフォルダに存在したといったもの等です。<br />\n";
	$htmlmaindatas .= "ただし、お客様の環境の設定でアンチウィルスソ\フトやメールソ\フト等で、スパムメールを自動的に削除されている場合は、すでに削除されている可能\性もございます。<br />\n";
	$htmlmaindatas .= "今一度、ご確認のほどよろしくお願い申\し上げます。<br />\n";


	$htmlmaindatas .= "2009.02.06 6:53<br />\n";

	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	     </table>\n";

}

	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<!-- コンテンツ	 -->\n";
	$htmlmaindatas .= "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\">\n";
	$htmlmaindatas .= "        <tr>\n";
	$htmlmaindatas .= "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "                <table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                  <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";
	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCSSL_S960/$PCCGINAME_10?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/sodate3pk.gif\" alt=\"育てゲームすぅぱぁ\" width=\"40\" height=\"40\" border=\"0\" >\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                    <td align=\"left\" valign=\"top\">各種ゲームを有利にするツクル君のアイテムを入手できる。</td>\n";
	$htmlmaindatas .= "                  </tr>\n";
	$htmlmaindatas .= "                </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw1.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCSSL_S960/$PCCGINAME_10?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>育てゲームすぅぱぁ</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";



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


	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCSSL_S260/$PCCGINAME_04?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">2065 回開催中！</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw4.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCSSL_S260/$PCCGINAME_04?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>めくりっこ２</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";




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




	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">$Gamemsg\n";
	##$htmlmaindatas .= "<br />\n";
	##$htmlmaindatas .= "予\告マガジン購読設定\n";

	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=\"#6633FF\">予\告マガジン購読設定</font></a>\n";

	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw2.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>メールでビンゴ！</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";
	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GYANROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/kakekkopk.gif\" alt=\"かけっこ！\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">１着を当てるゲーム！単純なだけに、読みきれば勝利確実！</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw3.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GYANROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>かけっこ！</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          </tr>\n";


	$htmlmaindatas .= "        <tr>\n";
	$htmlmaindatas .= "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";




##パネラー！

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_JGM3510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "パネラーは、行われていません。<br>";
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

	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCSSL_S660/$PCCGINAME_07?yID=$sec$mon$mday&SC=DSP_JGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/panelpk.gif\" alt=\"パネラー\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw7.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCSSL_S660/$PCCGINAME_07?yID=$sec$mon$mday&SC=DSP_JGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>パネラー</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";



##世直し旅！

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_YGM3510_PGMIDDESC1();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "世直し旅は、行われていません。<br>";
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


	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCSSL_S760/$PCCGINAME_08?yID=$sec$mon$mday&SC=DSP_YGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/yonaosipk.gif\" alt=\"世直し旅\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw8.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCSSL_S760/$PCCGINAME_08?yID=$sec$mon$mday&SC=DSP_YGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>世直し旅</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";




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



	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCSSL_S460/$PCCGINAME_11?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/mekuripk.gif\" alt=\"めくりっこ２！すぅぱぁ\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw5.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCSSL_S460/$PCCGINAME_11?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>めくりっこ２すぅぱぁ</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          <td width=\"25%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" style=\"empty-cells:show\"  bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"40\" height=\"100%\">\n";
	$htmlmaindatas .= "<a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_WEBSELKEN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" >\n";
	$htmlmaindatas .= "<img src=\"images/quizpk.gif\" alt=\"カルトクイズ\" width=\"40\" height=\"40\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">様々なジャンルからの選択形式のクイズを毎日１問。</td>\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\'  $RColormod>\n";
	$htmlmaindatas .= "              <td ><a href=\"gprankvw6.htm\" target=\"_blank\"><img src=\"images/yajirusi.gif\" border=\"0\"></a><a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_WEBSELKEN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font color=\"#FFFFFF\"><b>カルトクイズ</b></font></a></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "      </table>	\n";
	$htmlmaindatas .= "	</FORM>\n";
	#$htmlmaindatas .= "	<br />\n";
	$htmlmaindatas .= "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#9966FF\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	$htmlmaindatas .= "	  <tr>\n";
	$htmlmaindatas .= "	    <td width=\"50%\" height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "             <table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">入賞されますとプレゼント！</font></strong></span></td>\n";
	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "	          <table width=\"100%\" border=\"0\">\n";
	$htmlmaindatas .= "                   <tr>\n";
	$htmlmaindatas .= "                   <td width=\"68\" height=\"49\"><img src=\"images/tosyoms.gif\" alt=\"ピーターラビットの図書カード\" width=\"68\" height=\"49\" border=\"0\"></td>\n";
	$htmlmaindatas .= "                   <td>上記ゲームを御遊戯（無料）頂いてランキングに入賞されますと、図書券をプレゼントします。スピードくじでもＧＰ獲得可能\です。<br />\n";
	$htmlmaindatas .= "	          <a href=\"m.php?SC=dsp_rgmhappyoulist\" target=\"_blank\"><font size=\"4\">過去の当選者一覧</font></a>\n";
	$htmlmaindatas .= "                      \n";
	$htmlmaindatas .= "                    </td>\n";
	$htmlmaindatas .= "                   </tr>\n";
	$htmlmaindatas .= "                  </table>\n";
	#$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "上記ゲームは、ＧＰ（グローバルポイント）という当サイト共通の通貨利用します。ＧＰ（グローバルポイント）は、上記ゲームを御遊戯頂くことで、消費、または獲得頂けます。ＧＰ（グローバルポイント）を貯めてランキング入賞を目指して下さい。\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	     </table>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<br />\n";


	$htmlmaindatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">賞品当選情報</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";

	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		#$htmlmaindatas .= "                      <a href=\"gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		#$htmlmaindatas .= "          メールにて、あわせてご連絡させていただきました。<br>\n";
		#$htmlmaindatas .= "          該当された方は、あわせてご確認いただきますようお願いいたします。<br>\n";
		$htmlmaindatas .= "ご当選された方は、\n";
		$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBSYOHIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"3\" color=\"#009900\"><b><u>賞品当選情報</u></b></font></a>\n";
		$htmlmaindatas .= "より、賞品の発送先のご住所、および当選のコメントを添えて、事務局までご申\請をお願い致します。<br /><br />※個人情報の取り扱いをより堅固に行うため、メールで住所等をお尋ねさせて頂く運用を廃止させて頂きました。ご協力をお願い致します。<br>\n";
	}

	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";

	#$htmlmaindatas .= "<br />\n";


	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "	    \n";
	$htmlmaindatas .= "	    <td width=\"50%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\"  height=\"100%\" border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">ランキング詳細</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "        <a href=\"#\" onClick=\"openWin('$PCSSL_S960/$PCCGINAME_10?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU2&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><img src=\"./images/yoseisinkaa2.gif\" width=\"32\" height=\"32\" border=0></a>\n";
	$htmlmaindatas .= "<a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"4\">今月の懸賞対象GPランキングTOP300</font></a>\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "各時刻 15分,45分で 集計更新される形式です。\n";
	$htmlmaindatas .= "締めである月末は23:59に集計され、下記のランキングで確認できます。<br>\n";
	$htmlmaindatas .= "       <table border=1 width=\"95%\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#9999FF align=\"left\" height=\"10\" >\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\"  bgcolor=#9966FF><font size=\"2\"color=#FFFFFF>今月獲得ＧＰ</font></td>\n";
	$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp GP </font></a></td>\n";
	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\"  bgcolor=#9966FF><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";
	if ($Nowrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています </b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}


	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\"  bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>前回集計時順位 と GP</font> </td>\n";
	if ($Oldrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">集計しています</font></td>\n";
	}elsif ($Oldrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">1000 位超過でした</font></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">$Oldgp GPで $Oldrank 位でした</font></td>\n";
	}


	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\"  bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>前月順位 と GP</font> </td>\n";
	if ($Zenrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">集計しています</font></a></td>\n";
	}elsif ($Zenrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></a></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">$Zengp GPで $Zenrank 位でした</font></a></td>\n";
	}


	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "      </table>\n";
	$htmlmaindatas .= "<br clear=all>\n";
	#$htmlmaindatas .= "<br />\n";
	#$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "※順位で1000位を超える方は、「1000位超過」と表\示します。\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "<br />\n";

	$htmlmaindatas .= "<a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象GPランキングTOP300</font></a>\n";
	$htmlmaindatas .= "/\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "<a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
	$htmlmaindatas .= "ご当選されました方は、<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBSYOHIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">こちらより送付先を明記の上「申\請」ボタンを押して下さい</a>。\n";

	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "              </td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";
	#$htmlmaindatas .= "<br />\n";
	#$htmlmaindatas .= "※順位で1000位を超える方は、「1000位超過」と表\示します。\n";



	$htmlmaindatas .= "	    </td></tr>\n";
	$htmlmaindatas .= "	  </table>\n";
	$htmlmaindatas .= "\n";



	$htmlmaindatas .= "	<br />\n";
	$htmlmaindatas .= "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#9966FF\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	$htmlmaindatas .= "	  <tr>\n";
	$htmlmaindatas .= "	    <td width=\"25%\" height=\"100%\" align=\"left\" valign=\"top\">\n";

	$htmlmaindatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">ゲーム等の結果メール確認</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_USERMAIL&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">当サービスからの過去２日間のメールが確認できます。</a>\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";

	$htmlmaindatas .= "	<br />\n";

	$htmlmaindatas .= "	    <table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">登録情報の変更</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">メールアドレスのご変更</a><br />\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">賞品発送先情報の変更</a><br />\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">その他の変更</a><br />\n";
	$htmlmaindatas .= "          <br />\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">退会</a><br />\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "	    <td width=\"75%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">お友達のご紹介</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "          紹介を受けた方がランキングで賞品を獲得されますと、\n";
	$htmlmaindatas .= "          紹介していただいた方にも賞品（図書券 2000円分）を抽選で1名様にプレゼントします。/<a href=\"ongprank.htm\" target=\"_blank\">昨年度の当選者</a><br>\n";
	$htmlmaindatas .= "          (^^)/ 知らないうちに賞品が当たるかも！\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "          あなた様は <font color=#3333FF><b>".$Oyacnt."</b></font>人のオーナーになっています。（当選権利に関係ない人も含まれます。）\n";
	$htmlmaindatas .= "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大60名の中で</font>累積GPの多い方」に当たります。（同順の場合は抽選です。）\n";
	$htmlmaindatas .= "          今回の締め切り $year/12/31 発表\は ".($year+1)."/01/02 です。<br>\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "          <a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table></td>\n";
	$htmlmaindatas .= "	    </tr>\n";
	$htmlmaindatas .= "	  </table>	\n";
	$htmlmaindatas .= "	<br />\n";
	$htmlmaindatas .= "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#9966FF\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	$htmlmaindatas .= "	  <tr>\n";
	$htmlmaindatas .= "	    <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">獲得コイン一覧</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	###$htmlmaindatas .= "獲得しているコインはありません<br />\n";



	$Kigengirestr="<font color=\"#CCCCCC\">期限切れ</font>";
	$Kigenaristr="<font color=\"#0000FF\">有効</font>";

	$PistrMEMBID=$MembID;
	SQL_CHK_6052_MEMBID();
	$sthrr=$sth;
	$Hojicoinsu=0;
	if ($intRet eq 0){
		$htmlmaindatas .= "保持しているコインはありません。<br>\n";
	}else{
	#レースが行われていた。
		while($ref = $sthrr->fetchrow_hashref()) {

		       	$GetcoinID = $ref->{'GETCOINID'};
		       	$Getcoinzanmax = $ref->{'GETCOINZANMAX'};
		       	$Getcoinzannow = $ref->{'GETCOINZANNOW'};

			if ($PCCOINID_1000 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号４こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_1001 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号５こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_1002 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号６こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_1003 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号７こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_1004 eq $GetcoinID){
				$Coinname="ビンゴ配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_1005 eq $GetcoinID){
				$Coinname="ビンゴ配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_1006 eq $GetcoinID){
				$Coinname="ビンゴ配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_1007 eq $GetcoinID){
				$Coinname="ビンゴ配当５０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_1008 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号１２こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_1009 eq $GetcoinID){
				$Coinname="ビンゴ抽選番号１５こまでチャンス";
				$Getcointani ="日";
			}
			if ($PCCOINID_2000 eq $GetcoinID){
				$Coinname="かけっこ配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2001 eq $GetcoinID){
				$Coinname="かけっこ２着でもボーナスチャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2002 eq $GetcoinID){
				$Coinname="かけっこビリでもボーナスチャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2003 eq $GetcoinID){
				$Coinname="かけっこ配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2004 eq $GetcoinID){
				$Coinname="かけっこ配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2005 eq $GetcoinID){
				$Coinname="かけっこ配当５０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_2006 eq $GetcoinID){
				$Coinname="かけっこ配当１００倍チャンス";
				$Getcointani ="回";
			}

			if ($PCCOINID_3000 eq $GetcoinID){
				$Coinname="めくりっこ２！配当２倍チャンス（すぅぱぁも含む）";
				$Getcointani ="回";
			}
			if ($PCCOINID_3001 eq $GetcoinID){
				$Coinname="めくりっこ２！パーフェクトチャンス！（すぅぱぁも含む）（勝利後、盤面がすべて黒こまになります）";
				$Getcointani ="回";
			}
			if ($PCCOINID_3002 eq $GetcoinID){
				$Coinname="めくりっこ２！配当５倍チャンス（すぅぱぁも含む）";
				$Getcointani ="回";
			}
			if ($PCCOINID_3003 eq $GetcoinID){
				$Coinname="めくりっこ２！配当１０倍チャンス（すぅぱぁも含む）";
				$Getcointani ="回";
			}
			if ($PCCOINID_3004 eq $GetcoinID){
				$Coinname="めくりっこ２！配当５０倍チャンス（すぅぱぁも含む）";
				$Getcointani ="回";
			}
			if ($PCCOINID_4000 eq $GetcoinID){
				$Coinname="クイズ配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_4001 eq $GetcoinID){
				$Coinname="クイズ配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_4002 eq $GetcoinID){
				$Coinname="クイズ配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_4003 eq $GetcoinID){
				$Coinname="クイズ配当５０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_5000 eq $GetcoinID){
				$Coinname="パネラー配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_5001 eq $GetcoinID){
				$Coinname="パネラー配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_5002 eq $GetcoinID){
				$Coinname="パネラー配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_5003 eq $GetcoinID){
				$Coinname="パネラー配当５０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_6000 eq $GetcoinID){
				$Coinname="世直し旅配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_6001 eq $GetcoinID){
				$Coinname="世直し旅配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_6002 eq $GetcoinID){
				$Coinname="世直し旅配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_6003 eq $GetcoinID){
				$Coinname="世直し旅配当５０倍チャンス";
				$Getcointani ="回";
			}

			if ($PCCOINID_7000 eq $GetcoinID){
				$Coinname="ビンゴバトラー配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_7001 eq $GetcoinID){
				$Coinname="ビンゴバトラー配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_7002 eq $GetcoinID){
				$Coinname="ビンゴバトラー配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_7003 eq $GetcoinID){
				$Coinname="ビンゴバトラー配当５０倍チャンス";
				$Getcointani ="回";
			}

			if ($PCCOINID_8000 eq $GetcoinID){
				$Coinname="ピース名鑑配当２倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_8001 eq $GetcoinID){
				$Coinname="ピース名鑑配当５倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_8002 eq $GetcoinID){
				$Coinname="ピース名鑑配当１０倍チャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_8003 eq $GetcoinID){
				$Coinname="ピース名鑑配当５０倍チャンス";
				$Getcointani ="回";
			}

			if ($PCCOINID_9000 eq $GetcoinID){
				$Coinname="有効期限を３日プラスチャンス";
				$Getcointani ="回";
			}
			if ($PCCOINID_9001 eq $GetcoinID){
				$Coinname="有効期限を１５日プラスチャンス";
				$Getcointani ="回";
			}

			if ($Getcoinzannow > 0){
				$Hojicoinsu++;
				$htmlmaindatas .= "$Coinname $Kigenaristr あと $Getcoinzannow $Getcointani\n";
			}else{
				$htmlmaindatas .= "<font color=\"#CCCCCC\">$Coinname</font> $Kigengirestr\n";
			}
			$htmlmaindatas .= "<br>\n";

		}

	}

	$htmlmaindatas .= "        <table>\n";
	$htmlmaindatas .= "         <tr>\n";
	$htmlmaindatas .= "          <td>\n";
	$htmlmaindatas .= "           <img src=\"images/tsucoinsm.gif\" border=\"0\"><br />\n";
	$htmlmaindatas .= "          </td>\n";
	$htmlmaindatas .= "          <td>\n";

	$htmlmaindatas .= "<br>\n";
#	$htmlmaindatas .= "※コインは、最大で３日間有効です。それ以上獲得なされても有効日数は増えません。<br>\n";
#	$htmlmaindatas .= "※初期段階は（獲得当日＋１日）有効です。<br>\n";

	$htmlmaindatas .= "<font color=#FF0000>【注意】</font><br>\n";
	$htmlmaindatas .= "コインの有効期限の考え方が変わります。一部のコインは、有効日数から有効回数へ変更となります。(2007/05/09→)<br>\n";
	##$htmlmaindatas .= "2007/05/10から、有効期限の数値が有効回数に置き換わります。予\めご了承ください。<br>\n";
	$htmlmaindatas .= "※有効回数による制限のコインは、最大で有効使用５回まで貯留することが出来ます。それ以上獲得なされても有効回数は増えません。<br>\n";
	$htmlmaindatas .= "※有効日数による制限のコインは、最大で５日間有効です。それ以上獲得なされても有効日数は増えません。<br>\n";
	$htmlmaindatas .= "※最大の有効回数の制限値、有効日数の制限値を引き上げるコインもございます。この場合は<font color=#FF0000>一時的に</font>有効使用回数、または有効日数が増加します。<br>\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "コインについて→ <a href=\"coin.htm\" target=\"_blank\">http://www.anetm.com/m/coin.htm</a> <br>\n";

	$htmlmaindatas .= "          </td>\n";
	$htmlmaindatas .= "         </tr>\n";
	$htmlmaindatas .= "        </table>\n";


	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "             </td>\n";
	$htmlmaindatas .= "	    </tr>\n";
	$htmlmaindatas .= "	  </table>	\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";






###管理者でのログインのときは、
	if ($MembID eq "000000000M"){


		$htmlmaindatas .= "        <hr color=#00FF00 size=15>\n";
		$htmlmaindatas .= "        <h3>バーチャルコネクション</h3>\n";
		#$htmlmaindatas .= "        <font color=#FF0000> $Trkymd $Trktim 時点のフレッツアイ申\し込み情報を取得します。</font>\n";

		$htmlmaindatas .= "        <table width=\"60%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >バーチャルユーザー検索</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";


		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZTRK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >メールマガジン新規登録</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZLIST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >一斉メール配信</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールアドレス、ハンドル名の一斉メール配信でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_ADDADCONTENT&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >成果報酬 スピードくじ広告の登録・変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_CLKMGZMSGTRK&CLKMGZID=10&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >VCONクリック広告の登録・変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（クリック広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_CLKMGZMSGTRK&CLKMGZID=20&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >七福神クリック広告の登録・変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（クリック広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_GPRANK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >期間指定ＧＰランキング検索</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（期間指定ＧＰランキング検索でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SPDMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >スピードくじの再送</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（スピードくじの再送でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_DTMEMBTRK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">デベロッパーツールの登録・変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（デベロッパーキットのソ\ース登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SYOHINHASSOLIST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >賞品発送一覧</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（賞品発送一覧でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_MEMBMAKWEBTEST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">ツクル君のカルトクイズ新規登録</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（ツクル君のカルトクイズ新規登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		#$htmlmaindatas .= "          <tr> \n";
		#$htmlmaindatas .= "            <td> \n";
		#$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		#$htmlmaindatas .= "            </td>\n";
		#$htmlmaindatas .= "            <td> \n";
		#$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=BAT_NEWMEMBTRKOK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">ツクル君のカルトクイズ新規登録</a></font></b></font><br>\n";
		#$htmlmaindatas .= "                <font size=\"2\">（ツクル君のカルトクイズ新規登録でーす。） </font></div><br>\n";
		#$htmlmaindatas .= "            </td>\n";
		#$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "        </table>\n";


	}




	print $htmlmaindatas;

##########コンテンツここまで


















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




