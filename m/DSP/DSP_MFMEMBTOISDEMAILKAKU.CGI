#!/usr/local/bin/perl
##########################################
#  ネットコネクション表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBTOISDEMAILKAKU {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();


	$TOMembID=$AC;

	$PistrTRIMSTR = $Mailtitle;
	COV_TRIMSTR();
	$Mailtitle=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mailfrom;
	COV_TRIMSTR();
	$Mailfrom=$PistrTRIMSTR;

	$PistrTRIMSTR = $Melmagx;
	COV_TRIMSTR();
	$Melmagx=$PistrTRIMSTR;



	$PistrTAGSTR = $Mailtitle;
	COV_TAGSTR();
	$TMailtitle=$PistrTAGSTR;

	$PistrTAGSTR = $Mailfrom;
	COV_TAGSTR();
	$TMailfrom=$PistrTAGSTR;

	$PistrTAGSTR2 = $Melmagx;
	COV_TAGSTR2();
	$TMelmagx=$PistrTAGSTR2;

	if (length($Melmagx) > 200 ) {
		$InputErrMsg1 = "ご相手は、$PCKANKYONAM_10のお客様です。文字数に制限があります。";
		DSP_INPUTERRMSG();
	}




	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";

	print "<title>ネットコネクション メール交換ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"お得な\">\n";
	print "<meta name=\"keywords\" content=\"開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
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

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=\"AC\" VALUE =\"$TOMembID\">\n";
	print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MFMEMBTOISDEMAILOK\" >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

##メールマガジン内容
	print "	<INPUT TYPE=hidden NAME=MAILTITLE value=\"$Mailtitle\" >\n";
	print "<input type=\"hidden\" name=\"MAILFROM\" size=\"60\" value=\"$Mailfrom\"> \n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX\" value=\"$Melmagx\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ネットコネクション メール交換ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\">また、ＶＣＯＮネットコネクションサービスによって、メールアドレスを明かすことなく、メールの送受信が可能\です。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">お客様のプライバシーをお守りするシステムです。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">このため、メール交換は、ＶＣＯＮのネットコネクションメニューから行うようお願いいたします。<br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";



	print "        <hr>\n";
	print "        <blockquote> \n";


	print "              <table width=\"600\" border=\"0\" > \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#CCFFFF\" >件名</td>\n";
	print "                  <td width=\"85%\" bgcolor=\"#66CCFF\" > \n";
	print "                    $TMailtitle\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#CCFFFF\" >Fromメールアドレス</td>\n";
	print "                  <td width=\"85%\" bgcolor=\"#66CCFF\" > \n";
	print "                    $TMailfrom\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" > \n";
	print "                    <p>  メール内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br></font></p>\n";
	print "                  </td>\n";

	print "                  <td bgcolor=\"#00CCCC\"> <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";


	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";

	print "                </tr>\n";


	print "              </table> \n";

	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	#print "                        <input type=\"submit\" name=\"Submitm2\" value=\"送信 確定\"  onClick=doIt('DSP_MFMEMBTOISDEMAILOK','".$TOMembID."')>\n";
	print "                        <input type=\"submit\" name=\"Submitm2\" value=\"送信 確定\"  >\n";
	print "            <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Copyright(c)2000Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

