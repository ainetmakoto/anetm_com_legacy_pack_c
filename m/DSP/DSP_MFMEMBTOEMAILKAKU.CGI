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
sub DSP_MFMEMBTOEMAILKAKU {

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
	print "	<INPUT TYPE=hidden NAME=\"AC\" VALUE =\"$TOMembID\">\n";
	print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MFMEMBTOEMAILOK\" >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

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
	print "                  <td width=\"15%\"  >件名</td>\n";
	print "                  <td width=\"85%\"  > \n";
	print "                    $TMailtitle\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"15%\"  >Fromメールアドレス</td>\n";
	print "                  <td width=\"85%\"  > \n";
	print "                    $TMailfrom\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td  > \n";
	print "                    <p>  メール内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br></font></p>\n";
	print "                  </td>\n";

	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";


	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";

	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td width=\"15%\"  >Ｅメール形式</td>\n";
	print "                  <td width=\"85%\"  > \n";

	SQL_CHK_6480_MAILTYPEIDALLORDERMAILTYPEID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SMailtypeID = $ref->{'MAILTYPEID'};
        	$SMailtypenam = $ref->{'MAILTYPENAM'};
		if ($SMailtypeID eq $MailtypeID ) {
			print "        		$SMailtypenam\n";
		}
		else {
			#print "        		<option value=$SAdrkenID>$SMailtypenam</option>\n";
		}
	}

	print "                  </td>\n";
	print "                </tr>\n";

	print "              </table> \n";

	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	#print "                        <input type=\"submit\" name=\"Submitm2\" value=\"送信 確定\"  onClick=doIt('DSP_MFMEMBTOEMAILOK','".$TOMembID."')>\n";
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
	print "      <p><font size=\"2\">Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

