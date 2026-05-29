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


	$PistrMEMBID=$MembID;
	SQL_CHK_6066_MEMBID();
	if ($intRet eq 0){
		$FMEICnt='0';
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$FMEICnt = $ref->{'CNT'};
	}



	$MMGp=$Gp;	
	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";
	DSP_CMRNDOM2();
	$Gp=$MMGp;	

	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_6050_SUMMEMBIDMEMBIDTRKYM();
	if ($intRet eq 0){
		$GetMonGp = 0;
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref->{'SUMGETGP'};
	}

	$PistrOYAMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDREQMEMBID();
	if ($intRet >= 0){
		$Oyacnt = $intRet;
	}else{
		$Oyacnt = 0;
	}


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
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633FF;\n";
	print "    scrollbar-face-color: #6633FF;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "\n";
	print "\n";
	print "</head>\n";
	print "\n";
	print "<body  onLoad=\"prndatetime();\" onContextmenu=\"return false\"bgcolor=\"#FFFFFF\">\n";
	print "<table width=\"100%\" border=\"0\" height=\"65\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr bgcolor=\"#FFFFFF\"> \n";
	print "    <td colspan=\"2\" rowspan=\"2\">\n";
	print "<a href=\"index.htm\">\n";
	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	#print "	<img src=$PCIMAGFILE/tittle2.gif width=90 height=30 border=0> HOME はここ\n";
	print "</a>\n";

	print "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9999FF> <font size=\"1\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">$THname </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9999FF> <font size=\"1\"color=#FFFFFF>メールアドレス</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Email </font></td>\n";
	print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"50%\" height=\"5\" bgcolor=#9999FF> <font size=\"1\"color=#FFFFFF>Ｒｅｑ</font> </td>\n";
	#print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Vp Req </font></td>\n";
	#print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9999FF> <font size=\"1\"color=#FFFFFF>ＧＰ</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Gp GP </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" bgcolor=#9999FF> <font size=\"2\"color=#FFFFFF>今月獲得ＧＰ</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"2\" color=\"#0000FF\">$GetMonGp GP </font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";

	print "</td>\n";
	print "    <td width=\"3%\" height=\"40\" valign=\"top\"> \n";
	print "      <script language=JavaScript>\n";
	print "<!--\n";
	print "myLine = 9;                               // 乱数の数\n";
	print "myMes = new Array(                        // 画像の設定\n";
	print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 >\",\n";
	print "  \"<img src=$PCIMAGFILE/saiseinerua2.gif border=0 >\"\n";
	print ");\n";
	print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	print "document.write(myMes[myRnd]);             // タグを表示する\n";
	print "//-->\n";
	print "</script>\n";
	print "    </td>\n";
	print "    <td colspan=\"4\" height=\"40\" valign=\"top\"> \n";
	#print "      <p><font size=\"3\"> </font></p>\n";
	print "      <br><font color=#6633FF>\n";

