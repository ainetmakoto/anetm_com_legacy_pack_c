#!/usr/local/bin/perl
##########################################
#  フォームから値を取得し変数にセットする  1999.10.16
#
#	引数 IN   フォームから送られてきたデータ(POST)
#	引数 OUT  一覧変数
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_ANMFORM {

	$ActionCD = $in{'Action'};
	$AC = $in{'AC'};
	$Ar = $in{'AR'};
	$Nextsc = $in{'NEXTSC'};
	$MailID = $in{'MAILID'};
	$MembID = $in{'MEMBID'};
	$OyamembID = $in{'OYAMEMBID'};
	$Email = $in{'EMAIL'};
	$Hno = $in{'HNO'};
	$Hname = $in{'HNAME'};
	$Pass = $in{'PASS'};
	$Ybnno = $in{'YBNNO'};
	$Birthdaynen = $in{'BIRTHDAYNEN'};
	$Imode = $in{'IMODE'};
	$XNkyymd = $in{'NYMD'};
	$XNkytim = $in{'NTIM'};
	$Melmagx = $in{'MELMAGX'};
	$Maxseq = $in{'MAXSEQ'};
	$Maxseq2 = $in{'MAXSEQ2'};
	$Maxseq3 = $in{'MAXSEQ3'};
	$Maxseq4 = $in{'MAXSEQ4'};
	$Maxseq5 = $in{'MAXSEQ5'};
	$Maxseq6 = $in{'MAXSEQ6'};
	$Maxseq7 = $in{'MAXSEQ7'};
	$Maxseq8 = $in{'MAXSEQ8'};
	$Maxseq9 = $in{'MAXSEQ9'};
	$Maxseq10 = $in{'MAXSEQ10'};
	$Maxseq11 = $in{'MAXSEQ11'};
	$Maxseq12 = $in{'MAXSEQ12'};
	$Maxseq13 = $in{'MAXSEQ13'};
	$Maxseq14 = $in{'MAXSEQ14'};
	$Maxseq15 = $in{'MAXSEQ15'};
	$Maxseq16 = $in{'MAXSEQ16'};
	$Maxseq17 = $in{'MAXSEQ17'};
	$Maxseq22 = $in{'MAXSEQ22'};
	$Maxseq23 = $in{'MAXSEQ23'};
	$Maxseq24 = $in{'MAXSEQ24'};
	$Sjyoken1 = $in{'SJYOKEN1'};
	$Sjyoken2 = $in{'SJYOKEN2'};
	$Kiyakuok = $in{'KIYAKUOK'};
	$NetID = $in{'NETID'};
	$SexID = $in{'SEXID'};
	$Sexnam = $in{'SEXNAM'};
	$Sexnam2 = $in{'SEXNAM2'};
	$Sexnam3 = $in{'SEXNAM3'};
	$BrdID = $in{'BRDID'};
	$Brdnam = $in{'BRDNAM'};
	$SyokuID = $in{'SYOKUID'};
	$Syokunam = $in{'SYOKUNAM'};
	$ArID = $in{'ARID'};
	$Arnam = $in{'ARNAM'};
	$AdrkenID = $in{'ADRKENID'};
	$Adrkennam = $in{'ADRKENNAM'};
	$JyusyoID = $in{'JYUSYOID'};
	$Jyusyonam = $in{'JYUSYONAM'};
	$NendaiID = $in{'NENDAIID'};
	$Nendainam = $in{'NENDAINAM'};
	$JanruID = $in{'JANRUID'};
	$Janrunam = $in{'JANRUNAM'};
	$KoseiID = $in{'KOSEIID'};
	$Koseinam = $in{'KOSEINAM'};
	$Vp = $in{'VP'};
	$Kingaku = $in{'KINGAKU'};
	$Dmsubject = $in{'DMSUBJECT'};
	$Mailtitle = $in{'MAILTITLE'};
	$Mailnaiyo = $in{'MAILNAIYO'};
	$Mailfrom = $in{'MAILFROM'};
	$Mailemailhname = $in{'MAILEMAILHNAME'};
	$OderID = $in{'ODERID'};
	$Odersts = $in{'ODERSTS'};
	$Oderstsjname = $in{'ODERSTSJNAME'};
	$Oderstsename = $in{'ODERSTSENAME'};
	$YearID = $in{'YEARID'};
	$Yearnam = $in{'YEARNAM'};
	$MonthID = $in{'MONTHID'};
	$Monthnam = $in{'MONTHNAM'};
	$DayID = $in{'DAYID'};
	$Daynam = $in{'DAYNAM'};
	$SYearID = $in{'SYEARID'};
	$SYearnam = $in{'SYEARNAM'};
	$SMonthID = $in{'SMONTHID'};
	$SMonthnam = $in{'SMONTHNAM'};
	$SDayID = $in{'SDAYID'};
	$SDaynam = $in{'SDAYNAM'};
	$EYearID = $in{'EYEARID'};
	$EYearnam = $in{'EYEARNAM'};
	$EMonthID = $in{'EMONTHID'};
	$EMonthnam = $in{'EMONTHNAM'};
	$EDayID = $in{'EDAYID'};
	$EDaynam = $in{'EDAYNAM'};
	$RankID = $in{'RANKID'};
	$Ranknam = $in{'RANKNAM'};
	$SHour = $in{'SHOUR'};
	$SMin = $in{'SMIN'};
	$SSec = $in{'SSEC'};
	$EHour = $in{'EHOUR'};
	$EMin = $in{'EMIN'};
	$ESec = $in{'ESEC'};
	$MailtypeID = $in{'MAILTYPEID'};
	$Mailtypenam = $in{'MAILTYPENAM'};
	$MonsyuID = $in{'MONSYUID'};
	$MakmembID = $in{'MAKMEMBID'};
	$DtjanruID = $in{'DTJANRUID'};
	$Dtjanrunam = $in{'DTJANRUNAM'};
	$MgzID = $in{'MGZID'};
	$Melmagnam = $in{'MELMAGNAM'};
	$Simei = $in{'SIMEI'};
	$Hksyuki = $in{'HKSYUKI'};
	$Bigmsg = $in{'BIGMSG'};
	$Mgzimg = $in{'MGZIMG'};
	$Mgzset = $in{'MGZSET'};
	$Hksyuki = $in{'HKSYUKI'};
	$Url = $in{'URL'};
	$Hkmon = $in{'HKMON'};
	$Hktue = $in{'HKTUE'};
	$Hkweb = $in{'HKWEB'};
	$Hkthu = $in{'HKTHU'};
	$Hkfri = $in{'HKFRI'};
	$Hksat = $in{'HKSAT'};
	$Hksun = $in{'HKSUN'};
	$AdjanruID = $in{'ADJANRUID'};
	$Adjanrunam = $in{'ADJANRUNAM'};
	$AdcontID = $in{'ADCONTID'};
	$Adcontnam = $in{'ADCONTNAM'};
	$UmaID = $in{'UMAID'};
	$Umanam = $in{'UMANAM'};
	$Umawin = $in{'UMAWIN'};
	$UmatypeID = $in{'UMATYPEID'};
	$Umatypenam = $in{'UMATYPENAM'};
	$UmalvID = $in{'UMALVID'};
	$Umalvnam = $in{'UMALVNAM'};
	$UmaID2 = $in{'UMAID2'};
	$WezID = $in{'WEZID'};
	$Weznam = $in{'WEZNAM'};
	$BabID = $in{'BABID'};
	$Babnam = $in{'BABNAM'};
	$KyoriID = $in{'KYORIID'};
	$Kyorinam = $in{'KYORINAM'};
	$Keibanam = $in{'KEIBANAM'};
	$KeibalaceID = $in{'KEIBALACEID'};
	$UmaconID = $in{'UMACONID'};
	$Umaconnam = $in{'UMACONNAM'};
	$Umajyuni = $in{'UMAJYUNI'};
	$Umasou = $in{'UMASOU'};
	$Umakitaisu = $in{'UMAKITAISU'};
	$Umakitaioz = $in{'UMAKITAIOZ'};
	$Umakitaioz2 = $in{'UMAKITAIOZ2'};
	$Umakitaigp = $in{'UMAKITAIGP'};
	$Umasouplus = $in{'UMASOUPLUS'};
	$UID = $in{'UID'};
	$Fidkitaigp = $in{'FIDKITAIGP'};
	$age = $in{'age'};
	$ps = $in{'ps'};
	$adspd = $in{'adspd'};

	$Strymd = $in{'STRYMD'};
	$Endymd = $in{'ENDYMD'};

	$ClkmgzID = $in{'CLKMGZID'};

	$Regkbn = $in{'REGKBN'};
	$GameID = $in{'GAMEID'};

	$Jtelno = $in{'JTELNO'};
	$Faxno = $in{'FAXNO'};
	$Simeif = $in{'SIMEIF'};
	$Adrsi = $in{'ADRSI'};

	if (length($OyamembID)eq 0) {
		$OyamembID = $in{'o'};
	}
	if (length($AdpmembID)eq 0) {
		$AdpmembID = $in{'a'};
	}
	if (length($NetID)eq 0) {
		$NetID = $in{'n'};
	}
	if (length($MembID)eq 0) {
		$MembID = $in{'as'};
	}
	if (length($UID)eq 0) {
		$UID = $in{'u'};
	}


}

