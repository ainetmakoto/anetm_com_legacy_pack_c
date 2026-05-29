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
sub DSP_MGZDMTRKKAKU {


	#開始時刻（時）0～23
	$PistrTRIMSTR = $Maxseq7;
	COV_TRIMSTR();
	$Maxseq7=$PistrTRIMSTR;

	#開始時刻（分）0～59
	$PistrTRIMSTR = $Maxseq8;
	COV_TRIMSTR();
	$Maxseq8=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mailtitle;
	COV_TRIMSTR();
	$Mailtitle=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mailfrom;
	COV_TRIMSTR();
	$Mailfrom=$PistrTRIMSTR;

	$PistrTRIMSTR = $MailtypeID;
	COV_TRIMSTR();
	$MailtypeID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Melmagx;
	COV_TRIMSTR();
	$Melmagx=$PistrTRIMSTR;


	if (length($Maxseq7) eq 0 ) {
		$InputErrMsg1 = "開始時刻（時）を入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq7 =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "開始時刻（時）を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq7 < 0 or $Maxseq7 > 23 ) {
		$InputErrMsg1 = "開始時刻（時）を 0～23 の範囲で入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Maxseq8) eq 0 ) {
		$InputErrMsg1 = "開始時刻（分）を入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq8 =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "開始時刻（分）を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Maxseq8 < 0 or $Maxseq7 > 59 ) {
		$InputErrMsg1 = "開始時刻（分）を 0～59 の範囲で入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Mailtitle) eq 0 ) {
		$InputErrMsg1 = "件名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Mailfrom) eq 0 ) {
		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Mailfrom =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Mailfrom =~ /\,/)  {
		$InputErrMsg1 = "Ｆｒｏｍ　ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}

	if (length($Mailtitle) eq 0 ) {
		$InputErrMsg1 = "件名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Melmagx) eq 0 ) {
		$InputErrMsg1 = "メールマガジンの内容を入力してください。";
		DSP_INPUTERRMSG();
	}

#開始時刻は、00:00:00の形式にします。


	$Maxseq10=substr($Maxseq7 + 100,1,2).':'.substr($Maxseq8 + 100,1,2).':'.'00';

#開始日付は、YYYYMMDDの形式にします。
	$Maxseq9=substr($SYearID + 10000,1,4).substr($SMonthID + 100,1,2).substr($SDayID + 100,1,2);


	$PistrSINGQSTR = $Mailtitle;
	COV_SINGQSTR();
	$CMailtitle=$PistrSINGQSTR;

	$PistrSINGQSTR = $Mailfrom;
	COV_SINGQSTR();
	$CMailfrom=$PistrSINGQSTR;

	$PistrSINGQSTR = $MailtypeID;
	COV_SINGQSTR();
	$CMailtypeID=$PistrSINGQSTR;

	$PistrMELMAGXSTR = $Melmagx;
	COV_MELMAGXSTR();
	$CMelmagx=$PistrMELMAGXSTR;



	$PistrTAGSTR = $Mailtitle;
	COV_TAGSTR();
	$TMailtitle=$PistrTAGSTR;

	$PistrTAGSTR = $Mailfrom;
	COV_TAGSTR();
	$TMailfrom=$PistrTAGSTR;

	$PistrTAGSTR = $MailtypeID;
	COV_TAGSTR();
	$TMailtypeID=$PistrTAGSTR;

	$PistrTAGSTR2 = $Melmagx;
	COV_TAGSTR2();
	$TMelmagx=$PistrTAGSTR2;



	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジン配信予\約登録確認ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	#print "<SCRIPT language=JavaScript>\n";
	#print "<!--\n";
	#print "function doIt(stcall,act)\n";
	#print "{\n";
	#print "	document.Form.AC.value = act;\n";
	#print "	document.Form.SC.value = stcall;\n";
	#print "	document.Form.submit();\n";
	#print "}\n";
	#print "//-->\n";
	#print "</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#F0FDFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";


	if ($Maxseq12 eq 'DEL'){

		print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MGZDMTRKDELOK\" >\n";

	}else{

		print "	<INPUT TYPE=hidden NAME=SC  VALUE=\"DSP_MGZDMTRKOK\" >\n";

	}

	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Maxseq5\"  NAME=\"MAXSEQ5\" >\n";
	print "	<INPUT TYPE=hidden NAME=MEMBID value=\"$MembID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Maxseq12\"  NAME=\"MAXSEQ12\" >\n";


	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##基本情報
	#開始日付（YYYYMMDD）
	print "	<INPUT TYPE=hidden NAME=MAXSEQ9 value=\"$Maxseq9\" >\n";
	#開始時刻（時:分:秒）
	print "	<INPUT TYPE=hidden NAME=MAXSEQ10 value=\"$Maxseq10\" >\n";


##メールマガジン主基本
	print "	<INPUT TYPE=hidden NAME=MAILTYPEID value=\"$CMailtypeID\" >\n";

##メールマガジン内容
	print "	<INPUT TYPE=hidden NAME=MAILTITLE value=\"$CMailtitle\" >\n";
	print "	<INPUT TYPE=hidden NAME=MAILFROM value=\"$CMailfrom\" >\n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX\" value=\"$CMelmagx\" >\n";


	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";
	#print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	#print "        <tr> \n";

	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジン配信予\約情報登録確認ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";

	if ($Maxseq12 eq 'DEL'){

		print "          <p><font size=\"3\"><b>このメールマガジンの配信を取り消します。</b><br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">確定ボタンを押すと、取り消しが完了します。<br>\n";
		print "            </font></p>\n";

	}else{
		print "          <p><font size=\"2\">メールマガジン配信予\約情報登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">ここで登録後、すぐに配信することが可能\です。<br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">実際の配信件数は、予\約した日付と時刻の時点での購読者を対象とします。<br>\n";
		print "            </font></p>\n";
		print "          <p><font size=\"2\">このため、現時点での購読希望者より若干の増減が発生します。<br>\n";
		print "            </font></p>\n";
	}

	print "        </blockquote>\n";

	print "        <hr>\n";
	print "        <blockquote> \n";




#配信予約対象のメールマガジンを表示します。
	$PistrMGZID=$MgzID;
	SQL_CHK_6910_MGZID();
	$sthu = $sth;
	if ($intRet eq 0){
	#ユーザー該当なし


		print "            <p>配信できるメールマガジンはありません。</p>\n";


	}else{


		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$MgzID = $ref->{'MGZID'};
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


			#イメージの取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6914_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzimg = $ref->{'MGZIMG'};
				$Vmail .= "$Mgzimg";

			}

			$Mgzimg=$Vmail;



			#説明の取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6915_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzset = $ref->{'MGZSET'};
				$Vmail .= "$Mgzset";

			}

			$Mgzset=$Vmail;







			$PistrTRIMSTR = $Melmagnam;
			COV_TRIMSTR();
			$Melmagnam=$PistrTRIMSTR;

			$PistrTRIMSTR = $Bigmsg;
			COV_TRIMSTR();
			$Bigmsg=$PistrTRIMSTR;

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



			$MSyuki='';
			if ($Hkmon eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '月曜日';
				}else{
					$MSyuki = $MSyuki.',月曜日';
				}
				$CHkmon=1;
			}else{
				$CHkmon=0;
			}
			if ($Hktue eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '火曜日';
				}else{
					$MSyuki = $MSyuki.',火曜日';
				}
				$CHktue=1;
			}else{
				$CHktue=0;
			}
			if ($Hkweb eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '水曜日';
				}else{
					$MSyuki = $MSyuki.',水曜日';
				}
				$CHkweb=1;
			}else{
				$CHkweb=0;
			}
			if ($Hkthu eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '木曜日';
				}else{
					$MSyuki = $MSyuki.',木曜日';
				}
				$CHkthu=1;
			}else{
				$CHkthu=0;
			}
			if ($Hkfri eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '金曜日';
				}else{
					$MSyuki = $MSyuki.',金曜日';
				}
				$CHkfri=1;
			}else{
				$CHkfri=0;
			}
			if ($Hksat eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '土曜日';
				}else{
					$MSyuki = $MSyuki.',土曜日';
				}
				$CHksat=1;
			}else{
				$CHksat=0;
			}
			if ($Hksun eq '1' ) {
				if (length($MSyuki) eq 0){
					$MSyuki = '日曜日';
				}else{
					$MSyuki = $MSyuki.',日曜日';
				}
				$CHksun=1;
			}else{
				$CHksun=0;
			}



			$PistrTAGSTR = $Melmagnam;
			COV_TAGSTR();
			$TMelmagnam=$PistrTAGSTR;

			$PistrTAGSTR = $Bigmsg;
			COV_TAGSTR();
			$TBigmsg=$PistrTAGSTR;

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


			$MgzIDChk="";
			#ユーザーがこのマガジンを購読しているかをチェックします。
			$PistrMEMBID=$MembID;
			$PistrMGZID=$MgzID;
			SQL_CHK_6017_MEMBIDMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし
			
			}else{
				$MgzIDChk='checked';
			}

			print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
			print "        <tr bgcolor=\"#FF66CC\"> \n";
			print "          <td colspan=\"2\"> \n";
			print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td height=\"198\" width=\"34%\"> \n";
			print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




			#イメージファイルを改行で分解取得する
			$Kseq=0;
			$Spoint=0;

			$PistrDQKSTR=$Mgzimg;
			COV_DQKSTR();
			$Mgzimg=$PistrDQKSTR;

			$TLength=length($Mgzimg);

			$EFlg=0;

			while(1) {
				$Kseq++;
				$SStr=substr($Mgzimg,$Spoint,1);
				$SStr2=substr($Mgzimg,$Spoint,16);
				$SLength=length($SStr);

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

					if (length($Mgzimgs) eq 0){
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

			#print "                    <input type=\"checkbox\" name=\"$MgzID\" value=\"$MgzIDChk\">\n";

			$Ukchk = 'UK'.$r;
			print "        <input type=checkbox name=$Ukchk  $MgzIDChk >\n";
			$Uklst = 'UL'.$r;
			print "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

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
			print "              <a href=mailto:$Email\">$Email</a>\n";
			print "              <br>\n";
			print "              <b>URL</b>：\n";
			print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
			print "              <br>\n";
			print "            </p>\n";


			print "            </blockquote> \n";


		}


	}


	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"3\"><b>★メールマガジン配信予\約情報登録　確認★</b></font><font size=\"3\"><font size=\"2\"><br>\n";
	print "            </b></font></p>\n";


	print "                <center> \n";

	print "              <table  border=\"0\" > \n";
	print "                <tr>  \n";
	print "                  <td  bgcolor=\"#CCFFFF\" >  \n";
	print "                    配信開始日付・時刻 （予\約）\n";
	print "                  </td> \n";
	print "                  <td  bgcolor=\"#66CCFF\" >  \n";
	print "                    西暦 $SYearID 年 $SMonthID 月 $SDayID 日 $Maxseq10 から配信する。\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td >メールマガジン内容</td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" height=\"407\"> \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#CCFFFF\" height=\"25\">件名</td>\n";
	print "                  <td width=\"85%\" bgcolor=\"#66CCFF\" height=\"25\"> \n";
	print "                    $TMailtitle\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#CCFFFF\" height=\"25\">Fromメールアドレス</td>\n";
	print "                  <td width=\"85%\" bgcolor=\"#66CCFF\" height=\"25\"> \n";
	print "                    $TMailfrom\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" height=\"20\"> \n";
	print "                    <p>  メールマガジン</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br></font></p>\n";
	print "                  </td>\n";

	print "                  <td bgcolor=\"#00CCCC\"> <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";


	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";

	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td width=\"45%\" bgcolor=\"#CCFFFF\" height=\"25\">Ｅメール形式</td>\n";
	print "                  <td width=\"55%\" bgcolor=\"#66CCFF\" height=\"25\"> \n";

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

#メールマガジンの変更は不可。変更したい場合は、一度取り消して、再登録が必要です。
	if ($Maxseq12 eq 'DEL'){

		#print "                        <input type=\"button\" name=\"Submitm\" value=\"取り消し 確定\"  onClick=doIt('DSP_MGZDMTRKDELOK','')>\n";
		print "                        <input type=\"Submit\" name=\"Submitm\" value=\"取り消し 確定\"  >\n";
	}else{

		#print "                        <input type=\"button\" name=\"Submitm\" value=\"確定\"  onClick=doIt('DSP_MGZDMTRKOK','')>\n";
		print "                        <input type=\"Submit\" name=\"Submitm\" value=\"確定\"  >\n";

	}
	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "              </center>\n";
	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";

	#print "          </form>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\">Copyright(c)2000Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

