#!/usr/local/bin/perl
##########################################
#  ギャンブル大帝ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_FUTTA2 {




	$htmlfuttadatas = "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<!-- InstanceEndEditable --></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#ffffff width=2></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF width=1></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=5></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=2>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#ffffff width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#ffffff></td><td bgcolor=#ffffff width=2></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#CCCCCC width=5></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=1>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#9966FF width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF></td><td bgcolor=#9966FF width=2></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#CCCCCC width=5></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=5>\n";
	$htmlfuttadatas .= "<td width=1></td><td width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC></td><td bgcolor=#CCCCCC width=2></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=1></td><td bgcolor=#CCCCCC width=5></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "</table>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	\n";
	$htmlfuttadatas .= "	\n";
	$htmlfuttadatas .= "	</td>\n";
	$htmlfuttadatas .= "  </tr>\n";
	$htmlfuttadatas .= "</table>\n";
	$htmlfuttadatas .= "</td>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "        <td  align=\"left\" valign=\"top\"><img src=\"images/tomei.gif\" width=\"150\" height=\"1\">\n";
	$htmlfuttadatas .= "		\n";
	$htmlfuttadatas .= "		\n";
	$htmlfuttadatas .= "		<table width=\"100%\" cellpadding=0 cellspacing=0>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=1>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=1></td><td bgcolor=#000000 width=5></td>\n";
	$htmlfuttadatas .= "<td width=\"134\" bgcolor=#000000></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=5>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=1></td><td bgcolor=#9966FF width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF></td><td bgcolor=#9966FF width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=1></td><td bgcolor=#9966FF width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF>\n";
	$htmlfuttadatas .= "<!-- contents begin -->\n";
	$htmlfuttadatas .= "		\n";
	$htmlfuttadatas .= "	<table width=\"100%\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\" bgcolor=\"#9966FF\">\n";
	$htmlfuttadatas .= "				        <form name=Form2>\n";
	$htmlfuttadatas .= "                    <tr>\n";
	$htmlfuttadatas .= "                      <td align=\"center\">\n";
	$htmlfuttadatas .= "          <input type=text name=JTIME  size=15 \n";
	$htmlfuttadatas .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#FFFFFF;border:0 solid #9966FF; background-color:#9966FF;\"\n";
	$htmlfuttadatas .= " >\n";
	$htmlfuttadatas .= "					  </td>\n";
	$htmlfuttadatas .= "                    </tr>\n";
	$htmlfuttadatas .= "                    <tr>\n";
	$htmlfuttadatas .= "                      <td align=\"center\">\n";
	$htmlfuttadatas .= "          <input type=text name=JTIME2  size=15 \n";
	$htmlfuttadatas .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#FFFFFF;border:0 solid #9966FF; background-color:#9966FF;\"\n";
	$htmlfuttadatas .= " >\n";
	$htmlfuttadatas .= "					  </td>\n";
	$htmlfuttadatas .= "                    </tr>\n";
	$htmlfuttadatas .= "      </form>\n";
	$htmlfuttadatas .= "                  </table>\n";
	$htmlfuttadatas .= "<!-- contents end -->\n";
	$htmlfuttadatas .= "</td><td bgcolor=#9966FF width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=2>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=1></td><td bgcolor=#9966FF width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#9966FF></td><td bgcolor=#9966FF width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=1>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=1></td><td bgcolor=#000000 width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000></td><td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#000000 width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<tr height=5>\n";
	$htmlfuttadatas .= "<td width=1></td><td width=5></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC></td><td bgcolor=#CCCCCC width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=3></td>\n";
	$htmlfuttadatas .= "<td bgcolor=#CCCCCC width=2></td>\n";
	$htmlfuttadatas .= "</tr>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "</table>\n";

##天気
#	$htmlfuttadatas .= "<br />\n";
#	$htmlfuttadatas .= "<center>\n";
#	$htmlfuttadatas .= $htmltenkitags;
#	$htmlfuttadatas .= "</center>\n";
#	$htmlfuttadatas .= "<br />\n";