1;




##########################################
#  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
#
#	引数 IN   $PistrMEMBID
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ANMMEMB {


	$InputErrMsg3="";
	#メンバーＩＤのチェック
	#SQL_CHK_6010_MEMBID();
	SQL_CHK_6010_MEMBIDNKYYMDNKYTIM();
	if ($intRet eq 0){
	#メンバー該当なし
		$InputErrMsg1 = "ユーザーIDが見つかりません。";
		$InputErrMsg2 = "<br>※入力されたユーザーIDは登録されていないようです。";
		#$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = $sth->fetchrow_hashref();
       	$Email = $ref->{'EMAIL'};
       	$Hname = $ref->{'HNAME'};
       	$Login = $ref->{'LOGIN'};
       	$Membsts = $ref->{'MEMBSTS'};
       	$Gp = $ref->{'GP'};
       	$Vp = $ref->{'VP'};
       	#$AdrkenID = $ref->{'ADRKENID'};
       	$Imode = $ref->{'IMODE'};
       	#$SexID = $ref->{'SEXID'};

       	$Zenrank = $ref->{'ZENRANK'};
       	$Zengp = $ref->{'ZENGP'};
       	$Oldrank = $ref->{'OLDRANK'};
       	$Oldgp = $ref->{'OLDGP'};
       	$Nowrank = $ref->{'NOWRANK'};
       	$Nowgp = $ref->{'NOWGP'};

       	$Regkbn = $ref->{'REGKBN'};

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

}
1;



##########################################
#  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
#
#	引数 IN   $PistrMEMBID
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_MAILMEMB {


	$InputErrMsg3="";
	#メンバーＩＤのチェック
	#SQL_CHK_6610_KENMEMBID();
	SQL_CHK_6630_INMEMBIDNKYYMDNKYTIM();
	if ($intRet eq 0){
	#メンバー該当なし
		$InputErrMsg1 = "IDが見つかりません。";
		$InputErrMsg2 = "※入力されたIDは登録されていないようです。";
		#$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = $sth->fetchrow_hashref();
       	$Email = $ref->{'EMAIL'};
       	$Simei = $ref->{'SIMEI'};
       	$Login = $ref->{'LOGIN'};
       	$Inmembsts = $ref->{'INMEMBSTS'};

}
1;


##########################################
#  メンバーが有効でない旨のメッセージを表示する  1999.12.02
#
#	引数 IN   $PistrMEMBSTS メンバーｽﾃｰﾀｽ
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ANMMEMBSTSCHK {

	$PistrMEMBSTS = $Membsts;
	
	if ($PistrMEMBSTS eq $PCMEMBSTS_10){
	#有効なとき

	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_30){
		$InputErrMsg3 = "";
		$InputErrMsg1 = "メンバー解約済みです。";
		$InputErrMsg2 = "";
		DSP_INPUTERRMSG();
	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_40){
		$InputErrMsg3 = "";
		$InputErrMsg1 = "サービス停止中です。";
		$InputErrMsg2 = "";
		DSP_INPUTERRMSG();
	}
	else{
		$InputErrMsg3="";
		$InputErrMsg1 = "不正なオペレーションが実行されています。";
		$InputErrMsg2 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();
	}
}
1;



##########################################
#  エラーメッセージを印字する  1999.10.16
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	エラーメッセージを印字
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_INPUTERRMSG {

	print "Content-type: text/html\n\n";







	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html><!-- InstanceBegin template=\"/Templates/mtmpfree.dwt\" codeOutsideHTMLIsLocked=\"false\" -->\n";
	print "<head>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"当たり放題懸賞！厳選サンプルツール集！i-mode対応のゲームツクル君が大人気！フリーウェアツールが満載！専用サーバ！ドメイン取得！フリーウェア満載。\">\n";
	print "<meta name=\"keywords\" content=\"専用サーバ,当たる,懸賞,サンプルツール,ツクル君,競馬,ケイバデン,ギャンブル大帝,ネットコネクション,バーチャルコネクション,アイネットマコト,鶴丸誠,まこりん,プレゼント,コミュニケーション,悩み,デベロッパーツール,厳選サンプルツール集,探し物,コミュニケーション,悩み,病気,人間関係,仕事,開発,インターネット,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
	print "\n";
	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633FF;\n";
	print "    scrollbar-face-color: #6633FF;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #9999FF; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";
	print "\n";
	print "<!-- InstanceBeginEditable name=\"doctitle\" -->\n";
	print "<title>バーチャルコネクション：広告</title>\n";
	print "<!-- InstanceEndEditable --><!-- InstanceBeginEditable name=\"head\" --><!-- InstanceEndEditable -->\n";
	print "</head>\n";
	print "\n";
	print "<body >\n";
	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
	print "  <tr bgcolor=\"#6633CC\"> \n";
	print "    <td align=\"left\" valign=\"top\"> \n";
	print "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#6633CC\">\n";
	print "        <tr bgcolor=\"#009900\"> \n";
	print "          <td width=\"100%\" height=\"49\" bgcolor=\"#9966FF\"><img src=\"images/vcon.gif\" width=\"300\" height=\"50\"><img src=\"images/youkoso.gif\" width=\"280\" height=\"37\"><img src=\"images/head2.gif\" width=\"300\" height=\"50\"></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "  <tr align=\"center\" valign=\"middle\" bgcolor=\"#009900\"> \n";
	print "    <td height=\"100%\" bgcolor=\"#9966FF\"> \n";
	print "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
	print "        <tr>\n";
	print "          <td align=\"center\" width=\"100%\"> <br>\n";
	print "            <table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#FFFFFF\" height=\"90%\">\n";
	print "              <tr> \n";
	print "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	print "                <td>  </td>\n";
	print "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "              <tr> \n";
	print "                <td>  </td>\n";
	print "                <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" -->\n";
	print "                  <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"2\">\n";
	print "                    <tr>\n";
	print "                      <td align=\"center\" valign=\"middle\"><img src=\"images/tukururikimi2.gif\" width=\"113\" height=\"76\"><img src=\"images/err.gif\" width=\"300\" height=\"145\"><br>\n";
	print "                      <br>\n";
	print "                      <strong><font color=\"#FF0000\" size=\"4\">$InputErrMsg1$InputErrMsg2$InputErrMsg3<br>\n";
	print "                      <br>\n";
	print "                      </font></strong><br>\n";
	print "                                <input type=\"button\" name=\"B1\" value=\"戻る\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print "onClick=history.go(-1)\n";
	print ">\n";
	print "</td>\n";
	print "                    </tr>\n";
	print "                  </table>\n";
	print "                  \n";
	print "        <!-- #EndEditable --></td>\n";
	print "                <td>  </td>\n";
	print "              </tr>\n";
	print "              <tr> \n";
	print "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	print "                <td>  </td>\n";
	print "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	print "              </tr>\n";
	print "            </table>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "  <tr bgcolor=\"#6633CC\"> \n";
	print "    <td align=\"left\" valign=\"bottom\"> \n";
	print "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "        <tr bgcolor=\"#009900\"> \n";
	print "          <td width=\"100%\" bgcolor=\"#9966FF\">\n";
	print "<table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr > \n";
	print "    <td><font color=\"#FFFFFF\" size=\"2\">「バーチャルコネクション」の注意点</font></td>\n";
	print "  </tr>\n";
	print "  <tr > \n";
	print "    <td> <font size=\"2\" color=\"#00FFFF\">●バーチャルコネクションは、エンターテイメントをお楽しみいただきながら、賞品を争奪していただくサービスです。どうぞ、お気軽にお楽しみください。なお、バーチャルコネクションは、アイネットマコトにより広告収益をベースに運営しております。 \n";
	print "      </font></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "        <img src=\"images/futa.gif\" width=\"650\" height=\"50\">        <br>\n";
	print "</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "<!-- InstanceEnd --></html>\n";

	
	exit;

}
1;

##########################################
#  エラーメッセージを印字する  1999.10.16
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	エラーメッセージを印字
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_INPUTERRMSG {

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<meta http-equiv=\"Content-Language\" content=\"ja\">\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "<meta name=\"GENERATOR\" content=\"Microsoft FrontPage 4.0\">\n";
	print "<meta name=\"ProgId\" content=\"FrontPage.Editor.Document\">\n";
	print "<title>VCON</title>\n";
	print "</head>\n";
	print "\n";
	print "<body>\n";
	print "\n";
	print "エラーメッセージ<br>\n";
	print "$InputErrMsg1$InputErrMsg2$InputErrMsg3\n";

	#print "<a href=\"\">戻る</a><br>\n";

	print "</body> \n";
	print " \n";
	print "</html> \n";


	
	exit;

}
1;



##########################################
#  工事中メッセージを印字する  1999.11.30
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	工事中メッセージを印字
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CREATEMSG {
	print "Content-type: text/html\n\n";

	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>工事中</TITLE>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.Action.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</HEAD>\n";
	print "<body text=#000000  bgcolor=#FFFFFF>\n";
	print "<FORM ACTION=CM.CGI   METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action>\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";

	print "<table border=0 width =600  bgcolor=#FFFFFF>\n";
	print "<tr><td>\n";
	print "<table border=0 width =600 height=300 >\n";
	print "<tr><td valign=top>\n";
	print "</td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print "<td valign=top>\n";

	print "<table width =300 border=0 >\n";
	print "<tr rowspan=6>\n";
	print "<tr><td>\n";
	print "<h1>\n";
	print "■　工事中情報　■\n";
	print "</h1>\n";
	print "</td></tr>\n";
	print "<tr><td>\n";
	print "<h2>大変、ご迷惑をおかけいたしております。</h2>\n";
	print "<h2>現在、開発中です。</h2>\n";
	print "<h2>どうぞ、ごきたいくださいませ。</h2>\n";
	print "</td></tr>\n";

	print "<tr><td colspan=2>\n";
	print "<p align=center>\n";
	print "<!--\n";
	print "<INPUT TYPE=button NAME=Add VALUE=了解 onClick=doIt('MEMBINS','')>\n";
	print "//-->\n";
	print "</p>\n";
	print "</td></tr>\n";


	print "</tr>\n";
	print "</table>\n";
	print "<br clear= all>\n";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "<HR SIZE=1 color=#000000>\n";

	print "<p align=center> |　戻るには、ブラウザのＢａｃｋで戻ってください。|</p>\n";
	print "</td></tr>\n";
	print "</table>\n";

	print "</body>\n";
	print "</HTML>\n";
	
	exit;

}
1;














##########################################
#  種別の項目を取得する  1999.10.18
#
#	引数 IN   $PiSbtID
#	引数 OUT  $PiSbtname
#	
#	備考	
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_SBTIDMSG {

$PiSbtname='';

	if ($PiSbtID eq '0001'){
		$PiSbtname = "実技";
	}
	elsif ($PiSbtID eq '0002') {
		$PiSbtname = "選択";
	}
	elsif ($PiSbtID eq '0003') {
		$PiSbtname = "資料";
	}
	else {
		$PiSbtname = "無効";
	}
}
1;

##########################################
#  ｽﾃｰﾀｽの項目を取得する  1999.12.02
#
#	引数 IN   $PistrMEMBSTS
#	引数 OUT  $PistrMEMBSTSNAME
#	
#	備考	
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_MEMBSTSMSG {

$PistrMEMBSTSNAME='';

	if ($PistrMEMBSTS eq $PCMEMBSTS_10){
		$PistrMEMBSTSNAME = "有効";
	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_30) {
		$PistrMEMBSTSNAME = "解約";
	}
	else {
		$PistrMEMBSTSNAME = "無効";
	}
}
1;




##########################################
#  左側の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_LTRIMSTR {


	$Strs=0;
	$c=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=length($PistrTRIMSTR);	
	while(1){

		$c++;
		if ($Maxlen<$c){
			last;
		}
		$Str1=substr($PistrTRIMSTR,$c-1,1);
		if ($Str1 eq ' '  ){
			$Strs++;
		}else{

			$Str1=substr($PistrTRIMSTR,$c-1,2);
			if($Str1 eq '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,$Strs,$Maxlen);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}
1;


##########################################
#  右側の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_RTRIMSTR {


	$Strs=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=length($PistrTRIMSTR);	
	$c=$Maxlen;
	while(1){

		$c--;
		if (0>$c){
			last;
		}
		$Str1=substr($PistrTRIMSTR,$c,1);
		if ($Str1 eq ' ' or $Str1 eq '　'){
			$Strs++;
		}else{
			$Str2=substr($PistrTRIMSTR,$c,2);
			if($Str2 eq '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,0,$Maxlen-$Strs);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}
1;


##########################################
#  両端の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TRIMSTR {

#	COV_LTRIMSTR();
#	COV_RTRIMSTR();

	$R=s/＾\s+/$PistrTRIMSTR/;
	$R=s/\s+$/$PistrTRIMSTR/;

	if ($PistrTRIMSTR eq ' '){
		$PistrTRIMSTR ='';
	}

	
}
1;


##########################################
#  全角英数字を半角英数字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_EIZENTOHANSTR {


	&jcode'tr(*PistrEIZENTOHANSTR,"０-９","0-9");
	&jcode'tr(*PistrEIZENTOHANSTR,"Ａ-Ｚ","A-Z");
	&jcode'tr(*PistrEIZENTOHANSTR,"ａ-ｚ","a-z");

	#$PistrEIZENTOHANSTR=~ s/A/B/ig;

	#print "Content-type: text/html\n\n";
	#print "<HTML>\n";
	#print "<HEAD>\n";
	#print "<TITLE>メインメニュー</TITLE>\n";
	#print "<body>\n";
	#print "ここまで$PistrEIZENTOHANSTR<br>\n";
	#print "ここまで$intRet<br>\n";
	#print "</body>\n";
	#print "</HTML>\n";
	
}
1;


##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR {



	$PistrTAGSTR=~ s/&/&amp;/ig;
	$PistrTAGSTR=~ s/"/&quot;/ig;
	$PistrTAGSTR=~ s/</&lt;/ig;
	$PistrTAGSTR=~ s/>/&gt;/ig;
	$PistrTAGSTR=~ s/\n/<br>/ig;


	
}
1;

##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR2 {



	$PistrTAGSTR2=~ s/&/&amp;/ig;
	$PistrTAGSTR2=~ s/"/&quot;/ig;
	$PistrTAGSTR2=~ s/</&lt;/ig;
	$PistrTAGSTR2=~ s/>/&gt;/ig;
	$PistrTAGSTR2=~ s/ /&nbsp;/ig;
	$PistrTAGSTR2=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
	$PistrTAGSTR2=~ s/\n/<br>/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SINGQSTR {

	$PistrSINGQSTR=~ s/\\/\\\\/ig;

	$PistrSINGQSTR=~ s/'/\\'/ig;
	$PistrSINGQSTR=~ s/"/&quot;/ig;
	#$PistrSINGQSTR=~ s/"/&quot;/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SINGQSTR2 {

	$PistrSINGQSTR2=~ s/\\/\\\\/ig;
	$PistrSINGQSTR2=~ s/'/\\'/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SPCSTR {


	$PistrSPCSTR=~ s/ /%20/ig;


	
}
1;



##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGBAKESTR {


	$PistrTAGBAKESTR=~ s/&/&amp;/ig;
	$PistrTAGBAKESTR=~ s/</&lt;/ig;
	$PistrTAGBAKESTR=~ s/>/&gt;/ig;
	$PistrTAGBAKESTR=~ s/"/&quot;/ig;


	
}
1;


##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR7 {



	$PistrTAGSTR7=~ s/&/&amp;/ig;
	$PistrTAGSTR7=~ s/"/&quot;/ig;
	$PistrTAGSTR7=~ s/</&lt;/ig;
	$PistrTAGSTR7=~ s/>/&gt;/ig;
	$PistrTAGSTR7=~ s/\n/\\n/ig;

	
}
1;




##########################################
#  ダブルクォーテーションをはずす  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DQKSTR {



	$PistrDQKSTR=~ s/"//ig;
	$PistrDQKSTR=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}
1;


##########################################
#  ダブルクォーテーションをはずす  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DQKSTR2 {



	$PistrDQKSTR2=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}
1;



##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_MELMAGXSTR {

	$PistrMELMAGXSTR =~ s/\\/\\\\/ig;

	$PistrMELMAGXSTR =~ s/'/\\'/ig;
	$PistrMELMAGXSTR =~ s/&/&amp;/ig;
	$PistrMELMAGXSTR =~ s/</&lt;/ig;
	$PistrMELMAGXSTR =~ s/>/&gt;/ig;
	$PistrMELMAGXSTR =~ s/"/&quot;/ig;

	#$PistrMELMAGXSTR =~ s/"/&quot;/ig;


	
}
1;


##########################################
#  数値をカンマ編集する  2000.02.14
#
#	引数 IN   $PistrNUMCONMA 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMCONMA {


	#$PistrNUMCONMA = sprintf("%10.2f",$PistrNUMCONMA);
	#COV_NUMCONMA = 1 while s/(\d)(\d\d\d)(?!\d)/$1,$2/g;

	local($_) = @_;
	1 while s/(.*\d)(\d\d\d)/$1,$2/;
	$_;
	
}
1;



