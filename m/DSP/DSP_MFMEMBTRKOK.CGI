#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBTRKOK {


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MFDMDATAINS.CGI";
	CHK_MFDMDATAINS();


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

	$PistrJANRUID=$JanruID;
	SQL_CHK_6410_JANRUID();
	if ($intRet eq 0){
		print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Janrunam = $ref->{'JANRUNAM'};
	}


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

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "        <p><font size=\"3\"><b>◆ネットコネクション $Janrunam 募集登録が完了いたしました。◆<br>\n";
	print "          </b></font></p>\n";

	print "              <center>\n";
	print "          <p><font size=\"2\" color=#FF0000>不適切、プライバシーの侵害などの理由により、<br>登録された内容は事務局によって告知なしに消去される場合があります。<br>\n";
	print "          <p><font size=\"2\" color=#FF0000>ご了承ください。<br>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";

	#print "          </form>\n";

	print "</FORM>\n";


	#フッタ表示
	DSP_FUTTA();




}
1;

