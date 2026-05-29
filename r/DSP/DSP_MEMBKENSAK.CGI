#!/usr/local/bin/perl
##########################################
#  リクエステムユーザー検索表示  2000.09.14
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBKENSAK {

	##ページ
	$Maxseq4=1;

	#検索条件初期化
	$Sjyoken1='00000000';
	$Sjyoken2='00000000';



#	$rr=8;
#
#	#乱数
#	$RndmsgID = int(rand $rr);
#	if ($RndmsgID eq 0 ){
#	#わらう
#		$YImagefile='warau';
#	}elsif ($RndmsgID eq 1 ){
#	#ごきげんななめ
#		$YImagefile='karuibyoki';
#	}elsif ($RndmsgID eq 2 ){
#	#超ごきげんななめ
#		$YImagefile='omoibyoki';
#	}elsif ($RndmsgID eq 3 ){
#	#ショック
#		$YImagefile='syock';
#	}elsif ($RndmsgID eq 4 ){
#	#永眠
#		$YImagefile='eimin';
#
#	}elsif ($RndmsgID eq 5 ){
#	#えさ
#		$YImagefile='syokujimati';
#	}else{
#	#しらふ
#		$YImagefile='';
#	}


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<title>メールでビンゴユーザーの問い合わせを対応する</title>\n";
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
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_MEMBKENSAKOK\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table border=0 width =600  >\n";
	print "<tr><td valign=top>\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif width=109 height=109 >\n";
	print "</td>\n";

	print "<td valign=top>\n";

	print "<table width =450 border=0 >\n";
	print "<tr><td>\n";
	print "以下の検索条件を設定して検索のボタンを押してください。<br>\n";
	print "<br><font size=2 color=#FF0000>かならず、いずれかの入力をお願いします。（そうしないと全件検索となります）</font>\n";
	print "<br><font size=2 color=#FF0000>パターンマッチング検索です。含まれる文字（途中文字も含む）に該当するものが検索されます。</font>\n";
	print "</td></tr>\n";
	print "</table >\n";


	print "<table width =450 border=0 >\n";
	print "<br>\n";
	print "<HR SIZE = 10>\n";


	#メールアドレスのキーワード
	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\">メールアドレスのキーワード </font></b><font size=\"2\">：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text size=40 name=\"EMAIL\" > <font size=2 color=#FF0000>※例（$PCEMAIL_R100）特にない場合は、空白で結構\です。</font><br>\n";
	print "</TD>\n";
	print "</TR>\n";


	#ハンドル名のキーワード
	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\">ハンドル名のキーワード </font></b><font size=\"2\">：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text size=40 name=\"HNAME\" > <font size=2 color=#FF0000>※例（まこりん）特にない場合は、空白で結構\です。</font><br>\n";
	print "</TD>\n";
	print "</TR>\n";


#	#最大取得件数のデータチェック
#	print "<TR>\n";
#	print "<TD>\n";
#	print "<b><font size=\"2\">何件ごとに出しますか？</font></b><font size=\"2\">：</font>\n";
#	print "</TD>\n";
#	print "<TD>\n";
#	print "	<input type=text name=MAXSEQ value=0><br>\n";
#	print " <font size=2 color=#FF0000>※未入力または、ゼロ「0」をセットする制限なしになります。\n";
#	print "</TD>\n";
#	print "</TR>\n";
	print "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"MAXSEQ\" >\n";

	print "</table>   \n";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "<p align=center>\n";

	#print "                  <input type=\"submit\" name=\"Submit3\" value=\"検索\">\n";
	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ4 value=$Maxseq4 >";

	print "<INPUT TYPE=\"submit\" NAME=Add VALUE=検索 onClick=doIt('DSP_MEMBKENSAKOK','next')>\n";
	print "<INPUT TYPE=\"submit\" NAME=AEnd VALUE=終了 onClick=doIt('DSP_MEMBKENSAKOK','end')>\n";
	print "</p>\n";

	print "</FORM>\n";


	print "</body>\n";
	print "</HTML>\n";


}
1;