##########################################
#  小数第２位の数値する  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMSYO {


	$PistrNUMSYO = sprintf("%10.2f",$PistrNUMSYO);

	
}
1;


##########################################
#  小数以下四捨五入の数値する  2000.02.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMSIYA {


	$PistrNUMSIYA = sprintf("%d",$PistrNUMSIYA);
	
}
1;

##########################################
#  指定した日付と時刻を取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DATE {


	#指定した時刻を取得する
	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDDATE*24+9)*60*60);
	$cyear += 1900;
	$cyear = substr($cyear+10000,1,4);
	$cmon = substr($cmon+100+1,1,2);
	$cmday = substr($cmday+100,1,2);
	$chour = substr($chour+100,1,2);
	$cmin = substr($cmin+100,1,2);
	$csec = substr($csec+100,1,2);
    	$CTrkymd = $cyear.$cmon.$cmday;
    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}
1;


##########################################
#  指定した日付と時刻を取得する  2000.02.14
#
#	引数 IN   $PistrADDTIME 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TIME {


	#指定した時刻を取得する
	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDTIME+9)*60*60);
	$cyear += 1900;
	$cyear = substr($cyear+10000,1,4);
	$cmon = substr($cmon+100+1,1,2);
	$cmday = substr($cmday+100,1,2);
	$chour = substr($chour+100,1,2);
	$cmin = substr($cmin+100,1,2);
	$csec = substr($csec+100,1,2);
    	$CTrkymd = $cyear.$cmon.$cmday;
    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}
