<?php

//!/usr/local/bin/perl
////////////////////////////////////////////////////////////////////////////////////
//  フォームから値を取得し変数にセットする  1999.10.16
//
//	引数 IN   フォームから送られてきたデータ(POST)
//	引数 OUT  一覧変数
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function GET_ANMFORM(){

	$ActionCD = $Action;
	$AC = $AC;
	$Ar = $AR;
	$Nextsc = $NEXTSC;
	$MailID = $MAILID;
	$MembID = $MEMBID;
	$OyamembID = $OYAMEMBID;
	$Email = $EMAIL;
	$Hno = $HNO;
	$Hname = $HNAME;
	$Pass = $PASS;
	$Ybnno = $YBNNO;
	$Birthdaynen = $BIRTHDAYNEN;
	$Imode = $IMODE;
	$XNkyymd = $NYMD;
	$XNkytim = $NTIM;
	$Melmagx = $MELMAGX;
	$Maxseq = $MAXSEQ;
	$Maxseq2 = $MAXSEQ2;
	$Maxseq3 = $MAXSEQ3;
	$Maxseq4 = $MAXSEQ4;
	$Maxseq5 = $MAXSEQ5;
	$Maxseq6 = $MAXSEQ6;
	$Maxseq7 = $MAXSEQ7;
	$Maxseq8 = $MAXSEQ8;
	$Maxseq9 = $MAXSEQ9;
	$Maxseq10 = $MAXSEQ10;
	$Maxseq11 = $MAXSEQ11;
	$Maxseq12 = $MAXSEQ12;
	$Maxseq13 = $MAXSEQ13;
	$Maxseq14 = $MAXSEQ14;
	$Maxseq15 = $MAXSEQ15;
	$Maxseq16 = $MAXSEQ16;
	$Maxseq17 = $MAXSEQ17;
	$Maxseq22 = $MAXSEQ22;
	$Maxseq23 = $MAXSEQ23;
	$Maxseq24 = $MAXSEQ24;
	$Sjyoken1 = $SJYOKEN1;
	$Sjyoken2 = $SJYOKEN2;
	$Kiyakuok = $KIYAKUOK;
	$NetID = $NETID;
	$SexID = $SEXID;
	$Sexnam = $SEXNAM;
	$Sexnam2 = $SEXNAM2;
	$Sexnam3 = $SEXNAM3;
	$BrdID = $BRDID;
	$Brdnam = $BRDNAM;
	$SyokuID = $SYOKUID;
	$Syokunam = $SYOKUNAM;
	$ArID = $ARID;
	$Arnam = $ARNAM;
	$AdrkenID = $ADRKENID;
	$Adrkennam = $ADRKENNAM;
	$JyusyoID = $JYUSYOID;
	$Jyusyonam = $JYUSYONAM;
	$NendaiID = $NENDAIID;
	$Nendainam = $NENDAINAM;
	$JanruID = $JANRUID;
	$Janrunam = $JANRUNAM;
	$KoseiID = $KOSEIID;
	$Koseinam = $KOSEINAM;
	$Vp = $VP;
	$Kingaku = $KINGAKU;
	$Dmsubject = $DMSUBJECT;
	$Mailtitle = $MAILTITLE;
	$Mailnaiyo = $MAILNAIYO;
	$Mailfrom = $MAILFROM;
	$Mailemailhname = $MAILEMAILHNAME;
	$OderID = $ODERID;
	$Odersts = $ODERSTS;
	$Oderstsjname = $ODERSTSJNAME;
	$Oderstsename = $ODERSTSENAME;
	$YearID = $YEARID;
	$Yearnam = $YEARNAM;
	$MonthID = $MONTHID;
	$Monthnam = $MONTHNAM;
	$DayID = $DAYID;
	$Daynam = $DAYNAM;
	$SYearID = $SYEARID;
	$SYearnam = $SYEARNAM;
	$SMonthID = $SMONTHID;
	$SMonthnam = $SMONTHNAM;
	$SDayID = $SDAYID;
	$SDaynam = $SDAYNAM;
	$EYearID = $EYEARID;
	$EYearnam = $EYEARNAM;
	$EMonthID = $EMONTHID;
	$EMonthnam = $EMONTHNAM;
	$EDayID = $EDAYID;
	$EDaynam = $EDAYNAM;
	$RankID = $RANKID;
	$Ranknam = $RANKNAM;
	$SHour = $SHOUR;
	$SMin = $SMIN;
	$SSec = $SSEC;
	$EHour = $EHOUR;
	$EMin = $EMIN;
	$ESec = $ESEC;
	$MailtypeID = $MAILTYPEID;
	$Mailtypenam = $MAILTYPENAM;
	$MonsyuID = $MONSYUID;
	$MakmembID = $MAKMEMBID;
	$DtjanruID = $DTJANRUID;
	$Dtjanrunam = $DTJANRUNAM;
	$MgzID = $MGZID;
	$Melmagnam = $MELMAGNAM;
	$Simei = $SIMEI;
	$Hksyuki = $HKSYUKI;
	$Bigmsg = $BIGMSG;
	$Mgzimg = $MGZIMG;
	$Mgzset = $MGZSET;
	$Hksyuki = $HKSYUKI;
	$Url = $URL;
	$Hkmon = $HKMON;
	$Hktue = $HKTUE;
	$Hkweb = $HKWEB;
	$Hkthu = $HKTHU;
	$Hkfri = $HKFRI;
	$Hksat = $HKSAT;
	$Hksun = $HKSUN;
	$AdjanruID = $ADJANRUID;
	$Adjanrunam = $ADJANRUNAM;
	$AdcontID = $ADCONTID;
	$Adcontnam = $ADCONTNAM;
	$UmaID = $UMAID;
	$Umanam = $UMANAM;
	$Umawin = $UMAWIN;
	$UmatypeID = $UMATYPEID;
	$Umatypenam = $UMATYPENAM;
	$UmalvID = $UMALVID;
	$Umalvnam = $UMALVNAM;
	$UmaID2 = $UMAID2;
	$WezID = $WEZID;
	$Weznam = $WEZNAM;
	$BabID = $BABID;
	$Babnam = $BABNAM;
	$KyoriID = $KYORIID;
	$Kyorinam = $KYORINAM;
	$Keibanam = $KEIBANAM;
	$KeibalaceID = $KEIBALACEID;
	$UmaconID = $UMACONID;
	$Umaconnam = $UMACONNAM;
	$Umajyuni = $UMAJYUNI;
	$Umasou = $UMASOU;
	$Umakitaisu = $UMAKITAISU;
	$Umakitaioz = $UMAKITAIOZ;
	$Umakitaioz2 = $UMAKITAIOZ2;
	$Umakitaigp = $UMAKITAIGP;
	$Umasouplus = $UMASOUPLUS;
	$UID = $UID;
	$Fidkitaigp = $FIDKITAIGP;
	$age = $age;
	$adspd = $adspd;

	$Strymd = $STRYMD;
	$Endymd = $ENDYMD;

	$ClkmgzID = $CLKMGZID;

	if (strlen($OyamembID)== 0) {
		$OyamembID = $o;
	}
	if (strlen($AdpmembID)== 0) {
		$AdpmembID = $a;
	}
	if (strlen($NetID)== 0) {
		$NetID = $n;
	}
	if (strlen($MembID)== 0) {
		$MembID = $as;
	}
	if (strlen($UID)== 0) {
		$UID = $u;
	}


}




