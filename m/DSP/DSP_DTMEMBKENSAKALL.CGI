#!/usr/local/bin/perl
##########################################
#  デベロッパーツール対象検索と設定表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_DTMEMBKENSAKALL {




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
	print "</HEAD>\n";
	print "<body>\n";

	print "<FORM ACTION=\"$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC VALUE =\"next\" >\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE =\"DSP_DTMEMBKENSAKOK\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	#print "<table border=0 width =600  >\n";
	#print "<tr><td valign=top>\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif width=109 height=109 >\n";
	#print "</td>\n";

	#print "<td valign=top>\n";

	#print "<table width =450 border=0 >\n";
	#print "<tr><td bgcolor=#FFFFFF>\n";
	print "しばらくお待ちください。<br>\n";
	#print "<hr>\n";
	#print "</td></tr>\n";
	#print "</table >\n";


	#print "<table width =450 border=1 >\n";
	#print "<br>\n";
	#print "<HR SIZE = 10>\n";



	##件名のキーワード

	print "<INPUT TYPE=\"hidden\" NAME=\"DMSUBJECT\" value=\"\" >";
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

	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"20\"  NAME=\"MAXSEQ\" >\n";

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";

##条件は、複数指定が可能でなければならない
##よって、チェックボックス形式となる
##すべてにチェックが入っていない場合、もしくは入っている場合は、検索の対象となる
##






	#print "</table>   \n";

	#print "</td>\n";
	#print "</tr>\n";
	#print "</table>\n";

	print "<center>\n";

	#print "<INPUT TYPE=submit NAME=Add VALUE=\"この条件で 検索 する\" onClick=doIt('DSP_DTMEMBKENSAKOK','next')>\n";

#検索システムを使わないときは、JavaScriptで、ＧＯ！


	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "	document.Form.submit();\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	##print "<INPUT TYPE=submit NAME=AEnd VALUE=終了 onClick=doIt('DSP_DTMEMBKENSAKOK','end')>\n";
	print "</center>\n";

	print "</FORM>\n";


	print "</body>\n";
	print "</HTML>\n";


}
1;