1;





##########################################
#  空白を除去する定数  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################

sub COV_LRTRIM_S (){

# 半角スペース
$space = '\x20';

# 全角スペース
$Zspace = '(?:\xA1\xA1)'; # EUC-JP
$Zspace_sjis = '(?:\x81\x40)'; # SJIS

# 全角数字 [０-９]
$Zdigit = '(?:\xA3[\xB0-\xB9])'; # EUC-JP
$Zdigit_sjis = '(?:\x82[\x4F-\x58])'; # SJIS

# 全角大文字 [Ａ-Ｚ]
$Zuletter = '(?:\xA3[\xC1-\xDA])'; # EUC-JP
$Zuletter_sjis = '(?:\x82[\x60-\x79])'; # SJIS

# 全角小文字 [ａ-ｚ]
$Zlletter = '(?:\xA3[\xE1-\xFA])'; # EUC-JP
$Zlletter_sjis = '(?:\x82[\x81-\x9A])'; # SJIS

# 全角アルファベット [Ａ-Ｚａ-ｚ]
$Zalphabet = '(?:\xA3[\xC1-\xDA\xE1-\xFA])'; # EUC-JP
$Zalphabet_sjis = '(?:\x82[\x60-\x79\x81-\x9A])'; # SJIS

# 全角ひらがな [ぁ-ん]
$Zhiragana = '(?:\xA4[\xA1-\xF3])'; # EUC-JP
$Zhiragana_sjis = '(?:\x82[\x9F-\xF1])'; # SJIS

# 全角ひらがな(拡張) [ぁ-ん゛゜ゝゞ]
$ZhiraganaExt = '(?:\xA4[\xA1-\xF3]|\xA1[\xAB\xAC\xB5\xB6])'; # EUC-JP
$ZhiraganaExt_sjis = '(?:\x82[\x9F-\xF1]|\x81[\x4A\x4B\x54\x55])'; # SJIS

# 全角カタカナ [ァ-ヶ]
$Zkatakana = '(?:\xA5[\xA1-\xF6])'; # EUC-JP
$Zkatakana_sjis = '(?:\x83[\x40-\x96])'; # SJIS

# 全角カタカナ(拡張) [ァ-ヶ・ーヽヾ]
$ZkatakanaExt = '(?:\xA5[\xA1-\xF6]|\xA1[\xA6\xBC\xB3\xB4])'; # EUC-JP
$ZkatakanaExt_sjis = '(?:\x83[\x40-\x96]|\x81[\x45\x5B\x52\x53])'; # SJIS

# 半角カタカナ [ヲ-゜]
$Hkatakana = '(?:\x8E[\xA6-\xDF])'; # EUC-JP
$Hkatakana_sjis = '[\xA6-\xDF]'; # SJIS

# EUC-JP文字
$ascii = '[\x00-\x7F]'; # 1バイト EUC-JP文字
$twoBytes = '(?:[\x8E\xA1-\xFE][\xA1-\xFE])'; # 2バイト EUC-JP文字
$threeBytes = '(?:\x8F[\xA1-\xFE][\xA1-\xFE])'; # 3バイト EUC-JP文字
$character = "(?:$ascii|$twoBytes|$threeBytes)"; # EUC-JP文字

# EUC-JP文字(機種依存文字・未定義領域・3バイト文字を含まない)
$character_strict = '(?:[\x00-\x7F]|' # ASCII
  . '\x8E[\xA1-\xDF]|' # 半角カタカナ
  . '[\xA1\xB0-\xCE\xD0-\xF3][\xA1-\xFE]|' # 1,16-46,48-83区
  . '\xA2[\xA1-\xAE\xBA-\xC1\xCA-\xD0\xDC-\xEA\xF2-\xF9\xFE]|' # 2区
  . '\xA3[\xB0-\xB9\xC1-\xDA\xE1-\xFA]|' # 3区
  . '\xA4[\xA1-\xF3]|' # 4区
  . '\xA5[\xA1-\xF6]|' # 5区
  . '\xA6[\xA1-\xB8\xC1-\xD8]|' # 6区
  . '\xA7[\xA1-\xC1\xD1-\xF1]|' # 7区
  . '\xA8[\xA1-\xC0]|' # 8区
  . '\xCF[\xA1-\xD3]|' # 47区
  . '\xF4[\xA1-\xA6])'; # 84区

# EUC-JP未定義文字(機種依存文字・3バイト文字を含む)
$character_undef = '(?:[\xA9-\xAF\xF5-\xFE][\xA1-\xFE]|' # 9-15,85-94区
  . '\x8E[\xE0-\xFE]|' # 半角カタカナ
  . '\xA2[\xAF-\xB9\xC2-\xC9\xD1-\xDB\xEB-\xF1\xFA-\xFD]|' # 2区
  . '\xA3[\XA1-\xAF\xBA-\xC0\xDB-\xE0\xFB-\xFE]|' # 3区
  . '\xA4[\xF4-\xFE]|' # 4区
  . '\xA5[\xF7-\xFE]|' # 5区
  . '\xA6[\xB9-\xC0\xD9-\xFE]|' # 6区
  . '\xA7[\xC2-\xD0\xF2-\xFE]|' # 7区
  . '\xA8[\xC1-\xFE]|' # 8区
  . '\xCF[\xD4-\xFE]|' # 47区
  . '\xF4[\xA7-\xFE]|' # 84区
  . '\x8F[\xA1-\xFE][\xA1-\xFE])'; # 3バイト文字

# SJIS文字
$oneByte_sjis = '[\x00-\x7F\xA1-\xDF]'; # 1バイト SJIS文字
$twoBytes_sjis =
  '(?:[\x81-\x9F\xE0-\xFC][\x40-\x7E\x80-\xFC])'; # 2バイト SJIS文字
$character_sjis = "(?:$oneByte_sjis|$twoBytes_sjis)"; # SJIS文字

# SJIS文字(機種依存文字・未定義領域を含まない)
$character_sjis_strict = '(?:[\x00-\x7F\xA1-\xDF]|' # ASCII，半角カタカナ
  . '[\x89-\x97\x99-\x9F\xE0-\xE9][\x40-\x7E\x80-\xFC]|' # 17-46,49-82区
  . '\x81[\x40-\x7E\x80-\xAC\xB8-\xBF\xC8-\xCE\xDA-\xE8\xF0-\xF7\xFC]|' # 1,2区
  . '\x82[\x4F-\x58\x60-\x79\x81-\x9A\x9F-\xF1]|' # 3,4区
  . '\x83[\x40-\x7E\x80-\x96\x9F-\xB6\xBF-\xD6]|' # 5,6区
  . '\x84[\x40-\x60\x70-\x7E\x80-\x91\x9F-\xBE]|' # 7,8区
  . '\x88[\x9F-\xFC]|' # 15,16区
  . '\x98[\x40-\x72\x9F-\xFC]|' # 47,48区
  . '\xEA[\x40-\x7E\x80-\xA4])'; # 83,84区

# SJIS未定義文字(機種依存文字を含む)
$character_sjis_undef =
  '(?:[\x85-\x87\xEB-\xFC][\x40-\x7E\x80-\xFC]|' # 9-14,85-120区
  . '\x81[\xAD-\xB7\xC0-\xC7\xCF-\xD9\xE9-\xEF\xF8-\xFB]|' # 1,2区
  . '\x82[\x40-\x4E\x59-\x5F\x7A-\x7E\x80\x9B-\x9E\xF2-\xFC]|' # 3,4区
  . '\x83[\x97-\x9E\xB7-\xBE\xD7-\xFC]|' # 5,6区
  . '\x84[\x61-\x6F\x92-\x9E\xBF-\xFC]|' # 7,8区
  . '\x88[\x40-\x7E\x80-\x9E]|' # 15,16区
  . '\x98[\x73-\x7E\x80-\x9E]|' # 47,48区
  . '\xEA[\xA5-\xFC])'; # 83,84区

# iモード対応 絵文字
$iPictograph_base = '(?:\xF8[\x9F-\xFC]|' # 基本絵文字(SJIS)
  . '\xF9[\x40-\x49\x50-\x52\x55-\x57\x5B-\x5E\x72-\x7E\x80-\xB0])';
$iPictograph_ext = '(?:\xF9[\xB1-\xFC])'; # 拡張絵文字(SJIS)
$iPictograph =
  '(?:$iPictograph_base|$iPictograph_ext)'; # iモード対応 絵文字(SJIS)


}
1;