#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "				  探し物をするならここ				    <!--この素材は楽天市場検索ウィンドウのバナーとなります-->\n";
#	$htmlfuttadatas .= "<img border=\"0\" width=\"1\" height=\"1\" src=\"http://ad.a8.net/0.gif?a8mat=IAE73+B6H1PU+5WS+C164Y\" alt=\"Click Here!\">\n";
#	$htmlfuttadatas .= "          <table width=\"100%\" border=\"1\" cellpadding=\"1\" cellspacing=\"0\" bordercolor=\"#666666\" bgcolor=\"#666666\">\n";
#	$htmlfuttadatas .= "<tr><td align=\"center\">\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<table cellspacing=0 cellpadding=0 border=0 width=\"100%\" bgcolor=\"#FFFFFF\">\n";
#	$htmlfuttadatas .= "<tr>\n";
#	$htmlfuttadatas .= "<td bgcolor=\"#BF0000\" align=\"center\"><b><font size=\"2\" color=\"#FFFFFF\">楽天で探す</font></b></td>\n";
#	$htmlfuttadatas .= "</tr>\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<tr bgcolor=\"#000000\"><td align=\"center\" nowrap bgcolor=\"#FFFFFF\">\n";
#	$htmlfuttadatas .= "<form method=\"get\" enctype=\"application/x-www-form-urlencoded\" action=\"http://px.a8.net/svt/ejp\"  target=\"_blank\">\n";
#	$htmlfuttadatas .= "<input type=\"hidden\" name=\"a8mat\" value=\"IAE73 B6H1PU 5WS C164Y\">\n";
#	$htmlfuttadatas .= "<font color=\"#003399\" size=\"2\">キーワードを入れて<br>\n";
#	$htmlfuttadatas .= "検索してください</font><br>\n";
#	$htmlfuttadatas .= "<input type=text size=\"18\" name=\"sitem\" \n";
#	$htmlfuttadatas .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:inactive;\"\n";
#	$htmlfuttadatas .= " onFocus=\"this.style.backgroundColor='#CCCCFF';if (this.value=='ここに入力')this.value='';\"\n";
#	$htmlfuttadatas .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	$htmlfuttadatas .= " onMouseOver=\"this.focus()\" \n";
#	$htmlfuttadatas .= " onClick=javascript:this.value=\"\"; \n";
#	$htmlfuttadatas .= " value=\"ここに入力\" \n";
#	$htmlfuttadatas .= ">\n";
#	$htmlfuttadatas .= "<input type=\"hidden\" name=\"sv\" value=\"2\">\n";
#	$htmlfuttadatas .= "<input type=\"hidden\" name=\"p\" value=\"0\"><br>\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<input type=\"submit\" value=\"商品検索\" name=\"submit\">\n";
#	$htmlfuttadatas .= "</form>\n";
#	$htmlfuttadatas .= "</td></tr>\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<tr> <td nowrap align=\"center\">  <img src=\"http://www.rakuten.co.jp/com/img/logo/base/w080.gif\" width=80 height=36 border=0 alt=\"楽天市場\">\n";
#	$htmlfuttadatas .= "</td></tr></table>\n";
#	$htmlfuttadatas .= "</td></tr></table>\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<FORM method=\"get\" action=\"http://www.amazon.co.jp/exec/obidos/external-search\" target=\"_blank\">\n";
#	$htmlfuttadatas .= "<TABLE width=\"100%\" border=\"0\" cellpadding=\"1\" cellspacing=\"0\" bgcolor=\"#000000\">\n";
#	$htmlfuttadatas .= "  <TR><TD>\n";
#	$htmlfuttadatas .= "<TABLE border=\"0\" cellpadding=\"2\" cellspacing=\"0\" align=\"center\" bgcolor=\"#FFFFFF\">\n";
#	$htmlfuttadatas .= "<TR border=\"0\">\n";
#	$htmlfuttadatas .= "<TD bgcolor=\"#FFFFFF\" align=\"RIGHT\" valign=\"middle\"></TD>\n";
#	$htmlfuttadatas .= "<TD bgcolor=\"#FFFFFF\" align=\"left\" valign=\"middle\"><font face=\"osaka,MS Pゴシック,verdana,arial,helvetica\" size=\"-2\"><B>サーチ:</B></font><br><font face=\"verdana,arial,helvetica\" size=\"-2\"> \n";
#	$htmlfuttadatas .= "<SELECT name=\"mode\">\n";
#	$htmlfuttadatas .= "<OPTION value=\"blended\">すべての商品\n";
#	$htmlfuttadatas .= "<OPTION value=\"books-jp\">和書\n";
#	$htmlfuttadatas .= "<OPTION value=\"books-us\">洋書\n";
#	$htmlfuttadatas .= "<OPTION value=\"electronics-jp\">エレクトロニクス\n";
#	$htmlfuttadatas .= "<OPTION value=\"kitchen-jp\">ホーム&キッチン\n";
#	$htmlfuttadatas .= "<OPTION value=\"music-jp\">音楽\n";
#	$htmlfuttadatas .= "<OPTION value=\"dvd-jp\">DVD\n";
#	$htmlfuttadatas .= "<OPTION value=\"video-jp\">ビデオ\n";
#	$htmlfuttadatas .= "<OPTION value=\"software-jp\">ソフトウェア\n";
#	$htmlfuttadatas .= "<OPTION value=\"videogames-jp\">TVゲーム\n";
#	$htmlfuttadatas .= "</SELECT>\n";
#	$htmlfuttadatas .= "</font></TD></TR>\n";
#	$htmlfuttadatas .= "<TR border=\"0\">\n";
#	$htmlfuttadatas .= "<TD bgcolor=\"#FFFFFF\" align=\"RIGHT\" valign=\"middle\"> </TD>\n";
#	$htmlfuttadatas .= "<TD bgcolor=\"#FFFFFF\" align=\"left\" valign=\"middle\"><font face=\"verdana,arial,helvetica\" size=\"-2\">\n";
#	$htmlfuttadatas .= "\n";
#	$htmlfuttadatas .= "<font color=\"#003399\" size=\"2\">キーワードを入れて<br>\n";
#	$htmlfuttadatas .= "検索してください</font><br>\n";
#	$htmlfuttadatas .= "<INPUT type=\"text\" name=\"keyword\" size=\"12\" \n";
#	$htmlfuttadatas .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:inactive;\"\n";
#	$htmlfuttadatas .= " onFocus=\"this.style.backgroundColor='#CCCCFF';if (this.value=='ここに入力')this.value='';\"\n";
#	$htmlfuttadatas .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
#	$htmlfuttadatas .= " onMouseOver=\"this.focus()\" \n";
#	$htmlfuttadatas .= " onClick=javascript:this.value=\"\"; \n";
#	$htmlfuttadatas .= " value=\"ここに入力\" \n";
#	$htmlfuttadatas .= ">\n";
#	$htmlfuttadatas .= "<INPUT type=\"hidden\" name=\"tag\" value=\"anetm-22\">\n";
#	$htmlfuttadatas .= "<INPUT type=\"hidden\" name=\"encoding-string-jp\" value=\"日本語\">\n";
#	$htmlfuttadatas .= "<INPUT type=\"image\" border=\"0\" value=\"Go\" name=\"Go\" src=\"Templates/images/go-button.gif?tag=anetm-22\" align=absmiddle>\n";
#	$htmlfuttadatas .= "</font></TD>\n";
#	$htmlfuttadatas .= "</TR>\n";
#	$htmlfuttadatas .= "<TR bgcolor=\"#666666\">\n";
#	$htmlfuttadatas .= "<TD colspan=\"2\" align=\"center\" valign=\"top\">\n";
#	$htmlfuttadatas .= "<A href=\"http://www.amazon.co.jp/exec/obidos/redirect-home?tag=anetm-22\"><IMG src=\"Templates/images/amazon_s.gif\" border=\"0\" hspace=\"0\" vspace=\"0\" alt=\"Amazon.co.jpアソシエイト\"></a>\n";
#	$htmlfuttadatas .= "</TD>\n";
#	$htmlfuttadatas .= "</TR>\n";
#	$htmlfuttadatas .= "</TABLE></TD></TR></TABLE>\n";
#	$htmlfuttadatas .= "</FORM> \n";
#	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "		\n";
	$htmlfuttadatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">姉妹サイトもよろしくっ！</font></strong></span></td>\n";
	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";

	#$htmlfuttadatas .= "              <a href=\"http://www.anetm.com/r/\" target=\"_blank\">七福神のメールでビンゴ！</a><br />\n";
	#$htmlfuttadatas .= "              <a href=\"http://www.anetm.com/si/\" target=\"_blank\">知りたがりぃ！？</a><br />\n";
	#$htmlfuttadatas .= "              <a href=\"http://www.anetm.com/z/\" target=\"_blank\">ピース名鑑</a></td>\n";

	if ($intRetRGM eq 1){
		$htmlfuttadatas .= "            <a href=\"../r/r.cgi?yID=$sec$mon$mday&SC=DSP_RGMMAINMENU&x=$sec&NYMD=$RGMXNkyymd&NTIM=$RGMXNkytim&as=$RGMMembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">七福神のメールでビンゴ！</font></a><br>\n";
	}else{
		$htmlfuttadatas .= "            <a href=\"../r/\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">七福神のメールでビンゴ！</font></a><br>\n";
	}

	if ($intRetSIM eq 1){
		$htmlfuttadatas .= "            <a href=\"../si/si.cgi?yID=$sec$mon$mday&SC=DSP_SIMMAINMENU&x=$sec&NYMD=$SIMXNkyymd&NTIM=$SIMXNkytim&as=$SIMMembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">知りたがりぃ！？ルーム</font></a><br>\n";
		$htmlfuttadatas .= "            <a href=\"../si/\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">知りたがりぃ！？</font></a><br>\n";
	}else{
		$htmlfuttadatas .= "            <a href=\"../si/\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">知りたがりぃ！？</font></a><br>\n";
	}

	if ($intRetZPM eq 1){
		$htmlfuttadatas .= "            <a href=\"../z/z.cgi?yID=$sec$mon$mday&SC=DSP_ZPMMAINMENU&x=$sec&NYMD=$ZPMXNkyymd&NTIM=$ZPMXNkytim&as=$ZPMMembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">ピース名鑑</font></a><br>\n";
	}else{
		$htmlfuttadatas .= "            <a href=\"../z/\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">ピース名鑑</font></a><br>\n";
	}

	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "        </table>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">メルマガ</font></strong></span></td>\n";
	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";

	#$htmlfuttadatas .= "              <a href=\"http://www.anetm.com/r/\" target=\"_blank\">ツクル君のメールでビンゴ抽選番号予\告</a><br />\n";
	#$htmlfuttadatas .= "              <a href=\"http://www.anetm.com/si/\" target=\"_blank\">ツクル君の独り言</a><br />\n";

	$htmlfuttadatas .= "            <a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=\"#6633FF\">ツクル君のメールでビンゴ抽選番号予\告</font></a><br>\n";
	$htmlfuttadatas .= "            <a href=\"#\" onClick=\"openWin('$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MGZDM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=800 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=\"#6633FF\">ツクル君の独り言</font></a><br>\n";

	$htmlfuttadatas .= "              </td>\n";
	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "        </table>\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "<table width=\"100%\"  border=\"1\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td bgcolor=\"#9966FF\"><span class=\"style1\"><strong><font color=\"#FFFFFF\">速報</font></strong></span></td>\n";
	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "          <tr>\n";
	$htmlfuttadatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlfuttadatas .= "                <a href=\"bingonolist.htm\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">ビンゴ抽選番号速報！</font></a><br />\n";
	$htmlfuttadatas .= "                <a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">ＧＰランキング当選者発表\</font></a><br />\n";
	$htmlfuttadatas .= "                <a href=\"canpean.htm\" target=\"_blank\"><font size=\"2\" color=\"#6633FF\">キャンペーン当選者発表\</font></a><br />\n";
	$htmlfuttadatas .= "                <span class=\"style3\">もっと楽しみたい方へ</span><br />\n";
	$htmlfuttadatas .= "                <font size=\"2\" color=\"#CCCCCC\">ビンゴゲームを有利にする</font><br>\n";
	$htmlfuttadatas .= "                <font size=\"2\" color=\"#CCCCCC\">攻略や裏話情報の入手</font><br>\n";
	$htmlfuttadatas .= "              </td>\n";
	$htmlfuttadatas .= "          </tr>\n";
	$htmlfuttadatas .= "        </table>\n";
	$htmlfuttadatas .= "\n";

	$htmlfuttadatas .= "<br />\n";

	$htmlfuttadatas .= "<center>\n";

