#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZTRKKAKU {



	$PistrTRIMSTR = $Melmagnam;
	COV_TRIMSTR();
	$Melmagnam=$PistrTRIMSTR;

	$PistrTRIMSTR = $Bigmsg;
	COV_TRIMSTR();
	$Bigmsg=$PistrTRIMSTR;

	$PistrTRIMSTR = $Simei;
	COV_TRIMSTR();
	$Simei=$PistrTRIMSTR;

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;

	$PistrTRIMSTR = $Url;
	COV_TRIMSTR();
	$Url=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mgzimg;
	COV_TRIMSTR();
	$Mgzimg=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mgzset;
	COV_TRIMSTR();
	$Mgzset=$PistrTRIMSTR;

	$PistrTRIMSTR = $Hksyuki;
	COV_TRIMSTR();
	$Hksyuki=$PistrTRIMSTR;



	
	if (sub_p16strlength($Melmagnam) eq 0 ) {
		$InputErrMsg1 = "メールマガジン名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Bigmsg) eq 0 ) {
		$InputErrMsg1 = "ヘッダコメントを入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}


#	if (sub_p16strlength($Url) eq 0 ) {
#		$InputErrMsg1 = "ＵＲＬを入力してください。";
#		DSP_INPUTERRMSG();
#	}
#
#
#
#	if (sub_p16strlength($Mgzimg) eq 0 ) {
#		$InputErrMsg1 = "懸賞賞品のイメージファイルを少なくとも一つ入力してください。";
#		DSP_INPUTERRMSG();
#	}
#
#	if (sub_p16strlength($Mgzset) eq 0 ) {
#		$InputErrMsg1 = "懸賞の説明・情報の説明を入力してください。";
#		DSP_INPUTERRMSG();
#	}


	$MSyuki='';
	if ($Hkmon eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '月曜日';
		}else{
			$MSyuki = $MSyuki.',月曜日';
		}
		$CHkmon=1;
	}else{
		$CHkmon=0;
	}
	if ($Hktue eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '火曜日';
		}else{
			$MSyuki = $MSyuki.',火曜日';
		}
		$CHktue=1;
	}else{
		$CHktue=0;
	}
	if ($Hkweb eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '水曜日';
		}else{
			$MSyuki = $MSyuki.',水曜日';
		}
		$CHkweb=1;
	}else{
		$CHkweb=0;
	}
	if ($Hkthu eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '木曜日';
		}else{
			$MSyuki = $MSyuki.',木曜日';
		}
		$CHkthu=1;
	}else{
		$CHkthu=0;
	}
	if ($Hkfri eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '金曜日';
		}else{
			$MSyuki = $MSyuki.',金曜日';
		}
		$CHkfri=1;
	}else{
		$CHkfri=0;
	}
	if ($Hksat eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '土曜日';
		}else{
			$MSyuki = $MSyuki.',土曜日';
		}
		$CHksat=1;
	}else{
		$CHksat=0;
	}
	if ($Hksun eq 'on' ) {
		if (sub_p16strlength($MSyuki) eq 0){
			$MSyuki = '日曜日';
		}else{
			$MSyuki = $MSyuki.',日曜日';
		}
		$CHksun=1;
	}else{
		$CHksun=0;
	}





	$PistrSINGQSTR = $Melmagnam;
	COV_SINGQSTR();
	$CMelmagnam=$PistrSINGQSTR;

	$PistrSINGQSTR = $Bigmsg;
	COV_SINGQSTR();
	$CBigmsg=$PistrSINGQSTR;

	$PistrSINGQSTR = $Simei;
	COV_SINGQSTR();
	$CSimei=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$CEmail=$PistrSINGQSTR;

	$PistrSINGQSTR = $Url;
	COV_SINGQSTR();
	$CUrl=$PistrSINGQSTR;

	$PistrSINGQSTR = $Mgzimg;
	COV_SINGQSTR();
	$CMgzimg=$PistrSINGQSTR;

	$PistrSINGQSTR = $Mgzset;
	COV_SINGQSTR();
	$CMgzset=$PistrSINGQSTR;

	$PistrSINGQSTR = $Hksyuki;
	COV_SINGQSTR();
	$CHksyuki=$PistrSINGQSTR;





	$PistrTAGSTR = $Melmagnam;
	COV_TAGSTR();
	$TMelmagnam=$PistrTAGSTR;

	$PistrTAGSTR = $Bigmsg;
	COV_TAGSTR();
	$TBigmsg=$PistrTAGSTR;

	$PistrTAGSTR = $Simei;
	COV_TAGSTR();
	$TSimei=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Url;
	COV_TAGSTR();
	$TUrl=$PistrTAGSTR;

	$PistrTAGSTR = $Mgzimg;
	COV_TAGSTR();
	$TMgzimg=$PistrTAGSTR;

	$PistrTAGSTR = $Mgzset;
	COV_TAGSTR();
	$TMgzset=$PistrTAGSTR;

	$PistrTAGSTR = $Hksyuki;
	COV_TAGSTR();
	$THksyuki=$PistrTAGSTR;


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジン登録</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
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

	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##メンバー基本情報

	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGNAM\" value=\"$CMelmagnam\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"BIGMSG\" value=\"$CBigmsg\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SIMEI\" value=\"$CSimei\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"URL\" value=\"$CUrl\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HKSYUKI\" value=\"$CHksyuki\" >\n";


	print "	<INPUT TYPE=hidden NAME=HKMON value=\"$CHkmon\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKTUE value=\"$CHktue\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKWEB value=\"$CHkweb\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKTHU value=\"$CHkthu\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKFRI value=\"$CHkfri\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKSAT value=\"$CHksat\" >\n";
	print "	<INPUT TYPE=hidden NAME=HKSUN value=\"$CHksun\" >\n";



