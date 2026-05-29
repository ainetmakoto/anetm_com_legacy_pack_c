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
sub DSP_MFMEMBKENSAK {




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

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";


	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center><img border=0 src=$PCIMAGFILE/netcon.gif><br></center>\n";

	print "<center>\n";

	print "<center>\n";
	print "以下のネットコネクションを募集している方の検索条件を設定して<br><b>「この条件で 検索 する」</b>のボタンを押してください。<br>\n";
	print "<font color=#0000FF><b>ネットコネクション募集登録されている方だけが検索の対象となります。</b></font><br>\n";
	print "<font color=#0000FF><b>ご了承ください。</b></font>\n";
	print "</center>\n";


	print "<table width =600 border=1  bgcolor=#FFFFFF bordercolor=#9966FF  >\n";
	print "<br>\n";



	##件名のキーワード
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">募集件名のキーワード </font></b>\n";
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




##条件は、複数指定が可能でなければならない
##よって、チェックボックス形式となる
##すべてにチェックが入っていない場合、もしくは入っている場合は、検索の対象となる
##

	#ジャンルデータチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">ジャンルはどんな人？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doJANRUChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doJANRUChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";
	SQL_CHK_6410_JANRUIDALLORDERJANRUID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SJanruID = $ref->{'JANRUID'};
        	$SJanrunam = $ref->{'JANRUNAM'};

		$Ukchk = 'UKJANRU'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SJanrunam <br>\n";
		$Uklst = 'ULJANRU'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SJanruID\">\n";

	}
	print "</TD>\n";
	print "</TR>\n";
	#ジャンルの最大値
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ17\" value=\"$r\" >";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doJANRUChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKJANRU".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doJANRUChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKJANRU".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";

	#性別
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">ターゲットの性別は？</font></b>\n";

	#print "<br><center><input type=button value=すべてチェック name=B1  onClick=doSEXChkon()>\n";
	#print "<input type=button value=すべてはずす name=B1  onClick=doSEXChkoff()>\n";
	print "<br>\n";
	print "</center>\n";

	print "</TD>\n";
	print "<TD>\n";
	#print "<br>\n";
	#print "<font size=2 color=#FF0000>※「気にしない」にチェックして、<br>それ以外にもチェックを入れられますと、<br>そちらが優先されます。</font><br>\n";
	#print "                  <input type=\"checkbox\" name=\"UKSEX0\"  >気にしない <br>\n";
	print "                  <input type=\"radio\" name=\"ULSEX\" value=\"0\" checked >気にしない <br>\n";
	SQL_CHK_6310_SEXIDALLORDERSEXID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SSexID = $ref->{'SEXID'};
        	$SSexnam = $ref->{'SEXNAM'};

		#$Ukchk = 'UKSEX'.$r;
		#print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SSexnam <br>\n";
		#$Uklst = 'ULSEX'.$r;
		#print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SSexID\">\n";


		#$Ukchk = 'UKSEX'.$r;
		print "                  <input type=\"radio\" name=\"ULSEX\" value=\"$SSexID\" >$SSexnam <br>\n";
		#$Uklst = 'ULSEX'.$r;
		#print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SSexID\">\n";


	}
	print "</TD>\n";
	print "</TR>\n";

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
	#print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ12\" value=\"0\" >"; #大項目
	#print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ13\" value=\"0\" >"; #お住まいの地域
	#print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ14\" value=\"0\" >"; #年代
	#print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ15\" value=\"0\" >"; #血液型
	#print "<INPUT TYPE=\"hidden\" NAME=\"MAXSEQ16\" value=\"0\" >"; #性格

	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"20\"  NAME=\"MAXSEQ\" >\n";

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";

