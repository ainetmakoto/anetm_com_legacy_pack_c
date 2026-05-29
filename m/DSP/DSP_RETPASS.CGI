#!/usr/local/bin/perl
##########################################
#  パスワード通知表示  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_RETPASS {


	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";
	print "<title>パスワード通知ページ が終了いたしました。</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "\n";
	print "<meta name=\"description\" content=\"お得な\">\n";
	print "<meta name=\"keywords\" content=\"開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
	print "\n";
	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";
	print "\n";
	print "\n";
	print "</head>\n";
	print "\n";
	print "<body  onLoad=\"prndatetime();\" bgcolor=\"#FFFFFF\">\n";
	print "<table width=\"100%\" border=\"0\" height=\"65\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td colspan=\"2\" rowspan=\"2\">\n";
	print "<a href=\"index.htm\">\n";
	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	print "	<img src=$PCIMAGFILE/tittle2.gif width=90 height=30 border=0> HOME はここ\n";
	print "</a>\n";
	print "</td>\n";
	print "    <td width=\"3%\" height=\"40\" valign=\"top\"> \n";
	print "      <script language=JavaScript>\n";
	print "<!--\n";
	print "myLine = 8;                               // 乱数の数\n";
	print "myMes = new Array(                        // 画像の設定\n";
	print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 >\"\n";
	print ");\n";
	print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	print "document.write(myMes[myRnd]);             // タグを表示する\n";
	print "//-->\n";
	print "</script>\n";
	print "    </td>\n";
	print "    <td colspan=\"4\" height=\"40\" valign=\"top\"> \n";
	print "    </td>\n";
	print "    <td width=\"1%\" height=\"40\">　</td>\n";
	print "    <td width=\"28%\" height=\"40\"> \n";
	print "      <SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function prndatetime()\n";
	print "{\n";
	print "	youbi = new Array(\"日\",\"月\",\"火\",\"水\",\"木\",\"金\",\"土\");\n";
	print "	myDate = new Date();\n";
	print "	eyDate = new Date();\n";
	print "	jyDate = new Date();\n";
	print "\n";
	print "\n";
	print "	\n";
	print "	jisa=myDate.getTimezoneOffset()/60;\n";
	print "\n";
	print "	jyDate.setTime(myDate.getTime()+(jisa+9)*60*60*1000);\n";
	print "\n";
	print "	theJDate = jyDate.getDate();\n";
	print "	theJDay = youbi[jyDate.getDay()];\n";
	print "	theJFyear = jyDate.getFullYear();\n";
	print "	theJMonth = jyDate.getMonth() +1;\n";
	print "\n";
	print "	theJUTCH = jyDate.getHours();\n";
	print "	theJUTCM = jyDate.getMinutes();\n";
	print "	theJUTCS = jyDate.getSeconds();\n";
	print "\n";
	print "	theJUTCH = theJUTCH + 100;\n";
	print "	theJUTCM = theJUTCM + 100;\n";
	print "	theJUTCS = theJUTCS + 100;\n";
	print "\n";
	print "	theSTRJUTCH = new String(theJUTCH);\n";
	print "	theSTRJUTCM = new String(theJUTCM);\n";
	print "	theSTRJUTCS = new String(theJUTCS);\n";
	print "\n";
	print "	theJUTCH = theSTRJUTCH.substr(1,2);\n";
	print "	theJUTCM = theSTRJUTCM.substr(1,2);\n";
	print "	theJUTCS = theSTRJUTCS.substr(1,2);\n";
	print "\n";
	print "	eyDate.setTime(myDate.getTime()+(jisa+1)*60*60*1000);\n";
	print "\n";
	print "	theEDate = eyDate.getDate();\n";
	print "	theEDay = youbi[eyDate.getDay()];\n";
	print "	theEFyear = eyDate.getFullYear();\n";
	print "	theEMonth = eyDate.getMonth() +1;\n";
	print "\n";
	print "	theEUTCH = eyDate.getHours();\n";
	print "	theEUTCM = eyDate.getMinutes();\n";
	print "	theEUTCS = eyDate.getSeconds();\n";
	print "\n";
	print "\n";
	print "	jtime=\"\"+theJFyear+\"/\"+theJMonth+\"/\"+theJDate+\"/\"+\"(\"+theJDay+\")\"+theJUTCH+\":\"+theJUTCM+\":\"+theJUTCS;\n";
	print "\n";
	print "	etime=\"\"+theEFyear+\"/\"+theEMonth+\"/\"+theEDate+\"/\"+\"(\"+theEDay+\")\"+theEUTCH+\":\"+theEUTCM+\":\"+theEUTCS;\n";
	print "\n";
	print "\n";
	print "	document.Form2.JTIME.value=jtime;\n";
	print "\n";
	print "        an=navigator.appName;\n";
	print "        av=navigator.appVersion;\n";
	print "\n";
	print " if ((an.indexOf(\"Microsoft\")<0) ){\n";
	print "  document.Form2.JTIME.size=24;\n";
	print " }else{\n";
	print "  document.Form2.JTIME.size=30;\n";
	print " }\n";
	print "\n";
	print "  setTimeout(\"prndatetime()\",200);\n";
	print "\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "<br>\n";
	print "      <FORM NAME=Form2>\n";
	print "<center> <font color=#6633FF>Now:</font>\n";
	print "        <INPUT TYPE=text NAME=JTIME  size=38 \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
	print " >\n";
	print "</center>\n";
	print "      </FORM>\n";
	print "	<br>\n";
	print "\n";
	print "<br>\n";
	print "      　 </td>\n";
	print "  </tr>\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td width=\"3%\">　</td>\n";
	print "    <td width=\"9%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"reg.htm#NEWTRK\">新規登録</a></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"login.htm\">ログイン</a></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"info.htm#TAIKAI\">退会</a></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"info.htm\">お問い合わせ</a></font></td>\n";
	print "    <td width=\"1%\">　</td>\n";
	print "    <td width=\"28%\">　 </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	#print "<table width=\"100%\" border=\"0\" height=\"17\" cellpadding=\"0\" cellspacing=\"0\">\n";
	#print "  <tr> \n";
	#print "    <td>　</td>\n";
	#print "    <td>　</td>\n";
	#print "  </tr>\n";
	#print "</table>\n";

	print "<table width=\"100%\" border=\"0\" height=\"17\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr> \n";
	print "    <td><img src=images/sen1.gif ><br>\n";
	print "　</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<table width=\"100%\" border=\"0\" height=\"776\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr>\n";
	print "    <td width=\"29%\" valign=\"top\" height=\"596\"> \n";

	#print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#FFFFFF\">\n";
	#print "        <tr> \n";
	#print "          <td><font size=\"2\">●初めての方へ</font></td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	print "        <tr> \n";
	print "          <td><img src=$PCIMAGFILE/hajimete.gif></td>\n";
	print "        </tr>\n";
	print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"4\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"allhelp.htm\">○ＶＣＯＮってなーに？</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"kiyaku.htm\">○ご利用規約（守ってねっ）</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"reg.htm#NEWTRK\">○新規登録（無料）</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	print "        <tr> \n";
	print "          <td><img src=\"$PCIMAGFILE/sudeni.gif\"></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"4\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"login.htm\">●ログイン（ユーザールームへ）</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"info.htm\">○お問い合わせ</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"info.htm#TAIKAI\">○退会</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	print "        <tr> \n";
	print "          <td><img src=\"$PCIMAGFILE/vcnservice.gif\"></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"10\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"netcon.htm\">○ネットコネクション</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"game.htm\">○ゲーム(i-mode対応)</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"mgz.htm\">○ツクル君の独り言</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"gyan.htm\">○ギャンブル大帝</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"devtools.htm\">○デベロッパーツール満載！</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">  </td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><img src=$PCIMAGFILE/tittle2.gif >　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"22\">\n";
	print "        <tr>\n";
	print "          <td height=\"20\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "    <td width=\"10\" height=\"596\" bgcolor=\"#FFFFFF\">　</td>\n";
	print "    <td width=\"69%\" height=\"596\" valign=\"top\" bgcolor=\"#FFFFFF\"> \n";
	print "      <table width=\"75%\" border=\"0\" >\n";
	print "        <tr>\n";
	print "          <td height=\"1\">\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"96%\" border=\"0\" height=\"510\">\n";
	print "        <tr>\n";
	print "          <td valign=\"top\">\n";

	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"DSP_RETPASSOK\" >\n";


	print "          <center>\n";

	print "<b>パスワードを通知いたします。<br>\n";
	print "お客様が登録なされましたメールアドレスをご入力後、<br>\n";
	print "「送信」ボタンをクリックして下さい。</b><br>\n";


	print "                              <b>あなたのe-mailは？</b> </font> ：<font size=\"2\"> \n";
	print "                              <input type=\"text\" name=\"EMAIL\"  size=\"40\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
	print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";

	print "                    <input type=\"submit\" name=\"Submit\" value=\"送信\">\n";

	print "          </center>\n";

	print "            </FORM>\n";
	print "<hr>\n";
	print "Copyright(c)2001 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";

	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "</html>\n";



}
1;