##オリジナル懸賞明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MGZIMG\" value=\"$CMgzimg\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MGZSET\" value=\"$CMgzset\" >\n";


	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジン情報登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\">メールマガジン情報登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";

	print "        <hr>\n";


	print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	print "        <tr bgcolor=\"#FF66CC\"> \n";
	print "          <td colspan=\"2\"> \n";
	print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td height=\"198\" width=\"34%\"> \n";
	#print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\"><img src=\"$TMgzimg\"  border=\"0\"></a></div>\n";
	print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




	#イメージファイルを改行で分解取得する
	$Kseq=0;
	$Spoint=0;

	$PistrDQKSTR=$Mgzimg;
	COV_DQKSTR();
	$Mgzimg=$PistrDQKSTR;

	$TLength=sub_p16strlength($Mgzimg);

	$EFlg=0;

	while(1) {
		$Kseq++;
		$SStr=substr($Mgzimg,$Spoint,1);
		$SStr2=substr($Mgzimg,$Spoint,16);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>"){


			#$PistrTAGSTR = $Mgzimgs;
			#COV_TAGSTR();
			#$TMgzimg=$PistrTAGSTR;

			$EFlg=1;


			$PistrTRIMSTR = $Mgzimgs;
			COV_TRIMSTR();
			$Mgzimgs=$PistrTRIMSTR;

			if (sub_p16strlength($Mgzimgs) eq 0){
			#イメージなし				
			}else{
				print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

			}

			$Mgzimgs="";
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			$Mgzimgs=$Mgzimgs.$SStr;
		}
		$EFlg=0;	
	
	}	


	print "            </a></div>\n";
	print "          </td>\n";
	print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
	print "            <div align=\"center\"> \n";
	print "              <p><br>\n";
	print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
	print "              <p><font size=\"2\">\n";

	print "$TMgzset\n";

	print "               </font></p>\n";
	print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
	print "                <tr> \n";
	print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
	print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"20%\"><font size=\"2\">登録</font></td>\n";
	print "                  <td width=\"80%\"><font size=\"2\">　クリック　→　 \n";
	print "                    <input type=\"checkbox\" name=\"checkbox2\" value=\"checkbox\">\n";
	print "                    </font></td>\n";
	print "                </tr>\n";
	print "              </table>\n";
	print "              <font size=\"1\">（※解除はクリックを外してください。）</font></div>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";












	print "        <blockquote> \n";

	print "            <p>\n";
	print "              <b>E-mailアドレス</b>： \n";
	print "              $Email\n";
	print "              <br>\n";
	print "              <b>URL</b>：\n";
	print "              $Url\n";
	print "              <br>\n";
	print "            </p>\n";


	print "            </blockquote> \n";






	print "            <center> \n";

	if ($MgzID eq $PCSYSTEMUSER_99 or sub_p16strlength($MgzID) eq 0){
	#登録
		print "                        <input type=\"button\" name=\"buttonm\" value=\"確定\"  onClick=doIt('DSP_MGZTRKOK','')>\n";
	}else{
	#変更
		print "                        <input type=\"button\" name=\"buttonm\" value=\"変更確定\"  onClick=doIt('DSP_MGZTRKOK','')>\n";
	}

	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "            </center>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";


	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";
	print "      <p>　</p>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "      <blockquote>\n";
	print "        <blockquote> \n";
	print "          <blockquote> \n";
	print "            <p>　</p>\n";
	print "          </blockquote>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

