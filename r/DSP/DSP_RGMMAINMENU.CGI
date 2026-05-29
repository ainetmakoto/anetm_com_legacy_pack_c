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



##ログインしていれば、宛名不明の対応としないようにする
	if ($FMEICnt >0){

		#宛名不明テーブルから削除します。
		SQL_DEL_6066_MEMBID();

	}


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

	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<!-- コンテンツ	 -->\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\">\n";
	$htmlmaindatas .= "        <tr>\n";
	$htmlmaindatas .= "          <td width=\"33%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "                <tr>\n";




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





	$htmlmaindatas .= "                    <td width=\"80\" height=\"100%\">\n";

##20231130	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";
	$htmlmaindatas .= "<a href=\"m2023.php?yID=$sec$mon$mday&SC=dsp_bingoroom&x=$sec&nymd=$XNkyymd&ntim=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";

	$htmlmaindatas .= "<img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";

	$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">$Gamemsg</td>\n";

	#$htmlmaindatas .= "                  <td align=\"left\" valign=\"top\">\n";
	#$htmlmaindatas .= "2162回 不参加。<br>\n";
	#$htmlmaindatas .= "2163回 参加可能。<br>\n";
	#$htmlmaindatas .= "予告マガジン購読設定\n";
	#$htmlmaindatas .= "</td>\n";

	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr height=\"90%\">\n";
	$htmlmaindatas .= "              <td bgcolor=\"#009900\" align=\"center\"><font color=\"#FFFFFF\"><b>七福神のメールでビンゴ！</b></font></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= " \n";
	$htmlmaindatas .= "         <td width=\"67%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "            <tr>\n";
	$htmlmaindatas .= "              <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "                <tr>\n";
	$htmlmaindatas .= "                    <td width=\"1\" height=\"100%\" bgcolor=\"#009900\">\n";
	$htmlmaindatas .= "<a href=\"#\">\n";
	$htmlmaindatas .= "<img src=\"images/tomei.gif\" alt=\"メールでビンゴ！\" width=\"1\" height=\"80\" border=\"0\">\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "                  <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "本七福神のメールでビンゴ！は、オリジナルのカードを作成いただきます。<br />\n";