##########################################
#  数字から暗号キーワードを取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMTOANGO {


	#改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=length($PistrNUMTOANGO);

	$Numtoango="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrNUMTOANGO,$Spoint,1);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){

			last;
		}

		$Spoint=$Spoint+$SLength;

		#暗号化
		if ($SStr eq '0'){
			$SStr=$PC_ANGO_00;
		}elsif ($SStr eq '1'){
			$SStr=$PC_ANGO_01;
		}elsif ($SStr eq '2'){
			$SStr=$PC_ANGO_02;
		}elsif ($SStr eq '3'){
			$SStr=$PC_ANGO_03;
		}elsif ($SStr eq '4'){
			$SStr=$PC_ANGO_04;
		}elsif ($SStr eq '5'){
			$SStr=$PC_ANGO_05;
		}elsif ($SStr eq '6'){
			$SStr=$PC_ANGO_06;
		}elsif ($SStr eq '7'){
			$SStr=$PC_ANGO_07;
		}elsif ($SStr eq '8'){
			$SStr=$PC_ANGO_08;
		}elsif ($SStr eq '9'){
			$SStr=$PC_ANGO_09;
		}else {
		#失敗
			$SStr='x';
#			exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	

	$PistrNUMTOANGO=$Numtoango;

}
1;