##SSLパスポート
	$htmlfuttadatas .= "<SCRIPT LANGUAGE=JavaScript1.1 type=\"text/javascript\" src=\"/ssl/ssljs.js\"> </SCRIPT>\n";
	$htmlfuttadatas .= "<NOSCRIPT>\n";
	$htmlfuttadatas .= "<form action=\"https://www.login.secomtrust.net/customer/customer/pfw/CertificationPage.do\" name=\"CertificationPageForm\" method=\"post\" target=\"_blank\" style=\"margin:0px;\"> \n";
	##$htmlfuttadatas .= "<input type=\"image\" src=\"/ssl/B0019607.gif\" width=\"46\" height=\"88\" name=\"Sticker\" alt=\"クリックして証明書の内容をご確認ください\" oncontextmenu=\"return false\"> \n";
	$htmlfuttadatas .= "<input type=\"image\" src=\"/ssl/B0032309.gif\" width=\"56\" height=\"88\" name=\"Sticker\" alt=\"クリックして証明書の内容をご確認ください\" oncontextmenu=\"return false\"> \n";
	$htmlfuttadatas .= "<input type=\"hidden\" name=\"Req_ID\" value=\"1921577698\">\n";
	$htmlfuttadatas .= "</form>\n";
	$htmlfuttadatas .= "</NOSCRIPT> \n";
