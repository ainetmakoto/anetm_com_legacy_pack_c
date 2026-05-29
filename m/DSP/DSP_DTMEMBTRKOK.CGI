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
sub DSP_DTMEMBTRKOK {


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_DTDMDATAINS.CGI";
	CHK_DTDMDATAINS();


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

	$PistrDTJANRUID=$DtjanruID;
	SQL_CHK_6411_DTJANRUID();
	if ($intRet eq 0){
		print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Dtjanrunam = $ref->{'DTJANRUNAM'};
	}


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>デベロッパーツール $Dtjanrunam 登録確認完了</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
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
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#F0FDFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";
	#print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	#print "        <tr> \n";

	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆デベロッパーツール $Dtjanrunam 登録が完了いたしました。◆<br>\n";
	print "          </b></font></p>\n";

	print "            <p> \n";

	print "              <center>\n";
	print "<MARQUEE WIDTH=100% BEHAVIOR=alternate >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	#print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  >\n";
	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ></MARQUEE><br>\n";


	#print "                        <input type=\"submit\" name=\"Submitm\" value=\"ユーザールームに戻る\"  onClick=doIt('DSP_ANMMAINMENU','')>\n";

	print "              </center>\n";
	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";
	print "              <center>\n";
	#print "          <p><font size=\"2\" color=#FF0000>不適切、プライバシーの侵害などの理由により、<br>登録された内容は事務局によって告知なしに消去される場合があります。<br>\n";
	#print "          <p><font size=\"2\" color=#FF0000>ご了承ください。<br>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";

	#print "          </form>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "            <br>\n";
	print "      <p><font size=\"2\" color=#000000>Copyright(c)2001 Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