#時刻別に、メッセージを表示する
#また、お正月、誕生日、お盆、のメッセージをご用意

	if ($hour >= '06' and  $hour <= '10'){

		print "「$THname 様 おはよう！」\n";

	}elsif ($hour >= '11' and  $hour <= '17'){

		print "「$THname 様 こんちは！」\n";
	}else{

		print "「$THname 様 こんばんわ！」\n";
	}

	print "      <br></font>\n";
	print "      <p><img src=$PCIMAGFILE/userroom.gif ></p>\n";
	print "\n";


	#メッセージの一覧を取得
	$PistrMEMBID=$MembID;
	SQL_CHK_6150_MSGIDALL();
	#レコード件数の乱数で、ループして決定する
	if ($intRet eq 0){
		#print "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$VMsgnam = "最近・・・";
		$Reccount=0;
		$rr=$intRet;
		#乱数
		$RndmsgID = int(rand $rr);

		while($ref = $sth->fetchrow_hashref()) {
			if ($RndmsgID eq $Reccount ){
		        	$VMsgnam = $ref->{'MSGNAM'};
			}
			$Reccount++;
		}

		$PistrTAGSTR = $VMsgnam;
		COV_TAGSTR();
		$TVMsgnam=$PistrTAGSTR;

		print "<br>\n";
		print "      <script language=JavaScript>\n";
		print "<!--\n";
		print "myLine = 9;                               // 乱数の数\n";
		print "myMes = new Array(                        // 画像の設定\n";
		print "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 aligin=left >\",\n";
		print "  \"<img src=$PCIMAGFILE/saiseinerua2.gif border=0 aligin=left >\"\n";
		print ");\n";
		print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
		print "document.write(myMes[myRnd]);             // タグを表示する\n";
		print "//-->\n";
		print "</script>\n";

		print "「$THname $TVMsgnam」<br>\n";
		print "<br clear=all>\n";

	}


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
	print "function mj()\n";
	print "{\n";
	print " ytop=(screen.height-600)/2;\n";
	print " xwid=(screen.width-600)/2;\n";
	print "\n";
	print " subwin=window.open(\"$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\",\"\",\"top=ytop ,left=xwid ,width=600 ,height=600 ,toolbar=no,location=no ,directories=no ,status=no ,menubar=no, scrollbars=yes, resizable=yes\");\n";
	print "}\n";
	print "function openWin(url,winName,features) \n";
	print "		{ \n";
	print "	     popWin = window.open(url,winName,features);\n";
	print "	     if(popWin.focus) popWin.focus();\n";
	print "	}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "<br>\n";
	print "      <FORM NAME=Form2>\n";
	print "<center> <font color=#9999FF>Now:</font>\n";
	print "        <INPUT TYPE=text NAME=JTIME  size=38 \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#9999FF;border:0 solid #3300FF;\"\n";
	print " >\n";
	print "</center>\n";
	print "      </FORM>\n";
	print "	<br>\n";
	print "\n";
	print "<br>\n";
	print "      　 </td>\n";
	print "  </tr>\n";
	#print "  <tr bgcolor=\"#FFFFFF\"> \n";
	#print "    <td width=\"3%\">　</td>\n";
	#print "    <td width=\"9%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\">情報変更</a></font></td>\n";
	#print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/index.htm\">ログアウト</a></font></td>\n";
	#print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\">退会</a></font></td>\n";
	#print "    <td width=\"11%\" align=\"center\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/info.htm\" target=\"_blank\">お問い合わせ</a></font></td>\n";
	#print "    <td width=\"1%\">　</td>\n";
	#print "    <td width=\"28%\">　 </td>\n";
	#print "  </tr>\n";
	print "</table>\n";

	#print "<table width=\"100%\" border=\"0\" height=\"17\" cellpadding=\"0\" cellspacing=\"0\">\n";
	#print "  <tr> \n";
	#print "    <td>　</td>\n";
	#print "    <td>　</td>\n";
	#print "  </tr>\n";
	#print "</table>\n";

	#print "<table width=\"100%\" border=\"0\" height=\"17\" cellpadding=\"0\" cellspacing=\"0\">\n";
	#print "  <tr> \n";
	#print "    <td><img src=images/sen1.gif ><br>\n";
	##print "　</td>\n";
	#print "  </tr>\n";
	#print "</table>\n";

	print "      <table width=\"600\" border=\"0\" height=\"10\" bgcolor=#9999FF bordercolor=#FFFFFF >\n";
	print "       <tr >\n";
	print "        <td width=\"200\" align=\"center\"><font size=\"2\" color=\"#FFFFFF\"></font></td>\n";
	print "        <td width=\"100\" align=\"center\" ><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">情報変更</font></a></td>\n";
	print "        <td width=\"100\" align=\"center\" ><a href=\"$PCHOME_10/index.htm\"><font size=\"2\" color=\"#FFFFFF\">ログアウト</font></a></td>\n";
	print "        <td width=\"100\" align=\"center\" ><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=\"#FFFFFF\">退会</font></a></td>\n";
	print "        <td width=\"100\" align=\"center\" ><a href=\"$PCHOME_10/info.htm\"><font size=\"2\" color=\"#FFFFFF\">お問い合わせ</font></a></td>\n";
	print "      </tr>\n";
	print "     </table>\n";

	print "<table width=\"100%\" border=\"0\" height=\"776\" cellpadding=\"0\" cellspacing=\"0\">\n";
	print "  <tr>\n";
	print "    <td width=\"29%\" valign=\"top\" height=\"596\"> \n";

	#print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#FFFFFF\">\n";
	#print "        <tr> \n";
	#print "          <td><font size=\"2\">●バーコン</font></td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";


	#print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	#print "        <tr> \n";
	#print "          <td><img src=$PCIMAGFILE/hajimete.gif></td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";

	#print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	#print "        <tr> \n";
	#print "          <td rowspan=\"4\" width=\"5%\">　</td>\n";
	#print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/allhelp.htm\" target=\"_blank\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16 ><font size=\"2\" color=#9999FF>○ＶＣＯＮってなーに？</font></a></font></td>\n";
	#print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/kiyaku.htm\" target=\"_blank\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16 ><font size=\"2\" color=#9999FF>○ご利用規約（守ってねっ）</font></a></font></td>\n";
	#print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_ANMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16><font size=\"2\" color=#9999FF>●ホーム</font></a></font></td>\n";
	#print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"95%\">　</td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";

	#print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#FFFFFF\">\n";
	#print "        <tr> \n";
	#print "          <td><font size=\"2\">●プライベート</font></td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	print "        <tr> \n";
	print "          <td><img src=$PCIMAGFILE/private.gif></td>\n";
	print "        </tr>\n";
	print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"5\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=#9999FF>○登録情報の変更</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/index.htm\"><font size=\"2\" color=#9999FF>○ログアウト</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCHOME_10/info.htm\" target=\"_blank\"><font size=\"2\" color=#9999FF>○お問い合わせ<br>&nbsp;&nbsp;・・・よくあるご質問</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font size=\"2\" color=\"#0000FF\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=#9999FF>○退会</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";

	#print "      <table width=\"100%\" border=\"0\" height=\"25\" bgcolor=\"#FFFFFF\">\n";
	#print "        <tr> \n";
	#print "          <td><font size=\"3\"><font size=\"2\">●バーコンサービスの一覧</font></font></td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"25\" >\n";
	print "        <tr> \n";
	print "          <td><img src=$PCIMAGFILE/vcnserviceall.gif></td>\n";
	print "        </tr>\n";
	print "      </table>\n";

	print "      <table width=\"100%\" border=\"0\" height=\"65\">\n";
	print "        <tr> \n";
	print "          <td rowspan=\"10\" width=\"5%\">　</td>\n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MFMEMBTRKROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" color=#9999FF>○ネットコネクション<br>&nbsp;&nbsp;・・・ＩＴコミュニケーション</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";