##SSLパスポート
	$htmlfuttadatas .= "</center>\n";




	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "				  		  \n";
	$htmlfuttadatas .= "</td>\n";
	$htmlfuttadatas .= "      </tr>\n";
	$htmlfuttadatas .= "    </table>\n";
	$htmlfuttadatas .= "    </td>\n";
	$htmlfuttadatas .= "    \n";
	$htmlfuttadatas .= "  </tr>\n";
	$htmlfuttadatas .= "  <tr align=\"left\" valign=\"top\">\n";
	$htmlfuttadatas .= "    <td colspan=\"2\"><table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlfuttadatas .= "      <tr>\n";
	$htmlfuttadatas .= "        <td width=\"43\" height=\"44\" align=\"left\" valign=\"top\"><img src=\"images/leftfutta.gif\" width=\"43\" height=\"44\"></td>\n";
	$htmlfuttadatas .= "        <td width=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/futtanew3.gif\" width=\"100%\" height=\"44\"></td>\n";
	$htmlfuttadatas .= "        <td width=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/futtanew.gif\"></td>\n";
	$htmlfuttadatas .= "      </tr>\n";
	$htmlfuttadatas .= "    </table></td>\n";
	$htmlfuttadatas .= "  </tr>\n";
	$htmlfuttadatas .= "</table>\n";
	$htmlfuttadatas .= "        <script language=JavaScript>\n";
	$htmlfuttadatas .= "<!--\n";
	$htmlfuttadatas .= "function prndatetime()\n";
	$htmlfuttadatas .= "{\n";
	$htmlfuttadatas .= "	youbi = new Array(\"日\",\"月\",\"火\",\"水\",\"木\",\"金\",\"土\");\n";
	$htmlfuttadatas .= "	myDate = new Date();\n";
	$htmlfuttadatas .= "	eyDate = new Date();\n";
	$htmlfuttadatas .= "	jyDate = new Date();\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	\n";
	$htmlfuttadatas .= "	jisa=myDate.getTimezoneOffset()/60;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	jyDate.setTime(myDate.getTime()+(jisa+9)*60*60*1000);\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theJDate = jyDate.getDate();\n";
	$htmlfuttadatas .= "	theJDay = youbi[jyDate.getDay()];\n";
	$htmlfuttadatas .= "	theJFyear = jyDate.getFullYear();\n";
	$htmlfuttadatas .= "	theJMonth = jyDate.getMonth() +1;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theJUTCH = jyDate.getHours();\n";
	$htmlfuttadatas .= "	theJUTCM = jyDate.getMinutes();\n";
	$htmlfuttadatas .= "	theJUTCS = jyDate.getSeconds();\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theJUTCH = theJUTCH + 100;\n";
	$htmlfuttadatas .= "	theJUTCM = theJUTCM + 100;\n";
	$htmlfuttadatas .= "	theJUTCS = theJUTCS + 100;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theSTRJUTCH = new String(theJUTCH);\n";
	$htmlfuttadatas .= "	theSTRJUTCM = new String(theJUTCM);\n";
	$htmlfuttadatas .= "	theSTRJUTCS = new String(theJUTCS);\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theJUTCH = theSTRJUTCH.substr(1,2);\n";
	$htmlfuttadatas .= "	theJUTCM = theSTRJUTCM.substr(1,2);\n";
	$htmlfuttadatas .= "	theJUTCS = theSTRJUTCS.substr(1,2);\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	eyDate.setTime(myDate.getTime()+(jisa+1)*60*60*1000);\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theEDate = eyDate.getDate();\n";
	$htmlfuttadatas .= "	theEDay = youbi[eyDate.getDay()];\n";
	$htmlfuttadatas .= "	theEFyear = eyDate.getFullYear();\n";
	$htmlfuttadatas .= "	theEMonth = eyDate.getMonth() +1;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	theEUTCH = eyDate.getHours();\n";
	$htmlfuttadatas .= "	theEUTCM = eyDate.getMinutes();\n";
	$htmlfuttadatas .= "	theEUTCS = eyDate.getSeconds();\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	jtime=\"\"+theJFyear+\"/\"+theJMonth+\"/\"+theJDate+\"\";\n";
	$htmlfuttadatas .= "	jtime2=\"\"+\"(\"+theJDay+\")\"+theJUTCH+\":\"+theJUTCM+\":\"+theJUTCS;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	etime=\"\"+theEFyear+\"/\"+theEMonth+\"/\"+theEDate+\"\";\n";
	$htmlfuttadatas .= "	etime2=\"\"+\"(\"+theEDay+\")\"+theEUTCH+\":\"+theEUTCM+\":\"+theEUTCS;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "	document.Form2.JTIME.value=jtime;\n";
	$htmlfuttadatas .= "	document.Form2.JTIME2.value=jtime2;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "        an=navigator.appName;\n";
	$htmlfuttadatas .= "        av=navigator.appVersion;\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= " if ((an.indexOf(\"Microsoft\")<0) ){\n";
	$htmlfuttadatas .= "  document.Form2.JTIME.size=12;\n";
	$htmlfuttadatas .= "  document.Form2.JTIME.size=12;\n";
	$htmlfuttadatas .= " }else{\n";
	$htmlfuttadatas .= "  document.Form2.JTIME.size=15;\n";
	$htmlfuttadatas .= "  document.Form2.JTIME.size=15;\n";
	$htmlfuttadatas .= " }\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "  setTimeout(\"prndatetime()\",200);\n";
	$htmlfuttadatas .= "\n";
	$htmlfuttadatas .= "}\n";
	$htmlfuttadatas .= "//-->\n";
	$htmlfuttadatas .= "</script>\n";
	$htmlfuttadatas .= "</body>\n";
	$htmlfuttadatas .= "<!-- InstanceEnd --></html>\n";

	print $htmlfuttadatas;

}
1;