##########################################
# 暗号キーワードから数字を取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_ANGOTONUM {


	#改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=length($PistrANGOTONUM);

	$Angotonum="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrANGOTONUM,$Spoint,1);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){

			last;
		}

		$Spoint=$Spoint+$SLength;

		#複合化
		if ($SStr eq $PC_ANGO_00){
			$SStr='0';
		}elsif ($SStr eq $PC_ANGO_01){
			$SStr='1';
		}elsif ($SStr eq $PC_ANGO_02){
			$SStr='2';
		}elsif ($SStr eq $PC_ANGO_03){
			$SStr='3';
		}elsif ($SStr eq $PC_ANGO_04 or $SStr eq '%'){
			$SStr='4';
		}elsif ($SStr eq $PC_ANGO_05){
			$SStr='5';
		}elsif ($SStr eq $PC_ANGO_06){
			$SStr='6';
		}elsif ($SStr eq $PC_ANGO_07){
			$SStr='7';
		}elsif ($SStr eq $PC_ANGO_08){
			$SStr='8';
		}elsif ($SStr eq $PC_ANGO_09){
			$SStr='9';
		}else {
		#失敗
			$SStr='x';
#			exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	$PistrANGOTONUM=$Angotonum;

}
1;




##########################################
# ロードアベレージを取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_LOADAVE {




