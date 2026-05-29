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
sub DSP_HEAD2 {



##共通設定
	rdbt();



	$htmlheaddatas = "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	$htmlheaddatas .= "<html><!-- InstanceBegin template=\"/Templates/site.dwt\" codeOutsideHTMLIsLocked=\"false\" -->\n";
	$htmlheaddatas .= "<head>\n";
	$htmlheaddatas .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	$htmlheaddatas .= "<meta name=\"description\" content=\"ツクル君のエンターティナー！懸賞つき全国ランキングで図書券があたる！さらに商品券も！完全無料！ありがとうございます！\">\n";
	$htmlheaddatas .= "<meta name=\"keywords\" content=\"専用レンタルサーバ,専用サーバ,AT-LINK,あいねっとまこと,アイネットマコト,鶴丸,誠,つくるくん,tukuru,ツクルクン,ツクル君,ビンゴゲーム,モバイルサービス,ランキング懸賞,\">\n";
	$htmlheaddatas .= "<!-- InstanceBeginEditable name=\"doctitle\" -->\n";
	$htmlheaddatas .= "<title>バーチャルコネクション</title>\n";
	$htmlheaddatas .= "<!-- InstanceEndEditable --><script language=\"JavaScript\" type=\"text/JavaScript\">\n";
	$htmlheaddatas .= "<!--\n";
	$htmlheaddatas .= "function MM_swapImgRestore() { //v3.0\n";
	$htmlheaddatas .= "  var i,x,a=document.MM_sr; for(i=0;a&&i<a.length&&(x=a[i])&&x.oSrc;i++) x.src=x.oSrc;\n";
	$htmlheaddatas .= "}\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "function MM_preloadImages() { //v3.0\n";
	$htmlheaddatas .= "  var d=document; if(d.images){ if(!d.MM_p) d.MM_p=new Array();\n";
	$htmlheaddatas .= "    var i,j=d.MM_p.length,a=MM_preloadImages.arguments; for(i=0; i<a.length; i++)\n";
	$htmlheaddatas .= "    if (a[i].indexOf(\"#\")!=0){ d.MM_p[j]=new Image; d.MM_p[j++].src=a[i];}}\n";
	$htmlheaddatas .= "}\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "function MM_findObj(n, d) { //v4.01\n";
	$htmlheaddatas .= "  var p,i,x;  if(!d) d=document; if((p=n.indexOf(\"?\"))>0&&parent.frames.length) {\n";
	$htmlheaddatas .= "    d=parent.frames[n.substring(p+1)].document; n=n.substring(0,p);}\n";
	$htmlheaddatas .= "  if(!(x=d[n])&&d.all) x=d.all[n]; for (i=0;!x&&i<d.forms.length;i++) x=d.forms[i][n];\n";
	$htmlheaddatas .= "  for(i=0;!x&&d.layers&&i<d.layers.length;i++) x=MM_findObj(n,d.layers[i].document);\n";
	$htmlheaddatas .= "  if(!x && d.getElementById) x=d.getElementById(n); return x;\n";
	$htmlheaddatas .= "}\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "function MM_swapImage() { //v3.0\n";
	$htmlheaddatas .= "  var i,j=0,x,a=MM_swapImage.arguments; document.MM_sr=new Array; for(i=0;i<(a.length-2);i+=3)\n";
	$htmlheaddatas .= "   if ((x=MM_findObj(a[i]))!=null){document.MM_sr[j++]=x; if(!x.oSrc) x.oSrc=x.src; x.src=a[i+2];}\n";
	$htmlheaddatas .= "}\n";
	$htmlheaddatas .= "//-->\n";
	$htmlheaddatas .= "</script>\n";
	$htmlheaddatas .= "<!-- InstanceBeginEditable name=\"head\" --><!-- InstanceEndEditable -->\n";
	$htmlheaddatas .= "<link href=\"vmain.css\" rel=\"stylesheet\" type=\"text/css\">\n";
	$htmlheaddatas .= "<style type=\"text/css\">\n";
	$htmlheaddatas .= "<!--\n";
	$htmlheaddatas .= ".style1 {color: #FF3300}\n";
	$htmlheaddatas .= ".style3 {color: #FF3300; font-weight: bold; }\n";
	$htmlheaddatas .= "-->\n";
	$htmlheaddatas .= "</style>\n";
	$htmlheaddatas .= "</head>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<body leftmargin=\"0\" topmargin=\"0\" onLoad=\"MM_preloadImages('images/menunewtrk_a.gif','images/menulogin_a.gif','images/hajimetenew_a.gif','images/sudeninew_a.gif','images/rolenew_a.gif','images/tousensyanew_a.gif','images/infonew_a.gif','images/simainew_a.gif','images/trkupdnew.gif','images/trkupdnew_a.gif','images/mailnew.gif','images/mailnew_a.gif','images/syokainew.gif','images/syokainew_a.gif','images/taikainew.gif','images/taikainew_a.gif','images/syohintosennew.gif','images/syohintosennew_a.gif');prndatetime();\">\n";
	$htmlheaddatas .= "<table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td height=\"150\" colspan=\"2\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"150\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "      <tr>\n";
	$htmlheaddatas .= "        <td width=\"255\" height=\"100%\" rowspan=\"2\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td><a href=\"index.htm\"><img src=\"images/vconnew.gif\" width=\"255\" height=\"150\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "  </tr>\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "	<table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "    <td>\n";
	$htmlheaddatas .= "\n";


#	$htmlheaddatas .= "			<script language=\"JavaScript\">\n";
#	$htmlheaddatas .= "<!--\n";
#	$htmlheaddatas .= "if( (navigator.appName == 'Microsoft Internet Explorer') && (navigator.appVersion >= \"4.0\" ) ){\n";
#	$htmlheaddatas .= " document.writeln ('<a href=\"#\" onclick=\"window.external.addFavorite('+\"'http://www.anetm.com/m/','バーチャルコネクション');\"+'\"><font size=2 color=#9966FF>・お気に入りに追加する</font></a>');\n";
#	$htmlheaddatas .= "}\n";
#	$htmlheaddatas .= "// -->\n";
#	$htmlheaddatas .= "</script>	\n";

	$htmlheaddatas .= "	</td>\n";
	$htmlheaddatas .= "  </tr>\n";
	$htmlheaddatas .= "</table>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "	</td>\n";
	$htmlheaddatas .= "  </tr>\n";
	$htmlheaddatas .= "</table>\n";
	$htmlheaddatas .= "</td>\n";
	$htmlheaddatas .= "        <td width=\"600\" height=\"60\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"60\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td width=\"80\" height=\"60\" align=\"left\" valign=\"top\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image22','','images/menusyokai_a.gif',1)\"><img src=\"images/menusyokai.gif\" name=\"Image22\" width=\"80\" height=\"44\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            <td width=\"80\" align=\"left\" valign=\"top\"><a href=\"index.htm\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image23','','images/menulogout_a.gif',1)\"><img src=\"images/menulogout.gif\" name=\"Image23\" width=\"80\" height=\"44\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            <td width=\"320\" align=\"left\" valign=\"top\"><img src=\"images/youkoso3.gif\" width=\"320\" height=\"60\"></td>\n";
	$htmlheaddatas .= "          </tr>\n";
	$htmlheaddatas .= "        </table>\n";
	$htmlheaddatas .= "          </td>\n";
	$htmlheaddatas .= "        <td width=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td align=\"left\" valign=\"top\"><img src=\"images/headbar.gif\" width=\"100%\" height=\"11\"></td>\n";
	$htmlheaddatas .= "          </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td>\n";
	$htmlheaddatas .= "			\n";
	$htmlheaddatas .= "		<script language=JavaScript>\n";
	$htmlheaddatas .= "<!--\n";
	$htmlheaddatas .= "myLine = 3;                               // 乱数の数\n";
	$htmlheaddatas .= "myMes = new Array(                        // 画像の設定\n";
	$htmlheaddatas .= "  \"<img src=./images/ikinukihead.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/ikinukihead2a.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/ikinukihead2b.gif border=0 >\"\n";
	$htmlheaddatas .= ");\n";
	$htmlheaddatas .= "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	$htmlheaddatas .= "document.write(myMes[myRnd]);             // タグを表示する\n";
	$htmlheaddatas .= "//-->\n";
	$htmlheaddatas .= "</script>\n";
	$htmlheaddatas .= "			\n";
	$htmlheaddatas .= "			</td>\n";
	$htmlheaddatas .= "          </tr>\n";
	$htmlheaddatas .= "        </table></td>\n";
	$htmlheaddatas .= "        <td width=\"25\" align=\"left\" valign=\"top\"><img src=\"images/headbarright.gif\" width=\"25\" height=\"18\"></td>\n";
	$htmlheaddatas .= "        </tr>\n";
	$htmlheaddatas .= "      <tr>\n";
	$htmlheaddatas .= "        <td height=\"90\" colspan=\"3\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "		\n";
	$htmlheaddatas .= "          <table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "	\n";
	$htmlheaddatas .= "<!-- InstanceBeginEditable name=\"EditRegion4\" -->\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= " <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"2\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"30%\" ><img src=\"images/userroom2.gif\" ><br>\n";
	$htmlheaddatas .= "      <script language=JavaScript>\n";
	$htmlheaddatas .= "<!--\n";
	$htmlheaddatas .= "myLine = 9;                               // 乱数の数\n";
	$htmlheaddatas .= "myMes = new Array(                        // 画像の設定\n";
	$htmlheaddatas .= "  \"<img src=./images/yoseia2.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/yoseiwaraua2.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/yoseisyocka2.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/yoseinerua2.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/seityoa1.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/seityoa2.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/seityoa3.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/seityoa4.gif border=0 >\",\n";
	$htmlheaddatas .= "  \"<img src=./images/saiseinerua2.gif border=0 >\"\n";
	$htmlheaddatas .= ");\n";
	$htmlheaddatas .= "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	$htmlheaddatas .= "document.write(myMes[myRnd]);             // タグを侮ｦする\n";
	$htmlheaddatas .= "function openWin(url,winName,features) { \n";
	$htmlheaddatas .= "	     popWin = window.open(url,winName,features);\n";
	$htmlheaddatas .= "	     if(popWin.focus) popWin.focus();\n";
	$htmlheaddatas .= "	}\n";
	$htmlheaddatas .= "//-->\n";
	$htmlheaddatas .= "</script>\n";

	###$htmlheaddatas .= "「$THname 様 こんちは！」\n";


#時刻別に、メッセージを表示する
#また、お正月、誕生日、お盆、のメッセージをご用意

	if ($hour >= '06' and  $hour <= '10'){

		$htmlheaddatas .= "「$THname 様 おはよう！」\n";

	}elsif ($hour >= '11' and  $hour <= '17'){

		$htmlheaddatas .= "「$THname 様 こんちは！」\n";
	}else{

		$htmlheaddatas .= "「$THname 様 こんばんわ！」\n";
	}

	$htmlheaddatas .= "      </font>\n";
	$htmlheaddatas .= "<br clear=all>\n";

##Webテレビ
#if ($MembID eq '0000000011'){
	$PistrMGZID=$PCMGZID_02;
	$PistrMEMBID=$MembID;
	SQL_CHK_6017_MEMBIDMGZID();

###ツクル君の独りごとのときは、
	if ($intRet eq 1){

		#print "<SCRIPT language=javascript src=\"maweb.js\" ></SCRIPT>\n";
	}

#}


	#$htmlheaddatas .= "      </font>\n";
	#$htmlheaddatas .= "<br clear=all>\n";

	




	#メッセージの一覧を取得
	$PistrMEMBID=$MembID;
	SQL_CHK_6150_MSGIDALL();
	#レコード件数の乱数で、ループして決定する
	if ($intRet eq 0){
		#$htmlheaddatas .= "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$htmlheaddatas .= "<br>\n";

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

		#$htmlheaddatas .= "        <tr> \n";
		#$htmlheaddatas .= "          <td  bgcolor=#FFFFFF>\n";


		#$htmlheaddatas .= "<br>\n";
#		$htmlheaddatas .= "      <script language=JavaScript>\n";
#		$htmlheaddatas .= "<!--\n";
#		$htmlheaddatas .= "myLine = 9;                               // 乱数の数\n";
#		$htmlheaddatas .= "myMes = new Array(                        // 画像の設定\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/yoseia2.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/yoseiwaraua2.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/yoseisyocka2.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/yoseinerua2.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/seityoa1.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/seityoa2.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/seityoa3.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/seityoa4.gif border=0 aligin=left >\",\n";
#		$htmlheaddatas .= "  \"<img src=$PCIMAGFILE/saiseinerua2.gif border=0 aligin=left >\"\n";
#		$htmlheaddatas .= ");\n";
#		$htmlheaddatas .= "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
#		$htmlheaddatas .= "document.write(myMes[myRnd]);             // タグを表示する\n";
#		$htmlheaddatas .= "//-->\n";
#		$htmlheaddatas .= "</script>\n";

		$htmlheaddatas .= "「$THname $TVMsgnam」\n";
		$htmlheaddatas .= "<br clear=all>\n";

		#$htmlheaddatas .= "          </td>\n";
		#$htmlheaddatas .= "        </tr> \n";

	}







	$htmlheaddatas .= "                  </td>\n";
	$htmlheaddatas .= "                  <td align=\"left\" valign=\"top\" width=\"70%\" >\n";
	$htmlheaddatas .= "       <table border=1 width=\"500\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";
	$htmlheaddatas .= "        <tr> \n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" ><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\">$THname </font></a</td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\">$Email </font></a</td>\n";
	$htmlheaddatas .= "        </tr>\n";
	$htmlheaddatas .= "        <tr> \n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF><font size=\"2\"color=#FFFFFF>ＧＰ</font></td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=\"2\">$Gp GP </font></a></td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF><font size=\"2\"color=#FFFFFF>今月獲得ＧＰ</font></td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\">\n";
	$htmlheaddatas .= "$GetMonGp \n";
	$htmlheaddatas .= "GP </font></a></td>\n";
	$htmlheaddatas .= "        </tr>\n";
	$htmlheaddatas .= "        <tr> \n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\"color=#FFFFFF>今月月間順位</font></a></td>\n";

	if ($Nowrank eq -2){
		$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>集計しています</b></font></a></td>\n";
	}elsif ($Nowrank < 1){
		$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>1000 位超過 </b></font></a></td>\n";
	}else{
		$htmlheaddatas .= "          <td width=\"25%\" height=\"5\"><a href=\"gprankvw.htm\" target=\"_blank\"><font size=\"2\" color=\"#0000FF\"><b>$Nowrank 位 </b></font></a></td>\n";
	}


	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF><font size=\"2\"color=#FFFFFF>ログイン</font></td>\n";
	$htmlheaddatas .= "          <td width=\"25%\" height=\"5\">$Login</td>\n";
	$htmlheaddatas .= "        </tr>\n";
	$htmlheaddatas .= "      </table>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "       <table border=0 cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#9999FF align=\"right\" height=\"10\" >\n";
	$htmlheaddatas .= "        <tr> \n";
	$htmlheaddatas .= "          <td>\n";
	$htmlheaddatas .= "$now 時点の情報です。\n";
	$htmlheaddatas .= "          </td>\n";
	$htmlheaddatas .= "        </tr> \n";
	$htmlheaddatas .= "      </table>\n";
	$htmlheaddatas .= "                  </td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<!-- InstanceEndEditable -->\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "	\n";
	$htmlheaddatas .= "	</td>\n";
	$htmlheaddatas .= "  </tr>\n";
	$htmlheaddatas .= "</table>\n";
	$htmlheaddatas .= "</td>\n";
	$htmlheaddatas .= "        </tr>\n";
	$htmlheaddatas .= "    </table>\n";
	$htmlheaddatas .= "    </td>\n";
	$htmlheaddatas .= "  </tr>\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "      <tr>\n";
	$htmlheaddatas .= "        <td height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td width=\"15\" height=\"35\" align=\"left\" valign=\"top\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image25','','images/trkupdnew_a.gif',1)\"><img src=\"images/trkupdnew.gif\" name=\"Image25\" width=\"135\" height=\"35\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "          </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"1\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "                  <td align=\"left\" valign=\"top\">&nbsp;</td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "            </td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td height=\"35\" align=\"left\" valign=\"top\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_USERMAIL&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image26','','images/mailnew_a.gif',1)\"><img src=\"images/mailnew.gif\" name=\"Image26\" width=\"135\" height=\"35\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"1\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "                  <td align=\"left\" valign=\"top\">&nbsp;</td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "            </td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td height=\"35\" align=\"left\" valign=\"top\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBSYOHIN&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image27','','images/syohintosennew_a.gif',1)\"><img src=\"images/syohintosennew.gif\" name=\"Image27\" width=\"135\" height=\"35\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"1\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "                  <td align=\"left\" valign=\"top\">&nbsp;</td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "            </td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td height=\"35\" align=\"left\" valign=\"top\"><a href=\"info.htm\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image28','','images/infonew_a.gif',1)\"><img src=\"images/infonew.gif\" name=\"Image28\" width=\"135\" height=\"35\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td align=\"left\" valign=\"top\"><table width=\"100%\" height=\"1\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "                  <td align=\"left\" valign=\"top\">&nbsp;</td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "            </td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td height=\"35\" align=\"left\" valign=\"top\"><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBKAIYAKU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" onMouseOut=\"MM_swapImgRestore()\" onMouseOver=\"MM_swapImage('Image29','','images/taikainew_a.gif',1)\"><img src=\"images/taikainew.gif\" name=\"Image29\" width=\"135\" height=\"35\" border=\"0\"></a></td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "          <tr>\n";
	$htmlheaddatas .= "            <td height=\"100%\" align=\"left\" valign=\"top\"><table width=\"100%\" height=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
	$htmlheaddatas .= "                <tr>\n";
	$htmlheaddatas .= "                  <td width=\"15\" height=\"100%\" align=\"left\" valign=\"top\"><img src=\"images/leftbar.gif\" width=\"15\" height=\"100%\"></td>\n";
	$htmlheaddatas .= "                  <td height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<br />\n";

##SSLパスポート
#	$htmlheaddatas .= "<SCRIPT LANGUAGE=JavaScript1.1 type=\"text/javascript\" src=\"/ssl/ssljs.js\"> </SCRIPT>\n";
#	$htmlheaddatas .= "<NOSCRIPT>\n";
#	$htmlheaddatas .= "<form action=\"https://www.login.secomtrust.net/customer/customer/pfw/CertificationPage.do\" name=\"CertificationPageForm\" method=\"post\" target=\"_blank\" style=\"margin:0px;\"> \n";
#	$htmlheaddatas .= "<input type=\"image\" src=\"/ssl/B0019607.gif\" width=\"46\" height=\"88\" name=\"Sticker\" alt=\"クリックして証明書の内容をご確認ください\" oncontextmenu=\"return false\"> \n";
#	$htmlheaddatas .= "<input type=\"hidden\" name=\"Req_ID\" value=\"4320940814\">\n";
#	$htmlheaddatas .= "</form>\n";
#	$htmlheaddatas .= "</NOSCRIPT> \n";
##SSLパスポート


	$htmlheaddatas .= "<br />\n";
	$htmlheaddatas .= "<br />\n";
	$htmlheaddatas .= "        <a href=\"http://www.anetm.com/ATLINK/\" target=\"_blank\"><font size=\"2\" color=\"#003399\">● \n";
	$htmlheaddatas .= "        </font></a>\n";
	$htmlheaddatas .= "        <a href=\"http://www.anetm.com/atlink/\" target=\"_blank\"><font size=\"2\" color=\"#003399\">２４時間３６５日の安心をあなたにAT-LINK専用サーバ・サービスお勧めのサーバです。 \n";
	$htmlheaddatas .= "        </font></a>		<br />\n";
	$htmlheaddatas .= "        <br />\n";
	$htmlheaddatas .= "        <a href=\"http://www.anetm.com/\" target=\"_blank\"><img src=\"images/anetms.gif\"  border=\"0\" alt=\"アイネットマコト\"></a>\n";
	$htmlheaddatas .= "<br>\n";
#	$htmlheaddatas .= "<font color=\"#003399\">アイネットマコト</font><br>\n";
#	$htmlheaddatas .= "<font color=\"#CCCCCC\">このサイトはリンクフリーです</font>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "</td>\n";
	$htmlheaddatas .= "                </tr>\n";
	$htmlheaddatas .= "              </table>\n";
	$htmlheaddatas .= "            </td>\n";
	$htmlheaddatas .= "            </tr>\n";
	$htmlheaddatas .= "        </table></td>            <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "		\n";
	$htmlheaddatas .= "		<table width=\"100%\" border=\"0\" cellpadding=\"5\" cellspacing=\"5\">\n";
	$htmlheaddatas .= "  <tr>\n";
	$htmlheaddatas .= "    <td width=\"100%\" align=\"left\" valign=\"top\">\n";
	$htmlheaddatas .= "	\n";
	$htmlheaddatas .= "<table width=\"100%\" height=\"100%\" cellpadding=0 cellspacing=0>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<tr height=1>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#9966FF width=5></td>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF></td><td bgcolor=#9966FF width=2></td>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF width=1></td><td width=5></td>\n";
	$htmlheaddatas .= "</tr>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<tr height=5>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#ffffff width=5></td>\n";
	$htmlheaddatas .= "<td bgcolor=#ffffff></td><td bgcolor=#ffffff width=2></td>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF width=1></td><td width=5></td>\n";
	$htmlheaddatas .= "</tr>\n";
	$htmlheaddatas .= "\n";
	$htmlheaddatas .= "<tr>\n";
	$htmlheaddatas .= "<td bgcolor=#9966FF width=1></td><td bgcolor=#ffffff width=5></td>\n";
	$htmlheaddatas .= "<td align=\"left\" valign=\"top\" bgcolor=#ffffff>\n";
	$htmlheaddatas .= "<!-- InstanceBeginEditable name=\"EditRegion1\" -->\n";
	$htmlheaddatas .= "\n";

	print $htmlheaddatas;

}
1;
