#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDM {

#	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
#
#
#	#引数に値をセット
#	$PistrMEMBID = $MembID;		  
#	$PistrNKYYMD = $XNkyymd;		  
#	$PistrNKYTIM = $XNkytim;		  
#	#DUPユーザーのﾁｪｯｸ
#	CHK_ANMMEMB();


	print "Content-type: text/html\n\n";

##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();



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

	print "\n";
	print "\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MGZDMOK\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



	print "<center>\n";


	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td align=\"left\" valign=\"top\">\n";

	print "<font size=\"3\" color=#FF6600><b>メールマガジン購読または解除の設定を行う画面です。</b></font><br>\n";

	#print "マガジンは、週刊です。（毎週火曜配信）<br>\n";
	#print "<br>\n";
	print "購読する・しないは、ユーザー様の意志にお任せしています。<br>\n";
	print "購読する場合は、購読にチェックをいれます。\n";
	print "購読をしない、または解除する場合は、購読のチェックをはずします。<br>\n";
	print "<br>\n";
	print "下記のメールマガジンには、ランキング懸賞の入賞の為に必要なＢＰが獲得できる「ツクル君のスピードくじ」が各マガジンごとに付いて来ます。<br>\n";
	print "<font size=\"3\" ><b>下記でチェックを入れる、または、はずした後「これで設定する」ボタンをおしてねっ</b></font><br>\n";
	print "<br>\n";
	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td>\n";