use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	#ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=length($load_average);


	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 eq 'load average:' ){

			$Spoint=$Spoint+11;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				if ($SStr eq ',' ){
					last;
				}
				$Spoint=$Spoint+$SLength;
				$SStr=substr($load_average,$Spoint,1);
				
				$ld_ave1.= $SStr

			}

		}
	
	}	

	$ld_ave = $ld_ave1;
	$ld_ave = $ld_ave + 0;

	#print "ロードアベレージは、$ld_ave です。<br>\n";


}
1;



##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_IMODECHK {

	$Browservir = $ENV{"HTTP_USER_AGENT"};

	if ( $Browservir =~ /Mozilla/ ) {
	#}else{
		print "Content-type: text/html\n\n";
		print "<HTML>\n";
		print "<HEAD>\n";
		print "<TITLE>携帯からのみご利用できます。</TITLE>\n";
		print "<body>\n";
		print "<center>\n";
		print "携帯以外の端末（ＰＣ）からのサービスは、受けられません。<br>\n";
		print "ご了承ください。<br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "<font size=2 color=#FF0000>※ＰＣからご利用したい場合は、<a href=\"$PCHOME_10\">$PCHOME_10</a> からお願いします。</font><br>\n";
		print "</center>\n";
		print "</body>\n";
		print "</HTML>\n";
		exit;

	}


}
1;

##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CONNECT {

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>接続が込み合っています。しばらくおまちください</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "<center>\n";
	print "只今、接続が混雑しています。<br>\n";
	print "もうしばらくして接続してください。<br>\n";
	print "<br>\n";
	print "<hr>\n";
	print "<font size=2 color=#FF0000>※もうしばらくしてブラウザの「更新」ボタンを押していただくと再開が可能\です。</font><br>\n";
	print "</center>\n";
	print "</body>\n";
	print "</HTML>\n";
exit;

}
1;



##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CONNECTM {

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>ただ今メンテナンス中です。しばらくおまちください</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "<center>\n";
	print "只今、サーバーメンテナンスをしています。<br>\n";
	print "もうしばらくして接続してください。<br>\n";
	print "<br>\n";
	print "<hr>\n";
	print "<font size=2 color=#FF0000>※ご迷惑をおかけいたしております。サーバーのメンテナンスが完了するまでお待ちください。</font><br>\n";
	print "</center>\n";
	print "</body>\n";
	print "</HTML>\n";
exit;

}
1;





##########################################
# Base64エンコード  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_ENCSUBJECT {
	my($String) = @_;
	&jcode::convert(\$String, "euc");
	my($Base64Table) = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.
	                      'abcdefghijklmnopqrstuvwxyz'.
	                      '0123456789+/';
	my($chunk, $ByteChunk, $PackedByteChunk, $DecimalNum, $EncodedString);
	my($SplitedWord, @SplitedWordList, $i, $Byte, $Buff);
	my($KI) = 0;
	my($KO) = 0;
	my($CharNum) = 0;
	my($CharType) = 0;
	my($LineLength) = 0;
	my($CharEndFlag) = 1;
	if($String =~ /[^a-zA-Z0-9\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\/\^\_\~ ]/) {
		$i = 0;
		@SplitedWordList = ();
		while($i < length($String)) {
			$Byte = substr($String, $i, 1);
			if($Byte =~ /[\x8E\xA1-\xFE]/) {
				unless($CharType eq 'K') {$KI ++;}
				$CharType = 'K';
				if($CharEndFlag) {
					$CharEndFlag = 0;
				} else {
					$CharEndFlag = 1;
				}
			} else {
				if($CharType eq 'K') {$KO ++;}
				$CharType = 'A';
				$CharEndFlag = 1;
			}
			$Buff .= $Byte;
			$CharNum += 1;
			$LineLength = 27 + ($CharNum*4/3) + (($KI+$KO)*4) + 2;
			if($CharType eq 'K') {$LineLength += 4;}
			if($CharEndFlag && $LineLength>=70) {
				&jcode::convert(\$Buff, "jis");
				push(@SplitedWordList, $Buff);
				$Buff = '';
				$CharNum = 0;
				$CharType = 0;
				$KI = 0;
				$KO = 0;
			}
			$i ++;
		}
		&jcode::convert(\$Buff, "jis");
		push(@SplitedWordList, $Buff);

		for $SplitedWord (@SplitedWordList) {
			$EncodedString .= '=?ISO-2022-JP?B?';
			$BitStream = unpack("B*", $SplitedWord);
			$i = 0;
			while($chunk = substr($BitStream, $i*6, 6)) {
				unless(length($chunk) == 6) {
					$chunk = pack("B6", $chunk);
					$chunk = unpack("B6", $chunk);
				}
				$ByteChunk = sprintf("%08d", $chunk);
				$PackedByteChunk = pack("B8", $ByteChunk);
				$DecimalNum = unpack("C", $PackedByteChunk);
				$EncodedString .= substr($Base64Table, $DecimalNum, 1);
				$i++;
			}
			if(length($SplitedWord) % 3 == 1) {
				$EncodedString .= '==';
			} elsif(length($SplitedWord) % 3 == 2) {
				$EncodedString .= '=';
			}
			$EncodedString .= '?='."\n ";
		}
		$EncodedString =~ s/\n $//;
	} else {
		$EncodedString = $String;
	}
	return $EncodedString;
}
1;


