#!/usr/local/bin/perl
##########################################
#  ネットコネクション対象検索と設定表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBKENSAKROOM {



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
	#永眠
		$YImagefile='eimin';

	}elsif ($RndmsgID eq 5 ){
	#えさ
		$YImagefile='syokujimati';
	}else{
	#しらふ
		$YImagefile='';
	}


	#このページから自動的にジャンプします。
	#件数は２０件ごと


	##ページ
	$Maxseq24=1;

	#検索条件初期化
	$Sjyoken1='';
	$Sjyoken2='';

	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC VALUE=\"DMSUBJECT\">\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_MFMEMBKENSAKOK\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center><img border=0 src=$PCIMAGFILE/netcon.gif></center>\n";

	print "<center>\n";

	print "あなたが希望するネットコネクションはどんな人？<br>\n";
	print "<font color=#0000FF><b>ネットコネクション募集登録されている方だけが検索の対象となります。</b></font><br>\n";
	print "<font color=#0000FF><b>ご了承ください。</b></font>\n";

	print "</center>\n";

	print "<center>\n";

	print "<table border=1 width =600  bgcolor=#FFFFFF bordercolor=#9966FF  >\n";

	print "<tr>\n";
	print "<td bgcolor=#9966FF width=\"50%\">\n";
	print " <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBKENSAKALL&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><b><font size=\"3\" color=#FFFFFF>●新着順で検索する</font></b></a>\n";
	print "</td>\n";
	print "<td>\n";
	print "<font size=2 >ネットコネクション募集の一覧を新しいものからすべて表\示していきます。<br></font>\n";
	print "</td>\n";
	print "</tr>\n";

	print "<tr>\n";
	print "<td bgcolor=#9966FF width=\"50%\">\n";
	print " <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBKENSAKADRKEN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><b><font size=\"3\" color=#FFFFFF>●地域で検索する</font></b></a>\n";
	print "</td>\n";
	print "<td>\n";
	print "<font size=2 >近くの人っているかな・・・<br></font>\n";
	print "</td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print "<td bgcolor=#9966FF width=\"50%\">\n";
	print " <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBKENSAKNENDAI&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><b><font size=\"3\" color=#FFFFFF>●年齢で検索する</font></b></a>\n";
	print "</td>\n";
	print "<td>\n";
	print "<font size=2 >同じ年代の人って話が合うよね・・・<br></font>\n";
	print "</td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print "<td bgcolor=#9966FF width=\"50%\">\n";
	print " <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBKENSAKKOSEI&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><b><font size=\"3\" color=#FFFFFF>●性格で検索する</font></b></a>\n";
	print "</td>\n";
	print "<td>\n";
	print "<font size=2 >あなたの相性にぴったりの人が見つかるといいな・・・<br></font>\n";
	print "</td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print "<td bgcolor=#9966FF width=\"50%\">\n";
	print " <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBKENSAK&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><b><font size=\"3\" color=#FFFFFF>●複雑な条件で検索する</font></b></a>\n";
	print "</td>\n";
	print "<td>\n";
	print "<font size=2 >いろんなパターンで検索してみる？<br></font>\n";
	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";
	print "<br>\n";
	print "<br>\n";



	print "<table width =600 border=1 bgcolor=#FFFFFF bordercolor=#9966FF  >\n";
	print "<br>\n";
	print "<font size=\"3\" >キーワードで検索してみる？<br></font>\n";
	print "<br>\n";


	##件名のキーワード
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\" color=#FFFFFF>募集件名のキーワード </font></b>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text size=40 name=\"DMSUBJECT\" \n";

	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
	print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";

	print "	> <font size=2 color=#FF0000><br>※例（恋人）キーワードの検索は、必須入力です。また、途中の文字列に含まれる場合でも検索されます。</font><br>\n";

	print "</TD>\n";
	print "</TR>\n";


	print "</table>   \n";

	#print "</td>\n";
	#print "</tr>\n";
	#print "</table>\n";

	print "</center>\n";

	print "<center>\n";

	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ1\" value=\"0\" >";
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ2\" value=\"0\" >";
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ3\" value=\"0\" >";  #性別
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ4\" value=\"0\" >";  #職業
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ5\" value=\"0\" >";  #業種
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ6\" value=\"0\" >";  #年収
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ7\" value=\"0\" >";  #住居
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ8\" value=\"0\" >";  #出身地
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ9\" value=\"0\" >";  #配偶者
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ10\" value=\"0\" >"; #子供
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ11\" value=\"0\" >"; #HTMLメール
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ12\" value=\"0\" >"; #大項目
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ13\" value=\"0\" >"; #お住まいの地域
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ14\" value=\"0\" >"; #年代
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ15\" value=\"0\" >"; #血液型
	print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ16\" value=\"0\" >"; #性格

	print "                  <input type=\"hidden\" name=\"ULSEX\" value=\"0\" checked >\n";

	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"2\"  NAME=\"MAXSEQ\" >\n";

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";

	print "<INPUT TYPE=submit NAME=Add VALUE=\"この条件で 検索 する\" >\n";

	print "</center>\n";
	print "              <center>\n";

	print "                        検索しない場合は、このページは、このまま閉じてください。\n";
	print "              </center>\n";


	print "</FORM>\n";


	#フッタ表示
	DSP_FUTTA();


}
1;