#登録しているメールマガジンすべてを表示します。
	SQL_CHK_6910_ALL();
	$sthu = $sth;
	if ($intRet eq 0){
	#ユーザー該当なし


		print "            <p>購読できるメールマガジンはありません。</p>\n";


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

			if ($PCMGZID_01 eq $MgzID){
			#会報誌は必須です。


				$MgzIDChk="";
				#ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_6017_MEMBIDMGZID();
				if ($intRet eq 0){
				#ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}

				$Ukchk = 'UK'.$r;
				print "        <input type=hidden name=$Ukchk value=\"$MgzIDChk\"  >\n";
				$Uklst = 'UL'.$r;
				print "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}elsif ($PCMGZID_03 eq $MgzID){
			#会報誌は必須です。


				$MgzIDChk="";
				#ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_6017_MEMBIDMGZID();
				if ($intRet eq 0){
				#ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}

				$Ukchk = 'UK'.$r;
				print "        <input type=hidden name=$Ukchk value=\"$MgzIDChk\"  >\n";
				$Uklst = 'UL'.$r;
				print "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}elsif ($PCMGZID_04 eq $MgzID){
			#会報誌は必須です。(i)


				$MgzIDChk="";
				#ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_6017_MEMBIDMGZID();
				if ($intRet eq 0){
				#ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}

				$Ukchk = 'UK'.$r;
				print "        <input type=hidden name=$Ukchk value=\"$MgzIDChk\"  >\n";
				$Uklst = 'UL'.$r;
				print "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}else{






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
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '月曜日';
					}else{
						$MSyuki = $MSyuki.',月曜日';
					}
					$CHkmon=1;
				}else{
					$CHkmon=0;
				}
				if ($Hktue eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '火曜日';
					}else{
						$MSyuki = $MSyuki.',火曜日';
					}
					$CHktue=1;
				}else{
					$CHktue=0;
				}
				if ($Hkweb eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '水曜日';
					}else{
						$MSyuki = $MSyuki.',水曜日';
					}
					$CHkweb=1;
				}else{
					$CHkweb=0;
				}
				if ($Hkthu eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '木曜日';
					}else{
						$MSyuki = $MSyuki.',木曜日';
					}
					$CHkthu=1;
				}else{
					$CHkthu=0;
				}
				if ($Hkfri eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '金曜日';
					}else{
						$MSyuki = $MSyuki.',金曜日';
					}
					$CHkfri=1;
				}else{
					$CHkfri=0;
				}
				if ($Hksat eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
						$MSyuki = '土曜日';
					}else{
						$MSyuki = $MSyuki.',土曜日';
					}
					$CHksat=1;
				}else{
					$CHksat=0;
				}
				if ($Hksun eq '1' ) {
					if (sub_p16strlength($MSyuki) eq 0){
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

				print "      <table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
				print "        <tr bgcolor=\"#FF66CC\"> \n";
				print "          <td colspan=\"2\"> \n";
				print "            <font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font>\n";
				print "          </td>\n";
				print "        </tr>\n";

				#print "        <tr> \n";
				#print "          <td height=\"198\" width=\"34%\"> \n";
				#print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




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
				##			print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

						}

						$Mgzimgs="";
						$Spoint=$Spoint+15;

					}

					if ($EFlg eq 0){

						$Mgzimgs=$Mgzimgs.$SStr;
					}
					$EFlg=0;	
				
				}	


				#print "            </a></div>\n";
				#print "          </td>\n";
				#print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
				#print "            <div align=\"center\"> \n";
				#print "              <p><br>\n";
				#print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
				#print "              <p><font size=\"2\">\n";

				#print "$TMgzset\n";

				#print "               </font></p>\n";
				#print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
				#print "                <tr> \n";
				#print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
				#print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
				#print "                </tr>\n";
				#print "                <tr> \n";
				#print "                  <td width=\"20%\"><font size=\"2\">登録</font></td>\n";
				#print "                  <td width=\"80%\"><font size=\"2\">　クリック　→　 \n";

				#print "                    <input type=\"checkbox\" name=\"$MgzID\" value=\"$MgzIDChk\">\n";



				#print "        <tr > \n";
				#print "          <td colspan=\"2\"> \n";
				#print "            <font size=\"2\"><b><font color=\"#FF66CC\">$TBigmsg</font></b></font>\n";
				#print "          </td>\n";
				#print "        </tr>\n";

				print "        <tr > \n";
				print "          <td width=\"20%\" > \n";

				$Ukchk = 'UK'.$r;
				print "        <input type=checkbox name=$Ukchk  $MgzIDChk > 購読する\n";
				$Uklst = 'UL'.$r;
				print "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

				print "          </td>\n";
				#print "        </tr>\n";


				#print "        <tr > \n";
				print "          <td width=\"80%\" > \n";
				print "            <font size=\"2\"><font color=\"#9966FF\">$TMgzset</font></font>\n";

				print "        <table width=\"90%\" > \n";
				print "        <tr > \n";
				print "          <td width=\"20%\"> \n";
				print "            <font size=\"2\"><font color=\"#9966FF\">配信日</font></font>\n";
				print "          </td > \n";
				print "          <td width=\"80%\"> \n";
				print "            <font size=\"2\"><font color=\"#9966FF\">$THksyuki $MSyuki</font></font>\n";
				print "          </td > \n";
				print "        </tr > \n";
				print "        </table > \n";

				print "          </td>\n";
				print "        </tr>\n";


				#print "        <tr > \n";
				#print "          <td > \n";
				#print "            <font size=\"2\"><font color=\"#9966FF\">配信日</font></font>\n";
				#print "          </td>\n";
				#print "          <td > \n";
				#print "            <font size=\"2\"><font color=\"#9966FF\">配信日</font></font>\n";
				#print "          </td>\n";
				#print "        </tr>\n";
				#print "        <tr > \n";
				#print "          <td > \n";
				#print "            <font size=\"2\"><font color=\"#9966FF\">購読</font></font>\n";
				#print "          </td>\n";
				#print "          <td > \n";
				#print "            <font size=\"2\"><font color=\"#9966FF\">配信日</font></font>\n";
				#print "          </td>\n";
				#print "        </tr>\n";


				#print "                    </font></td>\n";
				#print "                </tr>\n";
				#print "              </table>\n";
				#print "              <font size=\"1\">（※解除はクリックを外してください。）</font></div>\n";
				#print "          </td>\n";
				#print "        </tr>\n";
				#print "      </table>\n";

				#print "        <blockquote> \n";

				#print "            <p>\n";
				#print "              <b>E-mailアドレス</b>： \n";
				#print "              <a href=mailto:$Email\">$Email</a>\n";
				#print "              <br>\n";
				#print "              <b>URL</b>：\n";
				#print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
				#print "              <br>\n";
				#print "            </p>\n";




				#print "            </blockquote> \n";


				print "</td>\n";
				print "</tr>\n";
				print "</table>\n";

			}
			



		}


	}
	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";

	print "<br>\n";
	print "<br>\n";

	print "            <center> \n";
	print "                        <input type=\"submit\" name=\"Submitm\" value=\"これで設定する\"  \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	print ">\n";
	#print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "            </center>\n";
	#print "            <hr>\n";
	print "            <p>　</p>\n";
	print "<br>\n";

	print "</td></tr></table>\n";
	print "</center>\n";


	print "</td></tr></table>\n";

	#print "<center>\n";
	#print "<br>\n";
	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	#print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";
	print "すべて無料ですのでご安心ください。<br>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();


}
1;