##########################################
#  メールログとして記録する  2006.12.19
#
#	引数 IN   $PistrADDTIME 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub ISN_EMMAILOG {

##退避

	$WWISN_EMMAILOGOderID=$OderID;
	$WWISN_EMMAILOGEmsubject=$Emsubject;
	$WWISN_EMMAILOGEmmelmagseq=$Emmelmagseq;
	$WWISN_EMMAILOGEmmelmagx=$Emmelmagx;
	$WWISN_EMMAILOGGpkbn=$Gpkbn;


##引数

	$OderID=$ISN_EMMAILOGOderID;
	$Emsubject=$ISN_EMMAILOGEmsubject;
	$Emmelmagseq=$ISN_EMMAILOGEmmelmagseq;
	$Emmelmagx=$ISN_EMMAILOGEmmelmagx;

	if (length($Gpkbn) eq 0){
		$Gpkbn=0;
	}

	$PistrSINGQSTR2 = $Emsubject;
	COV_SINGQSTR2();
	$Emsubject=$PistrSINGQSTR2;


	$PistrODERID=$OderID;
	SQL_DEL_UEM6080_ODERID();
	SQL_DEL_UEM6081_ODERID();


		SQL_INS_UEM6080_ODERID();

########

		#情報メッセージ
		$ISN_EMMAILOGMsitxt=$Emmelmagx;

		
		#広告を改行で分解取得する
		$ISN_EMMAILOGMsitxtseq=0;
		$ISN_EMMAILOGKseq=0;
		$ISN_EMMAILOGSpoint=0;

		if ($ISN_EMMAILOGMsitxt =~ /\n/)  {
		}else{
			$ISN_EMMAILOGMsitxt = $ISN_EMMAILOGMsitxt."\n";
		}


		$PistrDQKSTR2=$ISN_EMMAILOGMsitxt;
		COV_DQKSTR2();
		$ISN_EMMAILOGMsitxtz=$PistrDQKSTR2;

		$PistrSINGQSTR2 = $ISN_EMMAILOGMsitxtz;
		COV_SINGQSTR2();
		$ISN_EMMAILOGMsitxtz=$PistrSINGQSTR2;

		$ISN_EMMAILOGTLength=length($ISN_EMMAILOGMsitxtz);

		$ISN_EMMAILOGMsitxt="";
		$ISN_EMMAILOGEFlg=0;
		while(1) {
			$ISN_EMMAILOGKseq++;
			$ISN_EMMAILOGSStr=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint,1);
			$ISN_EMMAILOGSStr2=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint,16);
			$ISN_EMMAILOGSLength=length($ISN_EMMAILOGSStr);

			if ($ISN_EMMAILOGSpoint >= $ISN_EMMAILOGTLength  ){

				#最期に改行がなければ、改行とみなしレコード追加をする
				if ($ISN_EMMAILOGSpoint >= 16){
					$ISN_EMMAILOGSStr2=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint-15,16);

					if ($ISN_EMMAILOGSStr2 eq "<MAKORIN_KAIGYO>" ){
					}else{
						$ISN_EMMAILOGMsitxtseq++;

						$Emmelmagseq=$ISN_EMMAILOGMsitxtseq;
						$Emmelmagx=$ISN_EMMAILOGMsitxt;

						#if (length($ISN_EMMAILOGMelmagx) eq 0){
						#}else{
							#広告明細をインサート
							SQL_INS_UEM6081_ODERID();
						#}



						$ISN_EMMAILOGMsitxt="";
						$ISN_EMMAILOGEFlg=1;
						$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+15;

					}

				}

				last;
			}
			$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+$ISN_EMMAILOGSLength;


			if ($ISN_EMMAILOGSStr2 eq "<MAKORIN_KAIGYO>" ){

				$ISN_EMMAILOGMsitxtseq++;

				$Emmelmagseq=$ISN_EMMAILOGMsitxtseq;
				$Emmelmagx=$ISN_EMMAILOGMsitxt."\n";

				#if (length($ISN_EMMAILOGMelmagx) eq 0){
				#}else{

					#明細をインサート
					SQL_INS_UEM6081_ODERID();
				#}


				$ISN_EMMAILOGMsitxt="";
				$ISN_EMMAILOGEFlg=1;
				$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+15;

			}

			if ($ISN_EMMAILOGEFlg eq 0){

				$ISN_EMMAILOGMsitxt=$ISN_EMMAILOGMsitxt.$ISN_EMMAILOGSStr;

			}
			$ISN_EMMAILOGEFlg=0;	
		
		}	




##########

##復元

	$OderID=$WWISN_EMMAILOGOderID;
	$Emsubject=$WWISN_EMMAILOGEmsubject;
	$Emmelmagseq=$WWISN_EMMAILOGEmmelmagseq;
	$Emmelmagx=$WWISN_EMMAILOGEmmelmagx;
	$Gpkbn=$WWISN_EMMAILOGGpkbn;

}
1;