#いまていし
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"#\" onClick=\"openWin('$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=600 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=#9999FF>○ツクル君の育てゲーム</font></a></font></td>\n";

#	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><font size=\"2\" color=#9999FF>○ツクル君の育てゲーム</font></a></font></td>\n";

	#print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"#\" onClick=\"openWin('$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=600 ,height=600 ,toolbar=yes,location=yes ,directories=yes ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=#9999FF>○ゲーム(i-mode対応)<br>&nbsp;&nbsp;・・・ツクル君の育てゲーム</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GYANROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" color=#9999FF>○ツクル君の獣競争ゲーム</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"2\" color=#9999FF>○ツクル君のメールでビンゴ</font></a></font></td>\n";
	print "        </tr>\n";

	print "        <tr> \n";
	#print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_260/$PCCGINAME_02?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\" color=#9999FF>○ツクル君のめくりっこ！</font></a></font></td>\n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"#\" onClick=\"openWin('$PCSSL_260/$PCCGINAME_02?yID=$sec$mon$mday&SC=DSP_PGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=650 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><font size=\"2\" color=#9999FF>○ツクル君のめくりっこ！</font></a></font></td>\n";
	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=\"2\" color=#9999FF>○お友達を紹介する<br>&nbsp;&nbsp;・・・賞品獲得のチャンス拡大！</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_HITORIGOTOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><font size=\"2\" color=#9999FF>○ツクル君の独り言<br>&nbsp;&nbsp;・・・メールマガジンの購読・解除</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_DTMEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=\"2\" color=#9999FF>○デベロッパーツール満載！<br>&nbsp;&nbsp;・・・技術情報</font></a></font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	#print "          <td width=\"95%\"><font color=\"#0000FF\" size=\"2\"><a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_DEVNAVIROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"><img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 width=16 height=16><font size=\"2\" color=#9999FF>○開発ご依頼希望の方はここ</font></a></font></td>\n";
	print "          <td width=\"95%\">　</td>\n";
	print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"95%\">　</td>\n";
	#print "        </tr>\n";
	#print "        <tr> \n";
	#print "          <td width=\"95%\">　</td>\n";
	#print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"95%\"><img src=$PCIMAGFILE/tittle2.gif >　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"100%\" border=\"0\" height=\"22\">\n";
	print "        <tr>\n";
	print "          <td height=\"20\">　</td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	#print "      <table width=\"100%\" border=\"0\">\n";
	#print "        <tr>\n";
	#print "          <td width=\"9%\" height=\"92\">　</td>\n";
	#print "          <td width=\"91%\" height=\"92\" bgcolor=\"#000000\"><font size=\"2\" color=\"#FFFFFF\">アイネットマコト \n";
	#print "            </font><br>\n";
	#print "            <font size=\"2\" color=\"#FFFFFF\">〒847-0861</font><br>\n";
	#print "            <font size=\"2\" color=\"#FFFFFF\">佐賀県唐津市二タ子３丁目4-25</font><br>\n";
	#print "            <font size=\"2\" color=\"#FFFFFF\">Fax:0955-65-9718</font><br>\n";
	#print "            <font size=\"2\" color=\"#FFFFFF\">管理人:まこりん</font><br>\n";
	#print "          </td>\n";
	#print "        </tr>\n";
	#print "      </table>\n";
	print "    </td>\n";
	print "    <td width=\"10\" height=\"596\" bgcolor=\"#FFFFFF\">　</td>\n";
	print "    <td width=\"69%\" height=\"596\" valign=\"top\" bgcolor=\"#FFFFFF\"> \n";
	print "      <table width=\"75%\" border=\"0\" >\n";
	print "        <tr>\n";
	print "          <td height=\"5\">\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <table width=\"96%\" border=\"0\" height=\"510\">\n";
	print "        <tr>\n";
	print "          <td  valign=\"top\">\n";

	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";



	if ($FMEICnt >0){

		#print "<br>\n";
		#print "<a href=\"$PCSSL_70/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" >\n";
		#print "<font size=\"4\" color=#0000FF> $FMEICnt 回宛名不明で、戻ってきました。<br>\n";
		#print "あなたのメールアドレスに、誤りがあるようです。修正をお願いいたします。（メールアドレスは、半角文字）<br>\n";
		#print "いますぐメールアドレスを修正するなら、ここをクリック。<br>このままほうっておくと、自動解約になります。！！<br></a>\n";
		#print "<br>\n";


		print "        <tr> \n";
		print "          <td width=\"50%\" bgcolor=#9999FF>\n";
		print "<font size=\"3\" color=#FFFFFF><b>●メールアドレス戻りのお知らせ</b></font><br>\n";
		print "          </td>\n";
		print "        </tr> \n";

		print "        <tr>\n";
		print "          <td width=\"50%\"  > \n";
		print "<font size=\"2\" color=#FF0000>\n";
		print "バーチャルコネクションでは、[VCON NEWS]「バーチャルコネクション 会報誌」<br>\n";
		print "を受け取って頂く事によりメールアドレスの確認をしております。<br>\n";
		print "あなた様宛の[VCON NEWS]が不達になっております　「 $FMEICnt 回目」<br>\n";
		print "<br>\n";
		print "３回不達となった時点で自動退会となり、今まで貯めて頂いた<br>\n";
		print "ＧＰ、現在行っている懸賞の当選の権利等すべて抹消されます。<br>\n";
		print "（当選されて、発送準備中でも発送されません）ので、<br>\n";
		print "○登録情報の変更　よりメールアドレスの確認／変更<br>\n";
		print "をお願いします。<br>\n";
		print "<br>\n";
		print "不達の状態は<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKNGSCLS&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"3\" >ココ</font></a>をクリックする事によって解除されます。<br>\n";
		print "</font >\n";
		print "<br>\n";
		print "          </td>\n";
		print "        </tr>\n";

		#print "        <hr color=#00FF00 size=5>\n";
#		print "        <img src=images/sen1.gif ><br>\n";
#
	}






	#print "        <tr> \n";
	#print "          <td width=\"50%\" bgcolor=#9999FF>\n";
	#print "<font size=\"3\" color=#FFFFFF><b>●ウィルスのお知らせ</b></font><br>\n";
	#print "          </td>\n";
	#print "        </tr> \n";
	#print "        <tr> \n";
	#print "          <td width=\"50%\">\n";

	#print "<font size=2 color=#FF0000>\n";
	#print "現在、ウィルスが、蔓延している状態です。<br>\n";
	#print "<br>\n";
	#print "<font size=2>バーチャルコネクションのシステムは、安全に守られており、<br>\n";
	#print "ウィルスメールが送られない、システムとなっております。<br>\n";
	#print "<font size=3><b>ご安心</b></font>頂きますようお願い申\し上げます。</font><br>\n";
	#print "<br>\n";
	#print "ウィルスに対する対応、駆除につきましては、下記をご覧下さい。<br>\n";
	#print "１．詳細は、<a href=\"http://www.ipa.go.jp/security/\" target=\"_blank\">こちら</a>をご覧下さい。<br>\n";
	#print "２．ウィルス駆除は、<a href=\"http://www.symantec.com/region/jp/sarcj/data/w/w32.badtrans.b\@mm.html\" target=\"_blank\">こちら</a>をご覧下さい。<br>\n";
	#print "</font><br>\n";
	#print "なお、むやみやたらに添付ファイルの開封は、なされないことをお勧めします。<br>\n";
	#print "          </td>\n";
	#print "        </tr>\n";


	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●バーチャルコネクションのお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";


	#print "<font size=2 color=#FF0000>\n";
	#print "2001/10/18 サーバーのメンテナンスのため PM 13:00 ～ PM 23:00<br>\n";
	#print "サーバーが停止します。<br>\n";
	#print "このため、サービスが利用できない状態になりますが、<br>\n";
	#print "必要な作業ですので、ご了承ください<br>\n";
	#print "</font>\n";

	#print "<font size=2 color=#0000FF>\n";
	#print "ツクル君の育てゲーム 17,000ユーザー突破！<br>\n";
	#print "リリース一周年を記念してイベント祭をスタート！<br>\n";
	#print "サーバーが停止します。<br>\n";
	#print "このため、サービスが利用できない状態になりますが、<br>\n";
	#print "必要な作業ですので、ご了承ください<br>\n";
	#print "</font>\n";
	#print "          <br>\n";

	#print "          バーチャルコネクションユーザー様だけのとくとく情報！<br>\n";
	#print "          ツクル君の育てゲーム 一周年記念イベント開催中！（リクエステム版）<br>\n";
	#print "          <br>\n";
	#print "          年末年始のお問い合わせは、ご回答に時間がかかりますが、ご了承ください。<br>\n";
	#print "          <br>\n";
	#print "          <font color=#9999FF><b>新年あけまして、おめでとうございます。</b></font><br>\n";
	#print "          <font color=#9999FF><b>本年もよろしくお願い申\し上げます。</b></font><br>\n";
	#print "          <br>\n";
	#print "          本年も、バーチャルコネクションオリジナルの新サービスに、ご期待ください。<br>\n";
	#print "          <br>\n";
	#print "          【 続 報 】<br>\n";
	#print "          【 重 要 】<br>\n";
	print "          <img src=images/tosyo.gif width=60 height=60 align=\"left\">月間<a href=\"$PCSSL_20/info.htm#GP\" target=\"_blank\">ＧＰ</a>ランキングで、<br>\n";
	print "          図書券 2,000円分 を５名様にプレゼント！<br>\n";
	#print "          １位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）<br>\n";
	print "          １位 , ２位  , ７位 , ３３位, ７７位 の方（同順の場合は抽選です。）<br>\n";
	#print "          従来からご要望が多かった「ランキング体系と、新規参加者へのチャンス拡大」<br>\n";
	#print "          を今回（2002/03 分)から導入する運びとなりました。<br>\n";
	print "          従来からご要望が多かった「ビンゴ参加時間帯の拡大！お時間の都合に合わせました」<br>\n";
	#print "          を今回（2002/10 分)から導入する運びとなりました。<br>\n";
	#print "          詳しくは、<a href=\"$PCSSL_20/info.htm#G50\" target=\"_blank\">こちら</a><br>\n";
	print "<br clear=\"all\">\n";
	#print "          ギャンブル大帝のドキドキ感を拡大させるため、一回にかけられるＧＰの額の見直しを行っております。<br>\n";
	#print "          当初の倍率が、１０倍、１００倍に跳ね上がるといった要素が盛り込まれました。<br>\n";
	print "          ツクル君のメールでビンゴ！。(^^)いきなり賞品ゲットも夢でない！<br>\n";
	#print "          ビンゴカードの配置も自由自在！トリプルビンゴ達成は・・・！？<br>\n";
	print "          ビンゴカードの配置も自由自在！要望多数によりビンゴチャンス拡大！<br>\n";
	print "<br>\n";
	#print "  ツクルくんのスピードくじは、卵から誕生するキャラクター？が、<br>\n";
	#print "  ＧＰを握りしめて誕生！<br>\n";
	#print "  バーチャルコネクションから送られてくるメールで、<br>\n";
	#print "  ツクル君のスピードくじ付きＰＲ  のURLをクリックすると、<br>\n";
	#print "  抽選が起こります！（高額ＧＰゲットチャンス！）<br>\n";
	#print "<br>\n";
	#print "  その場でわかるから、簡単！<br>\n";
	#print "  さらに、その時点でＧＰが加算されるので、面倒な交換の作業も必要無しです！<br>\n";
	#print "<br>\n";
	#print "  高額ＧＰを獲得されている方が、すでに多数いらっしゃいます。<br>\n";
	print "          ＢＩＧボーナスＧＰが獲得できるプレミアム多数です！<img src=images/tsukurukujired70000000gp.gif ><br>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●ＧＰランキングのお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";

	print "        <a href=\"#\" onClick=\"openWin('$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam','Game','top=0 ,left=0 ,width=600 ,height=600 ,toolbar=no,location=no ,directories=no ,status=yes ,menubar=no, scrollbars=yes, resizable=yes')\" ><img src=\"$PCIMAGFILE/yosei".$YImagefile."a2.gif\" width=\"32\" height=\"32\" border=0></a>\n";

	#今月の懸賞対象
	$SDaynam=$year.$mon.'01';
	$EDaynam=$year.$mon.'31';
	#print "          <center>　\n";
	#if ($MembID eq '000000000M'){
	#	print "                      今月の懸賞対象<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&as=$MembID\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
	#}else{
		print "                      今月の懸賞対象<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
	#}
	#print "                      今月の<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=100&RANKID=$PCRANKID_00&x=$now\" target=\"_blank\"><font size=\"4\">GPランキングTOP100</font></a><br>\n";
	#print "          　</center>\n";


	SQL_CHK_6970_DESCODERID();
	if ($intRet eq 0){
	}else{
		#print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPRNKCOV&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\と交換は、ここ</font></a><br>\n";
		#print "                      <a href=\"$PCSSL_20/gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		#print "                      <a href=\"$PCSSL_20/gprank20011101.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		print "                      <a href=\"$PCSSL_20/gprank.htm\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
		print "          メールにて、あわせてご連絡させていただきました。<br>\n";
		print "          該当された方は、あわせてご確認いただきますようお願いいたします。<br>\n";
	}


	#print "          ツクル君の育てゲーム たなばた(2001/07/07) の日にアクセスすると・・・！？<br>\n";

	#print "          ツクル君の育てゲーム 2001/06/27 にアクセスすると七福神が現れる！？<br>\n";
	#print "          ※ただし幼生期、成長期、最盛期、？期の方に限られます。<br>\n";
	#print "          <br>\n";
	#print "          リクエステム無料メールサービスご活用の皆様も、同様です！<br>\n";
	#print "        <p><img src=\"$PCIMAGFILE/yosei".$YImagefile."a2.gif\" width=\"32\" height=\"32\" border=0><a href=\"$PCSSL_60/$PCCGINAME_01?yID=$sec$mon$mday&SC=DSP_SGMMAINMENU&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><br><font size=2>◆iモード対応のキャラクター育てゲーム「ツクル君」はこちらから</font></a></p>\n";


	#print "          <br>\n";

	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPTOPRANK&x=$now\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP100</font></a>/\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$now\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>/\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPWRSRANK&x=$now\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングワースト100</font></a>/\n";
	print "                      <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_GPWRSRANK2&x=$now\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングワースト1000</font></a><br>\n";

	#print "          <br>\n";
	#print "          <br>\n";

	print "<br>\n";

	print "          </td>\n";
	print "        </tr>\n";


	#$Vtextwork1='ツクル君のスピードくじ！付きＰＲ';
	#$Vtextwork2='━━━━━【特選記事】━━━━━';

	#$Vtext =~ s/$Vtextwork1/$Vtextwork2/ig;
	$TMelmagx=$Vtext;

	$PistrTAGSTR = $TMelmagx;
	COV_TAGSTR();
	$TMelmagx=$PistrTAGSTR;
	$WStrMelmagx=$TMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=length($WStrMelmagx);


	while(1) {
		$Kseq++;
		$SStr=substr($WStrMelmagx,$Spoint,1);
		$SStr2=substr($WStrMelmagx,$Spoint,7);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;


		$WStrMelmagx1='';

		if ($SStr2 eq 'http://' ){

			#$Spoint=$Spoint+11;
			$Spoint=$Spoint-2;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				$Spoint=$Spoint+$SLength;
				$SStr=substr($WStrMelmagx,$Spoint,1);

				$SStr2=substr($WStrMelmagx,$Spoint,4);
				$SStr3=substr($WStrMelmagx,$Spoint,2);
				if ($SStr eq ' ' or $SStr3 eq '　' or $SStr2 eq '<br>'){
					last;
				}

				$WStrMelmagx1.= $SStr;

			}

			#$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank> $WStrMelmagx1 </a>";
			$WStrMelmagx1 = "<a href=\"$WStrMelmagx1\" target=_blank onMouseMove=\"status=$AdcontID\"> もっと詳しく見てみる </a>";

			#$WStrMelmagx1.= $SStr;

		}else{

			$WStrMelmagx1=$SStr;

		}

		$WStrMelmagx2 .= $WStrMelmagx1;
	
	}	


	$TMelmagx=$WStrMelmagx2;

	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#FFFFFF>\n";
	print "<font size=\"2\" face=\"ＭＳ ゴシック\">";
	print "$TMelmagx <br>";
	print "</font>";
	print "          </td>\n";
	print "        </tr> \n";

	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●お友達紹介のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";
	print "          ★「オーナープレゼント」を開始しました。2002/10 からスタートしています。<br>\n";
	print "          （今回は 10月 11月 12月 から抽選します。）<br>\n";
	print "          紹介を受けた方がランキングで賞品を獲得されますと、<br>\n";
	print "          紹介していただいた方にも賞品（図書券 2000円分）を抽選で1名様にプレゼントします。<br>\n";
	print "          (^^)/ 知らないうちに賞品が当たるかも！<br>\n";
	print "<br>\n";
	print "          あなた様は <font color=#3333FF><b>$Oyacnt</b></font>人のオーナーになっています。（当選権利に関係ない人も含まれます。）<br>\n";
	print "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大60名の中で</font>累積GPの多い方」に当たります。（同順の場合は抽選です。）<br>\n";
	print "          今回の締め切り 2002/12/31 発表\は 2003/01/02 です。<br>\n";
	print "<br>\n";
	print "          <a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";

	print "          <br>\n";
	print "          </td>\n";
	print "        </tr>\n";


	#print "\n";

	#print "          </td>\n";
	#print "        </tr>\n";