////////////////////////////////////////////////////////////////////////////////////
//  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
//
//	引数 IN   $PistrMEMBID
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function CHK_ANMMEMB() {


	$InputErrMsg3="";
	//メンバーＩＤのチェック
	//SQL_CHK_6010_MEMBID();
	SQL_CHK_6010_MEMBIDNKYYMDNKYTIM();
	if ($intRet == 0){
	//メンバー該当なし
		$InputErrMsg1 = "ユーザーIDが見つかりません。";
		$InputErrMsg2 = "<br>※入力されたユーザーIDは登録されていないようです。";
		//$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = mysql_fetch_array($result);


       	$Email = $ref["EMAIL"];
       	$Hname = $ref["HNAME"];
       	$Login = $ref["LOGIN"];
       	$Membsts = $ref["MEMBSTS"];
       	$Gp = $ref["GP"];
       	$Vp = $ref["VP"];
       	//$AdrkenID = $ref["ADRKENID"];
       	$Imode = $ref["IMODE"];
       	//$SexID = $ref["SEXID"];

       	$Zenrank = $ref["ZENRANK"];
       	$Zengp = $ref["ZENGP"];
       	$Oldrank = $ref["OLDRANK"];
       	$Oldgp = $ref["OLDGP"];
       	$Nowrank = $ref["NOWRANK"];
       	$Nowgp = $ref["NOWGP"];

}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
//
//	引数 IN   $PistrMEMBID
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function CHK_MAILMEMB() {


	$InputErrMsg3="";
	//メンバーＩＤのチェック
	//SQL_CHK_6610_KENMEMBID();
	SQL_CHK_6630_INMEMBIDNKYYMDNKYTIM();
	if ($intRet == 0){
	//メンバー該当なし
		$InputErrMsg1 = "IDが見つかりません。";
		$InputErrMsg2 = "※入力されたIDは登録されていないようです。";
		//$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = mysql_fetch_array($result);


       	$Email = $ref["EMAIL"];
       	$Simei = $ref["SIMEI"];
       	$Login = $ref["LOGIN"];
       	$Inmembsts = $ref["INMEMBSTS"];

}


////////////////////////////////////////////////////////////////////////////////////
//  メンバーが有効でない旨のメッセージを表示する  1999.12.02
//
//	引数 IN   $PistrMEMBSTS メンバーｽﾃｰﾀｽ
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function CHK_ANMMEMBSTSCHK() {

	$PistrMEMBSTS = $Membsts;
	
	if ($PistrMEMBSTS == $PCMEMBSTS_10){
	//有効なとき

	}
	else if ($PistrMEMBSTS == $PCMEMBSTS_30){
		$InputErrMsg3 = "";
		$InputErrMsg1 = "メンバー解約済みです。";
		$InputErrMsg2 = "";
		DSP_INPUTERRMSG();
	}
	else if ($PistrMEMBSTS == $PCMEMBSTS_40){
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



////////////////////////////////////////////////////////////////////////////////////
//  エラーメッセージを印字する  1999.10.16
//
//	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
//	引数 OUT  なし
//	
//	備考	エラーメッセージを印字
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function DSP_INPUTERRMSG() {

	echo "Content-type: text/html\n\n";

	echo "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	echo "<html><!-- InstanceBegin template=\"/Templates/mtmpfree.dwt\" codeOutsideHTMLIsLocked=\"false\" -->\n";
	echo "<head>\n";
	echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	echo "<meta name=\"description\" content=\"当たり放題懸賞！厳選サンプルツール集！i-mode対応のゲームツクル君が大人気！フリーウェアツールが満載！専用サーバ！ドメイン取得！フリーウェア満載。\">\n";
	echo "<meta name=\"keywords\" content=\"専用サーバ,当たる,懸賞,サンプルツール,ツクル君,競馬,ケイバデン,ギャンブル大帝,ネットコネクション,バーチャルコネクション,アイネットマコト,鶴丸誠,まこりん,プレゼント,コミュニケーション,悩み,デベロッパーツール,厳選サンプルツール集,探し物,コミュニケーション,悩み,病気,人間関係,仕事,開発,インターネット,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
	echo "\n";
	echo "		<style media=\"screen\" type=\"text/css\">\n";
	echo "  <!--\n";
	echo "body { color: black; font-size: 12px ;}\n";
	echo "td { color: black; font-size: 12px ;}\n";
	echo "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	echo "a:hover { color: //FF0000; font-size: 12px; text-decoration: underline ;}\n";
	echo "body {\n";
	echo "    scrollbar-arrow-color: //FFFFFF;\n";
	echo "    scrollbar-highlight-color: //FFFFFF;\n";
	echo "    scrollbar-shadow-color: //FFFFFF;\n";
	echo "    scrollbar-base-color: //6633FF;\n";
	echo "    scrollbar-face-color: //6633FF;\n";
	echo "     }\n";
	echo "  -->\n";
	echo "</style>\n";
	echo "<style type=\"text/css\">\n";
	echo "<!--\n";
	echo ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: //9999FF; background-color: //FFFFFF}\n";
	echo "-->\n";
	echo "</style>\n";
	echo "\n";
	echo "<!-- InstanceBeginEditable name=\"doctitle\" -->\n";
	echo "<title>バーチャルコネクション：広告</title>\n";
	echo "<!-- InstanceEndEditable --><!-- InstanceBeginEditable name=\"head\" --><!-- InstanceEndEditable -->\n";
	echo "</head>\n";
	echo "\n";
	echo "<body >\n";
	echo "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
	echo "  <tr bgcolor=\"//6633CC\"> \n";
	echo "    <td align=\"left\" valign=\"top\"> \n";
	echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"//6633CC\">\n";
	echo "        <tr bgcolor=\"//009900\"> \n";
	echo "          <td width=\"100%\" height=\"49\" bgcolor=\"//9966FF\"><img src=\"images/vcon.gif\" width=\"300\" height=\"50\"><img src=\"images/youkoso.gif\" width=\"280\" height=\"37\"><img src=\"images/head2.gif\" width=\"300\" height=\"50\"></td>\n";
	echo "        </tr>\n";
	echo "      </table>\n";
	echo "    </td>\n";
	echo "  </tr>\n";
	echo "  <tr align=\"center\" valign=\"middle\" bgcolor=\"//009900\"> \n";
	echo "    <td height=\"100%\" bgcolor=\"//9966FF\"> \n";
	echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
	echo "        <tr>\n";
	echo "          <td align=\"center\" width=\"100%\"> <br>\n";
	echo "            <table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"//FFFFFF\" height=\"90%\">\n";
	echo "              <tr> \n";
	echo "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	echo "                <td>  </td>\n";
	echo "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	echo "              </tr>\n";
	echo "              <tr> \n";
	echo "                <td>  </td>\n";
	echo "                <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\"><!-- //BeginEditable \"body\" -->\n";
	echo "                  <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"2\">\n";
	echo "                    <tr>\n";
	echo "                      <td align=\"center\" valign=\"middle\"><img src=\"images/tukururikimi2.gif\" width=\"113\" height=\"76\"><img src=\"images/err.gif\" width=\"300\" height=\"145\"><br>\n";
	echo "                      <br>\n";
	echo "                      <strong><font color=\"//FF0000\" size=\"4\">$InputErrMsg1$InputErrMsg2$InputErrMsg3<br>\n";
	echo "                      <br>\n";
	echo "                      </font></strong><br>\n";
	echo "                                <input type=\"button\" name=\"B1\" value=\"戻る\"\n";
	echo "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color://000000;border:1 solid //6633FF; background-color://9966FF; color://FFFFFF\"\n";
	echo "onClick=history.go(-1)\n";
	echo ">\n";
	echo "</td>\n";
	echo "                    </tr>\n";
	echo "                  </table>\n";
	echo "                  \n";
	echo "        <!-- //EndEditable --></td>\n";
	echo "                <td>  </td>\n";
	echo "              </tr>\n";
	echo "              <tr> \n";
	echo "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c1.gif\" width=\"25\" height=\"25\"></td>\n";
	echo "                <td>  </td>\n";
	echo "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c2.gif\" width=\"25\" height=\"25\"></td>\n";
	echo "              </tr>\n";
	echo "            </table>\n";
	echo "          </td>\n";
	echo "        </tr>\n";
	echo "      </table>\n";
	echo "    </td>\n";
	echo "  </tr>\n";
	echo "  <tr bgcolor=\"//6633CC\"> \n";
	echo "    <td align=\"left\" valign=\"bottom\"> \n";
	echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	echo "        <tr bgcolor=\"//009900\"> \n";
	echo "          <td width=\"100%\" bgcolor=\"//9966FF\">\n";
	echo "<table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	echo "  <tr > \n";
	echo "    <td><font color=\"//FFFFFF\" size=\"2\">「バーチャルコネクション」の注意点</font></td>\n";
	echo "  </tr>\n";
	echo "  <tr > \n";
	echo "    <td> <font size=\"2\" color=\"//00FFFF\">●バーチャルコネクションは、エンターテイメントをお楽しみいただきながら、賞品を争奪していただくサービスです。どうぞ、お気軽にお楽しみください。なお、バーチャルコネクションは、アイネットマコトにより広告収益をベースに運営しております。 \n";
	echo "      </font></td>\n";
	echo "  </tr>\n";
	echo "</table>\n";
	echo "        <img src=\"images/futa.gif\" width=\"650\" height=\"50\">        <br>\n";
	echo "</td>\n";
	echo "        </tr>\n";
	echo "      </table>\n";
	echo "    </td>\n";
	echo "  </tr>\n";
	echo "</table>\n";
	echo "</body>\n";
	echo "<!-- InstanceEnd --></html>\n";

	
	exit;

}


////////////////////////////////////////////////////////////////////////////////////
//  エラーメッセージを印字する  1999.10.16
//
//	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
//	引数 OUT  なし
//	
//	備考	エラーメッセージを印字
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function ISD_INPUTERRMSG() {

	echo "Content-type: text/html\n\n";

	echo "<html>\n";
	echo "\n";
	echo "<head>\n";
	echo "<meta http-equiv=\"Content-Language\" content=\"ja\">\n";
	echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	echo "<meta name=\"GENERATOR\" content=\"Microsoft FrontPage 4.0\">\n";
	echo "<meta name=\"ProgId\" content=\"FrontPage.Editor.Document\">\n";
	echo "<title>VCON</title>\n";
	echo "</head>\n";
	echo "\n";
	echo "<body>\n";
	echo "\n";
	echo "エラーメッセージ<br>\n";
	echo "$InputErrMsg1$InputErrMsg2$InputErrMsg3\n";

	//echo "<a href=\"\">戻る</a><br>\n";

	echo "</body> \n";
	echo " \n";
	echo "</html> \n";


	
	exit;

}



////////////////////////////////////////////////////////////////////////////////////
//  工事中メッセージを印字する  1999.11.30
//
//	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
//	引数 OUT  なし
//	
//	備考	工事中メッセージを印字
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function DSP_CREATEMSG() {


	echo "Content-type: text/html\n\n";

	echo "<HTML>\n";
	echo "<HEAD>\n";
	echo "<TITLE>工事中</TITLE>\n";
	echo "<SCRIPT language=JavaScript>\n";
	echo "<!--\n";
	echo "function doIt(stcall,act)\n()";
	echo "{\n";
	echo "	document.Form.Action.value = act;\n";
	echo "	document.Form.SC.value = stcall;\n";
	echo "	document.Form.submit();\n";
	echo "}\n";
	echo "//-->\n";
	echo "</SCRIPT>\n";
	echo "</HEAD>\n";
	echo "<body text=//000000  bgcolor=//FFFFFF>\n";
	echo "<FORM ACTION=CM.CGI   METHOD = POST NAME=Form>\n";
	echo "<INPUT TYPE=hidden NAME=Action>\n";
	echo "<INPUT TYPE=hidden NAME=SC >\n";

	echo "<table border=0 width =600  bgcolor=//FFFFFF>\n";
	echo "<tr><td>\n";
	echo "<table border=0 width =600 height=300 >\n";
	echo "<tr><td valign=top>\n";
	echo "</td>\n";
	echo "</tr>\n";
	echo "<tr>\n";
	echo "<td valign=top>\n";

	echo "<table width =300 border=0 >\n";
	echo "<tr rowspan=6>\n";
	echo "<tr><td>\n";
	echo "<h1>\n";
	echo "■　工事中情報　■\n";
	echo "</h1>\n";
	echo "</td></tr>\n";
	echo "<tr><td>\n";
	echo "<h2>大変、ご迷惑をおかけいたしております。</h2>\n";
	echo "<h2>現在、開発中です。</h2>\n";
	echo "<h2>どうぞ、ごきたいくださいませ。</h2>\n";
	echo "</td></tr>\n";

	echo "<tr><td colspan=2>\n";
	echo "<p align=center>\n";
	echo "<!--\n";
	echo "<INPUT TYPE=button NAME=Add VALUE=了解 onClick=doIt('MEMBINS','')>\n";
	echo "//-->\n";
	echo "</p>\n";
	echo "</td></tr>\n";


	echo "</tr>\n";
	echo "</table>\n";
	echo "<br clear= all>\n";

	echo "</td>\n";
	echo "</tr>\n";
	echo "</table>\n";

	echo "<HR SIZE=1 color=//000000>\n";

	echo "<p align=center> |　戻るには、ブラウザのＢａｃｋで戻ってください。|</p>\n";
	echo "</td></tr>\n";
	echo "</table>\n";

	echo "</body>\n";
	echo "</HTML>\n";
	
	exit;

}














////////////////////////////////////////////////////////////////////////////////////
//  種別の項目を取得する  1999.10.18
//
//	引数 IN   $PiSbtID
//	引数 OUT  $PiSbtname
//	
//	備考	
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function GET_SBTIDMSG() {

$PiSbtname='';

	if ($PiSbtID == '0001'){
		$PiSbtname = "実技";
	}
	else if ($PiSbtID == '0002') {
		$PiSbtname = "選択";
	}
	else if ($PiSbtID == '0003') {
		$PiSbtname = "資料";
	}
	else {
		$PiSbtname = "無効";
	}
}


////////////////////////////////////////////////////////////////////////////////////
//  ｽﾃｰﾀｽの項目を取得する  1999.12.02
//
//	引数 IN   $PistrMEMBSTS
//	引数 OUT  $PistrMEMBSTSNAME
//	
//	備考	
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function GET_MEMBSTSMSG() {

$PistrMEMBSTSNAME='';

	if ($PistrMEMBSTS == $PCMEMBSTS_10){
		$PistrMEMBSTSNAME = "有効";
	}
	else if ($PistrMEMBSTS == $PCMEMBSTS_30) {
		$PistrMEMBSTSNAME = "解約";
	}
	else {
		$PistrMEMBSTSNAME = "無効";
	}
}




////////////////////////////////////////////////////////////////////////////////////
//  左側の空白をカットする  2000.01.28
//
//	引数 IN   $PistrTRIMSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_LTRIMSTR() {


	$Strs=0;
	$c=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=strlen($PistrTRIMSTR);	
	while(1){

		$c++;
		if ($Maxlen<$c){
			break;
		}
		$Str1=substr($PistrTRIMSTR,$c-1,1);
		if ($Str1 == ' '  ){
			$Strs++;
		}else{

			$Str1=substr($PistrTRIMSTR,$c-1,2);
			if($Str1 == '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,$Strs,$Maxlen);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}


////////////////////////////////////////////////////////////////////////////////////
//  右側の空白をカットする  2000.01.28
//
//	引数 IN   $PistrTRIMSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_RTRIMSTR() {


	$Strs=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=strlen($PistrTRIMSTR);	
	$c=$Maxlen;
	while(1){

		$c--;
		if (0>$c){
			break;
		}
		$Str1=substr($PistrTRIMSTR,$c,1);
		if ($Str1 == ' ' or $Str1 == '　'){
			$Strs++;
		}else{
			$Str2=substr($PistrTRIMSTR,$c,2);
			if($Str2 == '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,0,$Maxlen-$Strs);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}





////////////////////////////////////////////////////////////////////////////////////
//  タグ文字に変換する  2000.03.24
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_TAGSTR() {



//	$PistrTAGSTR=~ s/&/&amp;/ig;
//	$PistrTAGSTR=~ s/"/&quot;/ig;
//	$PistrTAGSTR=~ s/</&lt;/ig;
//	$PistrTAGSTR=~ s/>/&gt;/ig;
//	$PistrTAGSTR=~ s/\n/<br>/ig;


	
}


////////////////////////////////////////////////////////////////////////////////////
//  タグ文字に変換する  2000.03.24
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_TAGSTR2() {



//	$PistrTAGSTR2=~ s/&/&amp;/ig;
//	$PistrTAGSTR2=~ s/"/&quot;/ig;
//	$PistrTAGSTR2=~ s/</&lt;/ig;
//	$PistrTAGSTR2=~ s/>/&gt;/ig;
//	$PistrTAGSTR2=~ s/ /&nbsp;/ig;
//	$PistrTAGSTR2=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
//	$PistrTAGSTR2=~ s/\n/<br>/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  シングルクォーテーションを文字列として認識させる  2000.01.31
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_SINGQSTR() {

//	$PistrSINGQSTR=~ s/\\/\\\\/ig;
//
//	$PistrSINGQSTR=~ s/'/\\'/ig;
//	$PistrSINGQSTR=~ s/"/&quot;/ig;
//	//$PistrSINGQSTR=~ s/"/&quot;/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  シングルクォーテーションを文字列として認識させる  2000.01.31
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_SINGQSTR2() {

//	$PistrSINGQSTR2=~ s/\\/\\\\/ig;
//	$PistrSINGQSTR2=~ s/'/\\'/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  シングルクォーテーションを文字列として認識させる  2000.01.31
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_SPCSTR() {


//	$PistrSPCSTR=~ s/ /%20/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  シングルクォーテーションを文字列として認識させる  2000.01.31
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_TAGBAKESTR() {


//	$PistrTAGBAKESTR=~ s/&/&amp;/ig;
//	$PistrTAGBAKESTR=~ s/</&lt;/ig;
//	$PistrTAGBAKESTR=~ s/>/&gt;/ig;
//	$PistrTAGBAKESTR=~ s/"/&quot;/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  タグ文字に変換する  2000.03.24
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_TAGSTR7() {



//	$PistrTAGSTR7=~ s/&/&amp;/ig;
//	$PistrTAGSTR7=~ s/"/&quot;/ig;
//	$PistrTAGSTR7=~ s/</&lt;/ig;
//	$PistrTAGSTR7=~ s/>/&gt;/ig;
//	$PistrTAGSTR7=~ s/\n/\\n/ig;

	
}




////////////////////////////////////////////////////////////////////////////////////
//  ダブルクォーテーションをはずす  2000.03.24
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_DQKSTR() {



//	$PistrDQKSTR=~ s/"//ig;
//	$PistrDQKSTR=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}



////////////////////////////////////////////////////////////////////////////////////
//  ダブルクォーテーションをはずす  2000.03.24
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_DQKSTR2() {



//	$PistrDQKSTR2=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}



////////////////////////////////////////////////////////////////////////////////////
//  シングルクォーテーションを文字列として認識させる  2000.01.31
//
//	引数 IN   $PistrSINGQSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_MELMAGXSTR() {

//	$PistrMELMAGXSTR =~ s/\\/\\\\/ig;

//	$PistrMELMAGXSTR =~ s/'/\\'/ig;
//	$PistrMELMAGXSTR =~ s/&/&amp;/ig;
//	$PistrMELMAGXSTR =~ s/</&lt;/ig;
//	$PistrMELMAGXSTR =~ s/>/&gt;/ig;
//	$PistrMELMAGXSTR =~ s/"/&quot;/ig;

//	//$PistrMELMAGXSTR =~ s/"/&quot;/ig;


	
}



////////////////////////////////////////////////////////////////////////////////////
//  数値をカンマ編集する  2000.02.14
//
//	引数 IN   $PistrNUMCONMA 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_NUMCONMA() {


	//$PistrNUMCONMA = sprintf("%10.2f",$PistrNUMCONMA);
	//COV_NUMCONMA = 1 while s/(\d)(\d\d\d)(?!\d)/$1,$2/g;

//	local($_) = @_;
//	1 while s/(.*\d)(\d\d\d)/$1,$2/;
//	$_;
	
}



////////////////////////////////////////////////////////////////////////////////////
//  小数第２位の数値する  2000.01.28
//
//	引数 IN   $PistrTRIMSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_NUMSYO() {


//	$PistrNUMSYO = sprintf("%10.2f",$PistrNUMSYO);

	
}



////////////////////////////////////////////////////////////////////////////////////
//  小数以下四捨五入の数値する  2000.02.28
//
//	引数 IN   $PistrTRIMSTR 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_NUMSIYA() {


//	$PistrNUMSIYA = sprintf("%d",$PistrNUMSIYA);
	
}



////////////////////////////////////////////////////////////////////////////////////
//  指定した日付と時刻を取得する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_DATE() {


//	//指定した時刻を取得する
//	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDDATE*24+9)*60*60);
//	$cyear += 1900;
//	$cyear = substr($cyear+10000,1,4);
//	$cmon = substr($cmon+100+1,1,2);
//	$cmday = substr($cmday+100,1,2);
//	$chour = substr($chour+100,1,2);
//	$cmin = substr($cmin+100,1,2);
//	$csec = substr($csec+100,1,2);
//    	$CTrkymd = $cyear.$cmon.$cmday;
//    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}


////////////////////////////////////////////////////////////////////////////////////
//  指定した日付と時刻を取得する  2000.02.14
//
//	引数 IN   $PistrADDTIME 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_TIME() {


//	//指定した時刻を取得する
//	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDTIME+9)*60*60);
//	$cyear += 1900;
//	$cyear = substr($cyear+10000,1,4);
//	$cmon = substr($cmon+100+1,1,2);
//	$cmday = substr($cmday+100,1,2);
//	$chour = substr($chour+100,1,2);
//	$cmin = substr($cmin+100,1,2);
//	$csec = substr($csec+100,1,2);
//    	$CTrkymd = $cyear.$cmon.$cmday;
//    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}









////////////////////////////////////////////////////////////////////////////////////
//  数字から暗号キーワードを取得する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_NUMTOANGO() {


	//改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($PistrNUMTOANGO);

	$Numtoango="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrNUMTOANGO,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//暗号化
		if ($SStr == '0'){
			$SStr=$PC_ANGO_00;
		}else if ($SStr == '1'){
			$SStr=$PC_ANGO_01;
		}else if ($SStr == '2'){
			$SStr=$PC_ANGO_02;
		}else if ($SStr == '3'){
			$SStr=$PC_ANGO_03;
		}else if ($SStr == '4'){
			$SStr=$PC_ANGO_04;
		}else if ($SStr == '5'){
			$SStr=$PC_ANGO_05;
		}else if ($SStr == '6'){
			$SStr=$PC_ANGO_06;
		}else if ($SStr == '7'){
			$SStr=$PC_ANGO_07;
		}else if ($SStr == '8'){
			$SStr=$PC_ANGO_08;
		}else if ($SStr == '9'){
			$SStr=$PC_ANGO_09;
		}else {
		//失敗
			$SStr='x';
//			exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	

	$PistrNUMTOANGO=$Numtoango;

}



////////////////////////////////////////////////////////////////////////////////////
// 暗号キーワードから数字を取得する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_ANGOTONUM() {


	//改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($PistrANGOTONUM);

	$Angotonum="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrANGOTONUM,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//複合化
		if ($SStr == $PC_ANGO_00){
			$SStr='0';
		}else if ($SStr == $PC_ANGO_01){
			$SStr='1';
		}else if ($SStr == $PC_ANGO_02){
			$SStr='2';
		}else if ($SStr == $PC_ANGO_03){
			$SStr='3';
		}else if ($SStr == $PC_ANGO_04 or $SStr == '%'){
			$SStr='4';
		}else if ($SStr == $PC_ANGO_05){
			$SStr='5';
		}else if ($SStr == $PC_ANGO_06){
			$SStr='6';
		}else if ($SStr == $PC_ANGO_07){
			$SStr='7';
		}else if ($SStr == $PC_ANGO_08){
			$SStr='8';
		}else if ($SStr == $PC_ANGO_09){
			$SStr='9';
		}else {
		//失敗
			$SStr='x';
//			exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	$PistrANGOTONUM=$Angotonum;

}




////////////////////////////////////////////////////////////////////////////////////
// ロードアベレージを取得する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function GET_LOADAVE() {




//use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	//ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=strlen($load_average);


	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){
			break;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 == 'load average:' ){

			$Spoint=$Spoint+11;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					break;
				}

				if ($SStr == ',' ){
					break;
				}
				$Spoint=$Spoint+$SLength;
				$SStr=substr($load_average,$Spoint,1);
				
				$ld_ave1 .= $SStr;

			}

		}
	
	}	

	$ld_ave = $ld_ave1;
	$ld_ave = $ld_ave + 0;

	//print "ロードアベレージは、$ld_ave です。<br>\n";


}



////////////////////////////////////////////////////////////////////////////////////
// 接続が込み合っているを表示する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function DSP_IMODECHK() {

	$Browservir = $ENV{"HTTP_USER_AGENT"};

//	if ( $Browservir =~ /Mozilla/ ) {
//	//}else{
//		echo "Content-type: text/html\n\n";
//		echo "<HTML>\n";
//		echo "<HEAD>\n";
//		echo "<TITLE>携帯からのみご利用できます。</TITLE>\n";
//		echo "<body>\n";
//		echo "<center>\n";
//		echo "携帯以外の端末（ＰＣ）からのサービスは、受けられません。<br>\n";
//		echo "ご了承ください。<br>\n";
//		echo "<br>\n";
//		echo "<hr>\n";
//		echo "<font size=2 color=//FF0000>※ＰＣからご利用したい場合は、<a href=\"$PCHOME_10\">$PCHOME_10</a> からお願いします。</font><br>\n";
//		echo "</center>\n";
//		echo "</body>\n";
//		echo "</HTML>\n";
//		exit;
//
//	}


}


////////////////////////////////////////////////////////////////////////////////////
// 接続が込み合っているを表示する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function DSP_CONNECT() {

	echo "Content-type: text/html\n\n";
	echo "<HTML>\n";
	echo "<HEAD>\n";
	echo "<TITLE>接続が込み合っています。しばらくおまちください</TITLE>\n";
	echo "<meta http-==uiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	echo "</HEAD>\n";
	echo "<body>\n";
	echo "<center>\n";
	echo "只今、接続が混雑しています。<br>\n";
	echo "もうしばらくして接続してください。<br>\n";
	echo "<br>\n";
	echo "<hr>\n";
	echo "<font size=2 color=//FF0000>※もうしばらくしてブラウザの「更新」ボタンを押していただくと再開が可能\です。</font><br>\n";
	echo "</center>\n";
	echo "</body>\n";
	echo "</HTML>\n";
exit;

}



////////////////////////////////////////////////////////////////////////////////////
// 接続が込み合っているを表示する  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function DSP_CONNECTM() {

	echo "Content-type: text/html\n\n";
	echo "<HTML>\n";
	echo "<HEAD>\n";
	echo "<TITLE>ただ今メンテナンス中です。しばらくおまちください</TITLE>\n";
	echo "<meta http-==uiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	echo "</HEAD>\n";
	echo "<body>\n";
	echo "<center>\n";
	echo "只今、サーバーメンテナンスをしています。<br>\n";
	echo "もうしばらくして接続してください。<br>\n";
	echo "<br>\n";
	echo "<hr>\n";
	echo "<font size=2 color=//FF0000>※ご迷惑をおかけいたしております。サーバーのメンテナンスが完了するまでお待ちください。</font><br>\n";
	echo "</center>\n";
	echo "</body>\n";
	echo "</HTML>\n";
exit;

}





////////////////////////////////////////////////////////////////////////////////////
// Base64エンコード  2000.02.14
//
//	引数 IN   $PistrADDDATE 文字列
//	引数 OUT  なし
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function COV_ENCSUBJECT() {
//	my($String) = @_;
//	&jcode::convert(\$String, "euc");
//	my($Base64Table) = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.
//	                      'abcdefghijklmnopqrstuvwxyz'.
//	                      '0123456789+/';
//	my($chunk, $ByteChunk, $PackedByteChunk, $DecimalNum, $EncodedString);
//	my($SplitedWord, @SplitedWordList, $i, $Byte, $Buff);
//	my($KI) = 0;
//	my($KO) = 0;
//	my($CharNum) = 0;
//	my($CharType) = 0;
//	my($LineLength) = 0;
//	my($CharEndFlag) = 1;
//	if($String =~ /[^a-zA-Z0-9\!\"\//\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\/\^\_\~ ]/) {
//		$i = 0;
//		@SplitedWordList = ();
//		while($i < strlen($String)) {
//			$Byte = substr($String, $i, 1);
//			if($Byte =~ /[\x8E\xA1-\xFE]/) {
//				unless($CharType == 'K') {$KI ++;}
//				$CharType = 'K';
//				if($CharEndFlag) {
//					$CharEndFlag = 0;
//				} else {
//					$CharEndFlag = 1;
//				}
//			} else {
//				if($CharType == 'K') {$KO ++;}
//				$CharType = 'A';
//				$CharEndFlag = 1;
//			}
//			$Buff .= $Byte;
//			$CharNum += 1;
//			$LineLength = 27 + ($CharNum*4/3) + (($KI+$KO)*4) + 2;
//			if($CharType == 'K') {$LineLength += 4;}
//			if($CharEndFlag && $LineLength>=70) {
//				&jcode::convert(\$Buff, "jis");
//				push(@SplitedWordList, $Buff);
//				$Buff = '';
//				$CharNum = 0;
//				$CharType = 0;
//				$KI = 0;
//				$KO = 0;
//			}
//			$i ++;
//		}
//		&jcode::convert(\$Buff, "jis");
//		push(@SplitedWordList, $Buff);
//
//		for $SplitedWord (@SplitedWordList) {
//			$EncodedString .= '=?ISO-2022-JP?B?';
//			$BitStream = unpack("B*", $SplitedWord);
//			$i = 0;
//			while($chunk = substr($BitStream, $i*6, 6)) {
//				unless(strlen($chunk) == 6) {
//					$chunk = pack("B6", $chunk);
//					$chunk = unpack("B6", $chunk);
//				}
//				$ByteChunk = sprintf("%08d", $chunk);
//				$PackedByteChunk = pack("B8", $ByteChunk);
//				$DecimalNum = unpack("C", $PackedByteChunk);
//				$EncodedString .= substr($Base64Table, $DecimalNum, 1);
//				$i++;
//			}
//			if(strlen($SplitedWord) % 3 == 1) {
//				$EncodedString .= '==';
//			} else if(strlen($SplitedWord) % 3 == 2) {
//				$EncodedString .= '=';
//			}
//			$EncodedString .= '?='."\n ";
//		}
//		$EncodedString =~ s/\n $//;
//	} else {
//		$EncodedString = $String;
//	}
//	return $EncodedString;

}


?>