#	#性別の最大値
#	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ3\" value=\"$r\" >";
#	print "	<SCRIPT language=JavaScript>\n";
#	print "	<!--\n";
#	print ";\n";
#	print "	function doSEXChkon()\n";
#	print "	{\n";
#
#	$jr=0;
#	while(1) {
#		$jr++;
#		if ($jr > $r  ){
#			last;
#		}
#		print "		document.Form.UKSEX".$jr.".checked = true;\n";
#	}
#
#	print "	}\n";
#	print "	function doSEXChkoff()\n";
#	print "	{\n";
#
#	$jr=0;
#	while(1) {
#		$jr++;
#		if ($jr > $r  ){
#			last;
#		}
#		print "		document.Form.UKSEX".$jr.".checked = false;\n";
#	}
#	print "	}\n";
#
#	print "	//-->\n";
#	print "	</SCRIPT>\n";






###########ここからは、OPT_MFMEMB_KHN

	#お住まいの地域データチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">どこに住んでいる人？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doADRKENChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doADRKENChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";

	#３列で表示する
	$rcol=0;
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};

		$Ukchk = 'UKADRKEN'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SAdrkennam \n";
		$Uklst = 'ULADRKEN'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SAdrkenID\">\n";

		$rcol++;
		if ( $rcol > 4 ){
			$rcol = 0;
			print "<br>\n";
		}

	}
	print "</TD>\n";
	print "</TR>\n";
	#お住まいの地域の最大値
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ13\" value=\"$r\" >";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doADRKENChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKADRKEN".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doADRKENChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKADRKEN".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";




	#年代データチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">年代はどれくらいの人？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doNENDAIChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doNENDAIChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";
	SQL_CHK_6250_NENDAIIDALLORDERNENDAIID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SNendaiID = $ref->{'NENDAIID'};
        	$SNendainam = $ref->{'NENDAINAM'};

		$Ukchk = 'UKNENDAI'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SNendainam <br>\n";
		$Uklst = 'ULNENDAI'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SNendaiID\">\n";

	}
	print "</TD>\n";
	print "</TR>\n";
	#年代の最大値
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ14\" value=\"$r\" >";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doNENDAIChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKNENDAI".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doNENDAIChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKNENDAI".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";





	#血液型データチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">血液型はどんな人？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doBRDChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doBRDChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";
	SQL_CHK_6320_BRDIDALLORDERBRDID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SBrdID = $ref->{'BRDID'};
        	$SBrdnam = $ref->{'BRDNAM'};

		$Ukchk = 'UKBRD'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SBrdnam <br>\n";
		$Uklst = 'ULBRD'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SBrdID\">\n";

	}
	print "</TD>\n";
	print "</TR>\n";
	#血液型の最大値
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ15\" value=\"$r\" >";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doBRDChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKBRD".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doBRDChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKBRD".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";






	#性格データチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9966FF>\n";
	print "<b><font size=\"2\">性格はどんな人？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doKOSEIChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doKOSEIChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";
	SQL_CHK_6260_KOSEIIDALLORDERKOSEIID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SKoseiID = $ref->{'KOSEIID'};
        	$SKoseinam = $ref->{'KOSEINAM'};

		$Ukchk = 'UKKOSEI'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SKoseinam <br>\n";
		$Uklst = 'ULKOSEI'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SKoseiID\">\n";

	}
	print "</TD>\n";
	print "</TR>\n";
	#性格の最大値
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ16\" value=\"$r\" >";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doKOSEIChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKKOSEI".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doKOSEIChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKKOSEI".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";




	print "</table>   \n";


	print "</center>\n";

	print "<center>\n";

	print "<INPUT TYPE=submit NAME=Add VALUE=\"この条件で 検索 する\" onClick=doIt('DSP_MFMEMBKENSAKOK','next')>\n";
	##print "<INPUT TYPE=submit NAME=AEnd VALUE=終了 onClick=doIt('DSP_MFMEMBKENSAKOK','end')>\n";
	print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "</center>\n";

	print "              <center>\n";

	print "                        検索しない場合は、このページは、このまま閉じてください。\n";
	print "              </center>\n";

	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