#	print "        <tr> \n";
#	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
#	print "<font size=\"3\" color=#FFFFFF><b>●ツクル君のメールでビンゴのお知らせ</b></font><br>\n";
#	print "          </td>\n";
#	print "        </tr> \n";
#	print "        <tr> \n";
#	print "          <td width=\"50%\">\n";
#
#	#print "好評の「ことわざ」を追加しました！<br>\n";
#	#print "日本史を追加しました！<br>\n";
#	#print "<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=2>ツクル君のメールでビンゴをする ※ただいま準備中！近日待望のリリース！</font></a>\n";
#	print "<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_BINGOROOM&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=2>ツクル君のメールでビンゴをする </font></a>\n";
#	print "(^^)いきなり賞品ゲットも夢でない！\n";
#	#print "<font size=2>ツクル君のメールでビンゴをする ※ただいま準備中！近日待望のリリース！</font>\n";
#
#	print "          <br>\n";
#	print "          </td>\n";
#	print "        </tr>\n";

#	print "        <tr> \n";
#	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
#	print "<font size=\"3\" color=#FFFFFF><b>●ツクル君のカルトクイズのお知らせ</b></font><br>\n";
#	print "          </td>\n";
#	print "        </tr> \n";
#	print "        <tr> \n";
#	print "          <td width=\"50%\">\n";
#
#	#print "好評の「ことわざ」を追加しました！<br>\n";
#	print "日本史を追加しました！<br>\n";
#	print "<a href=\"$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_WEBSELKEN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=2>ツクル君のカルトクイズをする</font></a>\n";
#
#	print "          <br>\n";
#	print "          </td>\n";
#	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#9999FF>\n";
	print "<font size=\"3\" color=#FFFFFF><b>●キャンペーン懸賞のお知らせ</b></font><br>\n";
	print "          </td>\n";
	print "        </tr> \n";
	print "        <tr> \n";
	print "          <td width=\"50%\">\n";

	print "         <table><tr><td>\n";
	print "		<img src=$PCIMAGFILE/syohinken2.jpg border=0 width=120 height=120>\n";
	print "		</td><td>\n";
	print "          <font size=2><b>\n";
	print "          リニューアルキャンペーンとしまして、<br>\n";
	print "          現在登録されている方全員を対象として、抽選で５名様に<br>\n";
	print "          全国共通商品券 ５千円分をプレゼントいたします。<br>\n";
	print "          </b></font>\n";
	#print "          ※ 総 額 ５万円相当の景品を予\定しています。<br>\n";
	#print "          ※ 締切 2002/06/30。<br>\n";
	print "          ※ 当選者へは、メールにてご連絡差し上げます 。<br>\n";
	print "          ※ キャンペーンは終了しました。<br>\n";
	print "         </td></tr></table>\n";
	print "          <hr>\n";
	#print "          <a href=\"$PCSSL_20/kensyo20010831.htm\" target=\"_blank\"><font size=5>前回の抽選結果の発表\</font></a><br>\n";
	#print "          <font size=2>開設第３弾の抽選結果の発表\ </font><br>\n";
	print "          <a href=\"$PCSSL_20/kensyo20020630.htm\" target=\"_blank\"><font size=2>開設第３弾の抽選結果の発表\</font></a><br>\n";
	print "          <a href=\"$PCSSL_20/kensyo20011231.htm\" target=\"_blank\"><font size=2>開設第２弾の抽選結果の発表\</font></a><br>\n";
	print "          <a href=\"$PCSSL_20/kensyo20010831.htm\" target=\"_blank\"><font size=2>開設第１弾の抽選結果の発表\</font></a><br>\n";
	print "          <font size=2>メールにて、あわせてご連絡させていただきました。<br>\n";
	print "          該当された方は、あわせてご確認いただきますようお願いいたします。</font><br>\n";
	print "          <font size=2 color=#0000FF>※いよいよ第４弾、近日開催予\定</font><br>\n";
	print "          <br>\n";

	print "          </td>\n";
	print "        </tr>\n";

	print "        <tr> \n";
	print "          <td width=\"50%\" bgcolor=#9999FF> \n";

	print "<font size=\"3\" color=#FFFFFF><b>●ネットコネクション新着情報３件だけご紹介</b></font><br>\n";

	print "          </td>\n";
	print "        </tr>\n";
	print "        <tr>\n";
	print "          <td width=\"50%\"  > \n";


	#メールフレンド新着３件

	$PistrLIMIT="  3 ";
	$PistrKENSAK = '';
	SQL_CHK_6010_ALLKENSAK7();
	$sthu = $sth;
	if ($intRet eq 0){
	#ユーザー該当なし




	}else{

		print "<table border=1  bgcolor=#FFFFFF bordercolor=#9999FF > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " ジャンル \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " メール環境 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " No. \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 登録日付 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 件名 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " ハンドル名 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " ルール違反通知 \n";
		print " </td> \n";
		print " </tr> \n";


		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#募集元のアドレスを抜き取るためのID
	        	$FROMMembID = $ref->{'MEMBID'};
	        	$JanruID = $ref->{'JANRUID'};
	        	$SexID = $ref->{'SEXID'};


			##募集元のアドレスを抜き取るためのID
	        	#$MembID = $ref->{'MEMBID'};
			#
			#$PistrMEMBID=$MembID;
			#SQL_CHK_6010_MEMBIDALLSTS();
			#if ($intRet eq 0){
			##ユーザー該当なし
			#
			#}else{
			#	$ref = $sth->fetchrow_hashref();
			#
		        #	$Email = $ref->{'EMAIL'};
		        #	$Hname = $ref->{'HNAME'};
		        #	$Membsts = $ref->{'MEMBSTS'};
			#
			#}


		        $Email = $ref->{'EMAIL'};
		        $Hname = $ref->{'HNAME'};

			#ハンドル名を明かさないか？
		        $Khname = $ref->{'KHNAME'};
			if ($Khname eq $PCDMFLG_01){

			}else{
#				$Hname = '匿名希望';
			}
			#ここで一旦、ログインできるか確認する
			#引数に値をセット
			$PistrMEMBID = $FROMMembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBIDALLSTS();
			$sthm=$sth;

			if ($intRet eq 0){
			#無視

		        	$TOEmail = '';
		        	$TOHname = '';
		        	$TOPass = '';
		        	$TOYbnno = '';
		        	$TOGp = '';
		        	$TOVp = '';
		        	$TOSexID = '';
		        	$TOHemail = '';
		        	$TOBirthdaynen = '';
		        	$TOMonthID = '';
		        	$TODayID = '';
		        	$TOSyokuID = '';
		        	$TOGyosyuID = '';
		        	$TONensyuID = '';
		        	$TOJyukyoID = '';
		        	$TOAdrkenID = '';
		        	$TOHaiguID = '';
		        	$TOKodomoID = '';
		        	$TOHtmlmailID = '';
		        	$TOOyamembID = '';

			       	$TOHkmon = '';
			       	$TOHktue = '';
			       	$TOHkweb = '';
			       	$TOHkthu = '';
			       	$TOHkfri = '';
			       	$TOHksat = '';
			       	$TOHksun = '';

			       	$TOImode = '';

			}else{
			#新規追加する

				$ref = $sthm->fetchrow_hashref();
		        	$TOEmail = $ref->{'EMAIL'};
		        	$TOHname = $ref->{'HNAME'};
		        	$TOPass = $ref->{'PASS'};
		        	$TOYbnno = $ref->{'YBNNO'};
		        	$TOGp = $ref->{'GP'};
		        	$TOVp = $ref->{'VP'};
		        	$TOSexID = $ref->{'SEXID'};
		        	$TOHemail = $ref->{'HEMAIL'};
		        	$TOBirthdaynen = $ref->{'BIRTHDAYNEN'};
		        	$TOMonthID = $ref->{'MONTHID'};
		        	$TODayID = $ref->{'DAYID'};
		        	$TOSyokuID = $ref->{'SYOKUID'};
		        	$TOGyosyuID = $ref->{'GYOSYUID'};
		        	$TONensyuID = $ref->{'NENSYUID'};
		        	$TOJyukyoID = $ref->{'JYUKYOID'};
		        	$TOAdrkenID = $ref->{'ADRKENID'};
		        	$TOHaiguID = $ref->{'HAIGUID'};
		        	$TOKodomoID = $ref->{'KODOMOID'};
		        	$TOHtmlmailID = $ref->{'HTMLMAILID'};
		        	$TOOyamembID = $ref->{'OYAMEMBID'};

			       	$TOHkmon = $ref->{'HKMON'};
			       	$TOHktue = $ref->{'HKTUE'};
			       	$TOHkweb = $ref->{'HKWEB'};
			       	$TOHkthu = $ref->{'HKTHU'};
			       	$TOHkfri = $ref->{'HKFRI'};
			       	$TOHksat = $ref->{'HKSAT'};
			       	$TOHksun = $ref->{'HKSUN'};

			       	$TOImode = $ref->{'IMODE'};

			}




			$PistrJANRUID=$JanruID;
			SQL_CHK_6410_JANRUID();
			if ($intRet eq 0){
				print "ジャンル登録されておりません。 <br>\n";
			}else{
				$ref = $sth->fetchrow_hashref();
		        	$Janrunam = $ref->{'JANRUNAM'};
			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hname;
			COV_TRIMSTR();
			$Hname=$PistrTRIMSTR;




			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;




			#性別を公開します。
			$Sexnam='不明';

			SQL_CHK_6310_SEXIDALLORDERSEXID();
			#件数の獲得
			$reccount = $sth->rows;
			while($ref = $sth->fetchrow_hashref()) {
		        	$SSexID = $ref->{'SEXID'};
		        	$SSexnam = $ref->{'SEXNAM'};
				if ($SSexID eq $SexID ) {
					$Sexnam=$SSexnam;
				}
				else {
				}
			}

		#性別が男だったら、青
		#性別が女だったら、赤
		#性別が不明だったら、黄色になります。



			
			if ($Sexnam eq '男'){


				$Mbgcolor='#87CEFA';

				$MFfont='#0000FF';
				$MBfont='#000000';

			}elsif ($Sexnam eq '女'){

				$Mbgcolor='#FFE6F0';

				$MFfont='#FF0000';
				$MBfont='#000000';

			}else{

				$Mbgcolor='#FFFAF0';

				$MFfont='#FF00FF';
				$MBfont='#000000';

			}


			if ($Imode eq $PCKANKYO_10){
			#i-mode
				$Modenam=$PCKANKYONAM_10;
			}else{
				$Modenam=$PCKANKYONAM_00;
			}

			print " <tr> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Janrunam </font>\n";
			print " </td> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Modenam </font>\n";
			print " </td> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $OderID </font>\n";
			print " </td> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Nkyymd $Nkytim  </font>\n";
			print " </td> \n";
			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKDTL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">$TDmsubject </a>\n";
			print " </td> \n";
			print " <td> \n";
			if ($MembID eq $FROMMembID){
			#自分のものは、リンクをはずします。
				print " $THname \n";
			}elsif ($MembID eq ''){
			#ゲストです
				print " $THname \n";
			}else{
				if ($TOImode eq $PCKANKYO_10){
				#i-mode
					print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBISDEMAIL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">$THname </a>\n";
				}else{
					print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBEMAIL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">$THname </a>\n";
				}
			}
			print " </td> \n";

			print " <td> \n";
			if ($MembID eq $FROMMembID){
			#自分のものは、リンクをはずします。
				print " <font size=2>あなたの募集です</font> \n";
			}elsif ($MembID eq ''){
			#ゲストです
				print " <font size=1>ゲストで検索</font><br> \n";
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=F&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" ><font size=2>メールを送るには登録してね</font></a> \n";
			}else{
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBNGEMAIL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=2>ルール違反通知 </font></a>\n";
			}
			print " </td> \n";

			print " </tr> \n";


		}

		print "</table> \n";

	}

	print "<br>\n";
	print "            <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBKENSAKALL&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"   target=\"_blank\">\n";
	print "<font size=2><b>(^^):もっと最新の新着情報を見てみる</b></font>\n";
	print "            </a>\n";


	print "          </td>\n";
	print "        </tr>\n";

	print "       </table>\n";

