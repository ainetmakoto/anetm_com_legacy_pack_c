#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_CLKMGZMSGTRK {

	if (length($Strymd) eq 0){

		#今回の問題がある場合は、デフォルトで表示する
		$PistrCLKMGZID=$ClkmgzID;
		$PistrMGZSEQ=1;
		SQL_CHK_6662_CLKMGZIDMGZSEQDESC();
		$ref = $sth->fetchrow_hashref();
	       	$Strymd = $ref->{'STRYMD'};
	       	$Endymd = $ref->{'ENDYMD'};

	}


	#前回のメールマガジンの内容初期化
	$ZMelmagx='';

	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジンメッセージ登録ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"Ｒｅｑつきのお得な情報をもらって商品が貰えます。登録するとゲームやあなただけの懸賞情報も届きますよ！\">\n";
	print "<meta name=\"keywords\" content=\"無料,オプトイン,オプトインメール,懸賞,プレゼント,ゲーム,アイモード,i-mode,Ｒｅｑ,お得,ランキング,ただ,\">\n";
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
	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form2>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_CLKMGZMSGTRK\">\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$ClkmgzID\"  NAME=\"CLKMGZID\" >\n";

	print "掲載開始日<input type=text name=STRYMD  size=16 VALUE = ".'"'.$Strymd.'"'."><br>\n";

	print "<INPUT TYPE=submit NAME=Add VALUE=検索 >　　\n";

	print "</FORM>\n";

	print "<hr>\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";


	print "<INPUT TYPE=hidden VALUE =\"$ClkmgzID\"  NAME=\"CLKMGZID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジンメッセージ情報登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        </blockquote>\n";


	if ($ClkmgzID eq '10'){
		$Clkmgznam ='VCON系';
	}elsif ($ClkmgzID eq '20'){
		$Clkmgznam ='七福神系';
	}else{
		$Clkmgznam ='対象外！！無効です！';

	}
	print "        <font size=3 color=#FF0000><b>$Clkmgznam</b></font><br>\n";


	print "        <hr>\n";
	print "        <blockquote> \n";
	print "掲載開始日<input type=text name=STRYMD  size=16 VALUE = ".'"'.$Strymd.'"'."><br>\n";
	print "掲載終了日<input type=text name=ENDYMD  size=16 VALUE = ".'"'.$Endymd.'"'."><br>\n";

#1:へっだ
#2:記事中
#3:フッタ

	print "<h1>ヘッダ部</h1>\n";


	#デフォルトは前回の内容をセットする


	#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=1;
	$PistrSTRYMD=$Strymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMD();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}

	#$PistrTAGSTR = $Vmail;
	#COV_TAGSTR();
	#$Vmail=$PistrTAGSTR;

	$Melmagx=$Vmail;

	$ZMelmagx=$Melmagx;


	print " <textarea name=\"MELMAGX1\" cols=\"71\" rows=\"10\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print " <font size=\"2\"><font size=\"2\" color=#FF0000>一行（７１文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";


	print "<h1>記事中</h1>\n";


	#デフォルトは前回の内容をセットする


	#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=2;
	$PistrSTRYMD=$Strymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMD();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}

	#$PistrTAGSTR = $Vmail;
	#COV_TAGSTR();
	#$Vmail=$PistrTAGSTR;

	$Melmagx=$Vmail;

	$ZMelmagx=$Melmagx;


	print " <textarea name=\"MELMAGX2\" cols=\"71\" rows=\"10\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print " <font size=\"2\"><font size=\"2\" color=#FF0000>一行（７１文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";

	print "<h1>フッタ部</h1>\n";


	#デフォルトは前回の内容をセットする


	#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=3;
	$PistrSTRYMD=$Strymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMD();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}

	#$PistrTAGSTR = $Vmail;
	#COV_TAGSTR();
	#$Vmail=$PistrTAGSTR;

	$Melmagx=$Vmail;

	$ZMelmagx=$Melmagx;


	print " <textarea name=\"MELMAGX3\" cols=\"71\" rows=\"10\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print " <font size=\"2\"><font size=\"2\" color=#FF0000>一行（７１文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";



	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	print "                        <input type=\"button\" name=\"Submitm\" value=\"新規登録\"  onClick=doIt('DSP_CLKMGZMSGTRKKAKU','')>\n";
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

