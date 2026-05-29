#!/usr/local/bin/perl
##########################################
#  デベロッパーツール対象検索と設定表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_DTMEMBKENSAK {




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
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>デベロッパーツール対象検索と設定</TITLE>\n";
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

	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";

	print "</HEAD>\n";
	print "<body bgcolor=\"#CCCCFF\">\n";

	print "<FORM ACTION=\"$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC value=\"next\">\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_DTMEMBKENSAKOK\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	print "<center><img border=0 src=$PCIMAGFILE/devtoolstittle.gif><img border=0 src=$PCIMAGFILE/devtoolstittle2.gif><br></center>\n";

	print "<center>\n";

	print "<table border=0 width =600  >\n";
	print "<tr><td valign=top>\n";
	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif width=64 height=64 >\n";
	print "</td>\n";

	print "<td valign=top>\n";

	print "<table width =600 border=1  bgcolor=#FFFFFF bordercolor=#9999FF  >\n";
	print "<tr><td bgcolor=#FFFFFF>\n";
	print "以下の検索条件を設定して<br><b>「この条件で 検索 する」</b>のボタンを押してください。<br>\n";
	print "</td></tr>\n";
	print "</table >\n";


	print "<table width =600 border=1  bgcolor=#FFFFFF bordercolor=#9999FF >\n";
	print "<br>\n";



	##件名のキーワード
	print "<TR>\n";
	print "<TD bgcolor=#9999FF>\n";
	print "<b><font size=\"3\" color=#FFFFFF>キーワード </font></b>\n";
	print "</TD>\n";
	print "<TD>\n";

	print "	<input type=text size=40 name=\"DMSUBJECT\" \n";

	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
	print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";

	print "	> <font size=2 color=#FF0000><br>※例（メールの配信）特にない場合は、空白で結構\です。また、途中の文字列に含まれる場合でも検索されます。</font><br>\n";

	print "</TD>\n";
	print "</TR>\n";




##条件は、複数指定が可能でなければならない
##よって、チェックボックス形式となる
##すべてにチェックが入っていない場合、もしくは入っている場合は、検索の対象となる
##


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


	#お住まいの地域データチェック
	$r=0;
	print "<TR>\n";
	print "<TD bgcolor=#9999FF>\n";
	print "<b><font size=\"3\" color=#FFFFFF>ジャンル？ </font></b>\n";

	print "<br><center><input type=button value=すべてチェック name=B1  onClick=doDTJANRUChkon()>\n";
	print "<input type=button value=すべてはずす name=B1  onClick=doDTJANRUChkoff()>\n";
	print "<br>\n";
	print "</center>\n";
	print "</TD>\n";
	print "<TD>\n";

	#３列で表示する
	$rcol=0;
	SQL_CHK_6411_DTJANRUIDALLORDERDTJANRUID();
	while($ref = $sth->fetchrow_hashref()) {
		$r++;
        	$SDtjanruID = $ref->{'DTJANRUID'};
        	$SDtjanrunam = $ref->{'DTJANRUNAM'};

		$Ukchk = 'UKDTJANRU'.$r;
		print "                  <input type=\"checkbox\" name=\"$Ukchk\"  >$SDtjanrunam \n";
		$Uklst = 'ULDTJANRU'.$r;
		print "	                 <INPUT TYPE=\"hidden\" NAME=\"$Uklst\" value=\"$SDtjanruID\">\n";

		$rcol++;
		if ( $rcol > 2 ){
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
	print "	function doDTJANRUChkon()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKDTJANRU".$jr.".checked = true;\n";
	}

	print "	}\n";
	print "	function doDTJANRUChkoff()\n";
	print "	{\n";

	$jr=0;
	while(1) {
		$jr++;
		if ($jr > $r  ){
			last;
		}
		print "		document.Form.UKDTJANRU".$jr.".checked = false;\n";
	}
	print "	}\n";

	print "	//-->\n";
	print "	</SCRIPT>\n";



	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";


	print "</table>   \n";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "</center>\n";

	print "<center>\n";

	print "<INPUT TYPE=submit NAME=Add VALUE=\"この条件で 検索 する\" >\n";
	##print "<INPUT TYPE=submit NAME=AEnd VALUE=終了 onClick=doIt('DSP_DTMEMBKENSAKOK','end')>\n";
	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "</center>\n";

	print "              <center>\n";

	print "                        検索しない場合は、このページは、このまま閉じてください。\n";
	print "              </center>\n";


	print "</FORM>\n";


	print "</body>\n";
	print "</HTML>\n";


}
1;

