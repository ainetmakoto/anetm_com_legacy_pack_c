#!/usr/local/bin/perl
##########################################
#  ＳＧＭメインメニューを印字する  2000.03.25
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2
#	引数 OUT  なし
#	
#	備考	補足メッセージも印字
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_ANMMAINMENU {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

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
	#ショック
		$YImagefile='sinka';
	}else{
	#しらふ
		$YImagefile='';
	}

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>アイネットマコト</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "\n";
	print "<meta name=\"description\" content=\"お得な\">\n";
	print "<meta name=\"keywords\" content=\"探し物,コミュニケーション,開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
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
	print "  <tr bgcolor=\"#CCFFCC\"> \n";
	print "    <td colspan=\"2\" rowspan=\"2\">\n";
	print "<a href=\"index.htm\">\n";
	print "	<img src=$PCIMAGFILE/tittle.gif width=188 height=77 border=0>\n";
	#print "	<img src=$PCIMAGFILE/tittle2.gif width=90 height=30 border=0> HOME はここ\n";
	print "</a>\n";

	print "       <table border=\"1\" align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">ハンドルネーム</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">$THname </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">メールアドレス</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Email </font></td>\n";
	print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">Ｒｅｑ</font> </td>\n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Vp Req </font></td>\n";
	#print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">ＧＰ</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Gp GP </font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";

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
	print "      <font size=\"2\">ツクル君のサイトナビゲート</font><br>\n";
	print "      <font size=\"2\">「ここは ユーザールーム 」</font><br>\n";
	print "      <p><font size=\"2\">「バーチャルコネクション　バーコンへようこそ」 </font></p>\n";
	print "      <p><font size=\"2\"><img src=$PCIMAGFILE/yoseinerua2.gif border=0 width=16 height=16>「しばし　またれよっ」 </font></p>\n";
	print "\n";
	print "\n";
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
	print "	jtime=\"\"+theJFyear+\"年\"+theJMonth+\"月\"+theJDate+\"日\"+\"(\"+theJDay+\")\"+theJUTCH+\"時\"+theJUTCM+\"分\"+theJUTCS+\"秒\";\n";
	print "\n";
	print "	etime=\"\"+theEFyear+\"年\"+theEMonth+\"月\"+theEDate+\"日\"+\"(\"+theEDay+\")\"+theEUTCH+\"時\"+theEUTCM+\"分\"+theEUTCS+\"秒\";\n";
	print "\n";
	print "\n";
	print "	document.Form2.JTIME.value=jtime;\n";
	print "\n";
	print "  setTimeout(\"prndatetime()\",200);\n";
	print "\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "      <FORM NAME=Form2>\n";
	print "        <INPUT TYPE=text NAME=JTIME  size=38 \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
	print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" >\n";
	print "      </FORM>\n";
	print "	<br>\n";
	print "\n";
	print "<br>\n";
	print "      　 </td>\n";
	print "  </tr>\n";
	print "  <tr bgcolor=\"#CCFFCC\"> \n";
	print "    <td width=\"3%\">　</td>\n";
	print "    <td width=\"9%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ACT_REFHTM&NEXTSC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\">情報変更</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/index.htm\">ログアウト</a></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ACT_REFHTM&NEXTSC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\">退会</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/info.htm\" target=\"_blank\">お問い合わせ</a></font></td>\n";
	print "    <td width=\"1%\">　</td>\n";
	print "    <td width=\"28%\">　 </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<table width=\"100%\" border=\"0\" height=\"17\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr> \n";
	print "    <td>　</td>\n";
	print "    <td>　</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<table width=\"100%\" border=\"0\" height=\"776\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr>\n";
	print "    <td width=\"29%\" valign=\"top\" height=\"596\"> \n";
	print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#CCFFCC\">\n";
	print "        <tr> \n";
	print "          <td><font size=\"2\">●バーコン</font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"4\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/index.htm\" target=\"_blank\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16 >○バーコンってなーに？</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/kiyaku.htm\" target=\"_blank\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16 >○ご利用規約（守ってねっ）</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ACT_REFHTM&NEXTSC=DSP_ANMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>●ホーム</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#CCFFCC\">\n";
	print "        <tr> \n";
	print "          <td><font size=\"2\">●プライベート</font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"5\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ACT_REFHTM&NEXTSC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○登録情報の変更</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/index.htm\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○ログアウト</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/info.htm\" target=\"_blank\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○お問い合わせ</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ACT_REFHTM&NEXTSC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○退会</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#CCFFCC\">\n";
	print "        <tr> \n";
	print "          <td><font size=\"3\"><font size=\"2\">●バーコンサービスの一覧</font></font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"10\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○ネットコネクション</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_60/$PCCGINAME_01?SC=ACT_REFHTM&NEXTSC=DSP_SGMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○ゲーム(i-mode対応)</a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○ツクル君の独り言</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○ギャンブル大帝</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○いますぐ、ねっとでこん</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○デベロッパーツール満載！</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16>○開発ご依頼希望の方はここ</a><br><font size=2 color=#FF0000>※準備中</font></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><img src=$PCIMAGFILE/tittle2.gif width=188 height=77>　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"22\">\n";
	print "        <tr>\n";
	print "          <td height=\"20\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\">\n";
	print "        <tr>\n";
	print "          <td width=\"9%\" height=\"92\">　</td>\n";
	print "          <td width=\"91%\" height=\"92\" bgcolor=\"#000000\"><font size=\"2\" color=\"#FFFFFF\">アイネットマコト \n";
	print "            </font><br>\n";
	print "            <font size=\"2\" color=\"#FFFFFF\">〒847-0861</font><br>\n";
	print "            <font size=\"2\" color=\"#FFFFFF\">佐賀県唐津市二タ子３丁目4-25</font><br>\n";
	print "            <font size=\"2\" color=\"#FFFFFF\">Fax:0955-65-9718</font><br>\n";
	print "            <font size=\"2\" color=\"#FFFFFF\">管理人:まこりん</font><br>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "    <td width=\"10\" height=\"596\" bgcolor=\"#FFFFFF\">　</td>\n";
	print "    <td width=\"69%\" height=\"596\" valign=\"top\" bgcolor=\"#CCFFCC\"> \n";
	print "      <table width=\"75%\" border=\"0\" >\n";
	print "        <tr>\n";
	print "          <td height=\"5\">\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"96%\" border=\"0\" height=\"510\">\n";
	print "        <tr>\n";
	print "          <td  valign=\"top\">\n";

	print "          <br>\n";
	print "          まこりんからお知らせ。<br>\n";
	print "          2001/06/13 と 2001/06/27 に、<br>\n";
	print "          リクエステムのツクル君の育てゲーム。<br>\n";
	print "          楽しみに待ててねっ。<br>\n";
	print "          <hr>\n";

	print "        <p><img src=\"$PCIMAGFILE/yosei".$YImagefile."a2.gif\" width=\"64\" height=\"64\" border=0><a href=\"$PCSSL_60/$PCCGINAME_01?SC=ACT_REFHTM&NEXTSC=DSP_SGMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=5>◆iモード対応のキャラクター育てゲーム「ツクル君」はこちらから</font></a></p>\n";

	print "          <br>\n";

	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPTOPRANK&x=$now\" target=\"_blank\"><font size=5>GP<font color=#FF0000>累積</font>ランキングTOP100</font></a><br>\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$now\" target=\"_blank\"><font size=5>GP<font color=#FF0000>累積</font>ランキングTOP1000</font></a><br>\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPWRSRANK&x=$now\" target=\"_blank\"><font size=5>GP<font color=#FF0000>累積</font>ランキングワースト100</font></a><br>\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPWRSRANK2&x=$now\" target=\"_blank\"><font size=5>GP<font color=#FF0000>累積</font>ランキングワースト1000</font></a><br>\n";

	print "          <br>\n";
	print "          準備中のサービスは、近日中にオープン予\定です。<br>\n";
	print "          楽しみに待ててねっ。<br>\n";
	print "          <hr>\n";

	print "          開設キャンペーンとしまして、<br>\n";
	print "          現在登録されている方全員を対象として、抽選で５名様に<br>\n";
	print "          豪華景品プレゼント（？）を予\定しています。<br>\n";
	#print "          ※ 総 額 ５万円相当の景品を予\定しています。<br>\n";
	print "          <hr>\n";

	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</body>\n";
	print "</html>\n";


exit;

}

1;
