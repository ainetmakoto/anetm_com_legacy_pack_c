#!/usr/local/bin/perl
##########################################
#  リクエステムユーザー検索表示  2000.09.14
#	仮登録状態の方へのメール配信
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_GPRANK {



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


	#いつから
	if (sub_p16strlength($SDaynam) eq 0){

		$SDaynam=$Trkymd;
	}

	#いつまで
	if (sub_p16strlength($EDaynam) eq 0){

		$EDaynam=$Trkymd;

	}

	#何位まで
	if (sub_p16strlength($Maxseq) eq 0){

		$Maxseq=100;

	}

	#ソート順
	if (sub_p16strlength($RankID) eq 0){

		#とっぷから
		$RankID=$PCRANKID_00;

	}


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<title>期間指定ＧＰランキング</title>\n";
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
	print "<INPUT TYPE=hidden NAME=SC value=\"\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table border=0 width =600  >\n";
	print "<tr><td valign=top>\n";
	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif width=109 height=109 >\n";
	print "</td>\n";

	print "<td valign=top>\n";

	print "<table width =450 border=0 >\n";
	print "<tr><td>\n";
	print "以下の検索条件を設定して開始のボタンを押してください。<br>\n";
	print "</td></tr>\n";
	print "</table >\n";


	print "<table width =450 border=0 >\n";
	print "<br>\n";
	print "<HR SIZE = 10>\n";

	print "<TR>\n";
	print "<TD>\n";
	print "いつからですか？西暦年月日で指定してください。<br>\n";
	print "</TD>\n";
	print "</TR>\n";

	#
	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\"></font></b><font size=\"2\">いつ から ですか？：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text  name=\"SDAYNAM\" value = \"$SDaynam\" size=20  maxlength=8  >から <font size=2 color=#FF0000>※例 20000801  半角数字８桁でお願いします。</font><br>\n";
	print "</TD>\n";
	print "</TR>\n";

	print "<TR>\n";
	print "<TD>\n";
	print "いつまでですか？西暦年月日で指定してください。<br>\n";
	print "</TD>\n";
	print "</TR>\n";

	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\"></font></b><font size=\"2\">いつ まで ですか？：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text  name=\"EDAYNAM\" value = \"$EDaynam\" size=20  maxlength=8  >まで <font size=2 color=#FF0000>※例 20000831  半角数字８桁でお願いします。</font><br>\n";
	print "</TD>\n";
	print "</TR>\n";

	print "</table>   \n";


	print "<HR SIZE = 10>\n";




	print "<table width =450 border=0 >\n";
	print "<br>\n";
	print "<HR SIZE = 10>\n";


	#
	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\"></font></b><font size=\"2\">何位まで？：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<input type=text  name=\"MAXSEQ\" value = \"$Maxseq\" size=20  maxlength=8  > <font size=2 color=#FF0000>※例 50  半角数字でお願いします。</font><br>\n";
	print "</TD>\n";
	print "</TR>\n";


	print "<TR>\n";
	print "<TD>\n";
	print "<b><font size=\"2\"></font></b><font size=\"2\">ソ\ート順：</font>\n";
	print "</TD>\n";
	print "<TD>\n";
	print "	<select name=RANKID size=1 >\n";
	#print "        		<option value='all'>指定なし</option>\n";
	SQL_CHK_6470_RANKIDALL();
	while($ref = $sth->fetchrow_hashref()) {
        	$SRankID = $ref->{'RANKID'};
        	$SRanknam = $ref->{'RANKNAM'};

		if ($SRankID eq $RankID){
			print "        		<option value=$SRankID  selected>$SRanknam</option>\n";
		}else{
			print "        		<option value=$SRankID>$SRanknam</option>\n";
		}
	}
	print "      	</select><br>\n";
	print "</TD>\n";
	print "</TR>\n";

	print "</table>   \n";


	print "<HR SIZE = 10>\n";


	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "<p align=center>\n";


	print "<INPUT TYPE=\"button\" NAME=Add VALUE=開始 onClick=doIt('DSP_GPRANKOKCHK','start')>\n";
	print "<INPUT TYPE=\"button\" NAME=AEnd VALUE=終了 onClick=doIt('DSP_GPRANKOKCHK','end')>\n";


	print "</p>\n";

	print "</FORM>\n";


	print "</body>\n";
	print "</HTML>\n";


}
1;