###管理者でのログインのときは、
	if ($MembID eq "000000000M"){


		print "        <hr color=#00FF00 size=15>\n";
		print "        <h3>バーチャルコネクション</h3>\n";
		#print "        <font color=#FF0000> $Trkymd $Trktim 時点のフレッツアイ申\し込み情報を取得します。</font>\n";

		print "        <table width=\"60%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >バーチャルユーザー検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（問い合わせ対応に使用しま～す。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";


		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZTRK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >メールマガジン新規登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの新規登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZLIST&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID >メールマガジンの即配信・配信予\約<br>変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンを配信したり、廃刊にしたりでーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MGZMAILHASSIN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID  target=\"_blank\" >メールマガジンの読者代理登録</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールマガジンの読者代理登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_MAILHASSIN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID target=\"_blank\" >一斉メール配信</a></font></b></font><br>\n";
		print "                <font size=\"2\">（メールアドレス、ハンドル名の一斉メール配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_ADDADCONTENT&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID target=\"_blank\" >広告の登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（広告の登録・変更・削除配信でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_GPRANK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID target=\"_blank\" >期間指定ＧＰランキング検索</a></font></b></font><br>\n";
		print "                <font size=\"2\">（期間指定ＧＰランキング検索でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "          <tr> \n";
		print "            <td> \n";
		print "              <div align=\"center\"><img src=\"$PCIMAGFILE/tittle.gif\" width=\"109\" height=\"40\"></div>\n";
		print "            </td>\n";
		print "            <td> \n";
		print "              <div align=\"center\"><br><font size=\"3\"><b><font size=\"4\"><a href=$PCSSL_20/$PCCGINAME_00?SC=DSP_DTMEMBTRK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID  target=\"_blank\">デベロッパーツールの登録・変更・削除</a></font></b></font><br>\n";
		print "                <font size=\"2\">（デベロッパーキットのソ\ース登録でーす。） </font></div><br>\n";
		print "            </td>\n";
		print "          </tr>\n";

		print "        </table>\n";


	}

	#print "<hr>\n";
	print "Copyright(c)2001-2002 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";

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