##20231130	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";
	$htmlmaindatas .= "<a href=\"m2023.php?yID=$sec$mon$mday&SC=dsp_bingoroom&x=$sec&nymd=$XNkyymd&ntim=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";

	$htmlmaindatas .= "<font size=\"4\"><b>ビンゴカードの設定をする</b></font>\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "<hr style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\"  />\n";
	$htmlmaindatas .= "オープンされる番号は、毎回抽選されますが、オープンされる番号を事前に知る事ができます。<br />\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";
	$htmlmaindatas .= "<font size=\"4\"><b>七福神のメールでビンゴ抽選番号予\告 設定をする</b></font>\n";
	$htmlmaindatas .= "</a>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "                </tr>\n";
	$htmlmaindatas .= "              </table></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "            <tr height=\"90%\">\n";
	$htmlmaindatas .= "              <td bgcolor=\"#009900\" align=\"center\"><font color=\"#FFFFFF\"><b>七福神のメールでビンゴ！のポイント！</b></font></td>\n";
	$htmlmaindatas .= "            </tr>\n";
	$htmlmaindatas .= "          </table></td>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= " \n";
	$htmlmaindatas .= " \n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "         </tr>\n";
	$htmlmaindatas .= "      </table>	\n";
	$htmlmaindatas .= "	<br />\n";
	$htmlmaindatas .= "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#009900\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	$htmlmaindatas .= "	  <tr>\n";
	$htmlmaindatas .= "	    <td width=\"50%\" height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "             <table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">入賞されますとプレゼント！</font></strong></span></td>\n";
	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	      <tr>\n";
	$htmlmaindatas .= "	        <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "	          <table width=\"100%\" border=\"0\">\n";
	$htmlmaindatas .= "                   <tr>\n";
	$htmlmaindatas .= "                   <td width=\"68\" height=\"49\"><img src=\"images/tosyoms.gif\" alt=\"ピーターラビットの図書カード\" width=\"68\" height=\"49\" border=\"0\"></td>\n";
	$htmlmaindatas .= "                   <td>上記ゲームを御遊戯（無料）頂いてランキングに入賞されますと、図書券をプレゼントします。スピードくじでもＢＰ獲得可能\です。\n";
	$htmlmaindatas .= "                      \n";
	$htmlmaindatas .= "                    </td>\n";
	$htmlmaindatas .= "                   </tr>\n";
	$htmlmaindatas .= "                  </table>\n";
	$htmlmaindatas .= "	          <a href=\"m.php?SC=dsp_rgmhappyoulist\" target=\"_blank\">過去の当選者一覧。</a>\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "上記ゲームは、ＢＰ（グローバルポイント）という当サイト共通の通貨利用します。ＢＰ（グローバルポイント）は、上記ゲームを御遊戯頂くことで、消費、または獲得頂けます。ＢＰ（グローバルポイント）を貯めてランキング入賞を目指して下さい。\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "	        </tr>\n";
	$htmlmaindatas .= "	     </table>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<br />\n";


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
#	$htmlmaindatas .= "\n";

	$htmlmaindatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">賞品当選情報</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";

	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		#$htmlmaindatas .= "                      <a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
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
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "	    \n";
	$htmlmaindatas .= "	    <td width=\"50%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">ランキング詳細</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "<a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"4\">今月の懸賞対象BPランキングTOP300</font></a>\n";
	$htmlmaindatas .= "<br>\n";
	$htmlmaindatas .= "各時刻 15分,45分で 集計更新される形式です。\n";
	$htmlmaindatas .= "締めである月末は23:59に集計され、下記のランキングで確認できます。<br>\n";
	$htmlmaindatas .= "       <table border=1 width=\"80%\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00FF00 align=\"left\" height=\"10\" >\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><font size=\"2\"color=#FFFFFF>今月獲得ＢＰ</font></td>\n";
	$htmlmaindatas .= "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">$GetMonGp BP </font></a></td>\n";
	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	#$htmlmaindatas .= "          <td width=\"50%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	if ($Nowrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています </b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}




	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>前回集計時順位 と BP</font> </td>\n";

	#$htmlmaindatas .= "          <td width=\"50%\" height=\"5\"><font size=\"2\" color=\"#333333\">1000 位超過</font></td>\n";
	if ($Oldrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">集計しています</font></td>\n";
	}elsif ($Oldrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">1000 位超過でした</font></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><font size=\"2\" color=\"#333333\">$Oldgp BPで $Oldrank 位でした</font></td>\n";
	}



	$htmlmaindatas .= "        </tr>\n";
	$htmlmaindatas .= "        <tr> \n";
	$htmlmaindatas .= "          <td width=\"50%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>前月集計時順位 と BP</font> </td>\n";

	#$htmlmaindatas .= "          <td width=\"50%\" height=\"5\"><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過</font></a></td>\n";
	if ($Zenrank eq -2){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">集計しています</font></a></td>\n";
	}elsif ($Zenrank < 1){
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">1000 位超過でした</font></a></td>\n";
	}else{
		$htmlmaindatas .= "          <td width=\"50%\" ><a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\" color=\"#333333\">$Zengp BPで $Zenrank 位でした</font></a></td>\n";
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


	$htmlmaindatas .= "<a href=\"gprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象BPランキングTOP300</font></a>\n";
	$htmlmaindatas .= "/\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>BP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
	$htmlmaindatas .= "<br />\n";
	$htmlmaindatas .= "<a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"4\">前回のＢＰランキング当選者の発表\</font></a><br>\n";
	$htmlmaindatas .= "ご当選されました方は、こちらより送付先を明記の上「申\請」ボタンを押してください。\n";

	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "              </td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table></td>\n";
	$htmlmaindatas .= "	    </tr>\n";
	$htmlmaindatas .= "	  </table>\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "	<br />\n";
	$htmlmaindatas .= "	<table width=\"100%\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#009900\" style=\"border: #CCCCCC; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\">\n";
	$htmlmaindatas .= "	  <tr>\n";
	$htmlmaindatas .= "	    <td width=\"25%\" height=\"100%\" align=\"left\" valign=\"top\">\n";


	$htmlmaindatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">ゲーム等の結果メール確認</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_USERMAIL&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">当サービスからの過去２日間のメールが確認できます。</a>\n";
	$htmlmaindatas .= "</td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "        </table>\n";
	$htmlmaindatas .= "<br>\n";

	$htmlmaindatas .= "          <table width=\"100%\"  border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">登録情報の変更</font></strong></span></td>\n";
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
	$htmlmaindatas .= "	    <td width=\"75%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"1\" cellpadding=\"5\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td bgcolor=\"#009900\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">お友達のご紹介</font></strong></span></td>\n";
	$htmlmaindatas .= "          </tr>\n";
	$htmlmaindatas .= "          <tr>\n";
	$htmlmaindatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "          紹介を受けた方がランキングで賞品を獲得されますと、\n";
	$htmlmaindatas .= "          紹介していただいた方にも賞品（図書券 2,000円分）を抽選で1名様にプレゼントします。/<a href=\"ongprank.htm\" target=\"_blank\">昨年度の当選者</a><br>\n";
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
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";
	$htmlmaindatas .= "\n";



###管理者でのログインのときは、
	if ($MembID eq "000000000M"){


		$htmlmaindatas .= "        <hr color=#00FF00 size=15>\n";
		$htmlmaindatas .= "        <h3>メールでビンゴ！</h3>\n";
		#$htmlmaindatas .= "        <font color=#FF0000> $Trkymd $Trktim 時点のフレッツアイ申\し込み情報を取得します。</font>\n";

		$htmlmaindatas .= "        <table width=\"60%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#009966\">\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >七福神のメールでビンゴ！ユーザー検索</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";


		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZTRK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >メールマガジン新規登録</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZLIST&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=DSP_GPRANK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam target=\"_blank\" >期間指定ＲＰランキング検索</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（期間指定ＲＰランキング検索でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SYOHINHASSOLIST&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >賞品発送一覧</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（賞品発送一覧でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_SPDMAILHASSIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >スピードくじの再送</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（スピードくじの再送でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

		#$htmlmaindatas .= "          <tr> \n";
		#$htmlmaindatas .= "            <td> \n";
		#$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/newtitle.gif\" width=\"109\" height=\"40\"></div>\n";
		#$htmlmaindatas .= "            </td>\n";
		#$htmlmaindatas .= "            <td> \n";
		#$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCCGINAME_00?SC=BAT_NEWMEMBTRKOK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam target=\"_blank\" >期間指定ＲＰランキング検索</a></font></b></font><br>\n";
		#$htmlmaindatas .= "                <font size=\"2\">（期間指定ＲＰランキング検索でーす。） </font></div><br>\n";
		#$htmlmaindatas .= "            </td>\n";
		#$htmlmaindatas .= "          </tr>\n";

		$htmlmaindatas .= "          <tr> \n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "            <td> \n";
		$htmlmaindatas .= "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=\"$PCCGINAME_00?SC=DSP_ADDADCONTENT&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" >成果報酬 スピードくじ広告の登録・変更・削除</a></font></b></font><br>\n";
		$htmlmaindatas .= "                <font size=\"2\">（広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		$htmlmaindatas .= "            </td>\n";
		$htmlmaindatas .= "          </tr>\n";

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
