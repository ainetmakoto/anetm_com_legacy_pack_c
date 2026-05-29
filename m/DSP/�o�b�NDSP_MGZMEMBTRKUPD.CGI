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
sub DSP_MGZMEMBTRKUPD {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_OPTMEMB();

#登録しているメールマガジンすべてを表示します。

	$r=0;


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジン購読の登録・解除</title>\n";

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
	print "<body bgcolor=\"#FFFFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "<table width=\"648\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	print "  <tr valign=\"top\"> \n";
	print "    <td> \n";
	print "      <p align=\"center\"><!-- Image with table --> </p>\n";
	print "      <table border=\"0\" cellpadding=\"0\" cellspacing=\"0\" width=\"634\">\n";
	print "        <!-- fwtable fwsrc=\"top.png\" fwbase=\"top.gif\" --> \n";
	print "        <tr> <!-- Shim row, height 1. --> \n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"461\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"61\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"32\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"48\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"32\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"1\" height=\"1\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "        </tr>\n";
	print "        <tr valign=\"top\"><!-- row 1 --> \n";
	print "          <td colspan=\"5\"><img name=\"top_r1_c1\" src=\"$PCIMAGFILE/top_r1_c1.gif\" width=\"634\" height=\"73\" border=\"0\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"1\" height=\"73\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "        </tr>\n";
	print "        <tr valign=\"top\"><!-- row 2 --> \n";
	print "          <td rowspan=\"2\"><img name=\"top_r2_c1\" src=\"$PCIMAGFILE/top_r2_c1.gif\" width=\"461\" height=\"52\" border=\"0\"></td>\n";
	print "          <td><a href=\"mailto:$PCEMAIL_R100\"><img name=\"top_r2_c2\" src=\"$PCIMAGFILE/top_r2_c2.gif\" width=\"61\" height=\"31\" border=\"0\"></a></td>\n";
	print "          <td rowspan=\"2\"><img name=\"top_r2_c3\" src=\"$PCIMAGFILE/top_r2_c3.gif\" width=\"32\" height=\"52\" border=\"0\"></td>\n";
	print "          <td><a href=\"http://megajapan.com/o/faq.htm\"><img name=\"top_r2_c4\" src=\"$PCIMAGFILE/top_r2_c4.gif\" width=\"48\" height=\"31\" border=\"0\"></a></td>\n";
	print "          <td rowspan=\"2\"><img name=\"top_r2_c5\" src=\"$PCIMAGFILE/top_r2_c5.gif\" width=\"32\" height=\"52\" border=\"0\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"1\" height=\"31\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "        </tr>\n";
	print "        <tr valign=\"top\"><!-- row 3 --> \n";
	print "          <td><img name=\"top_r3_c2\" src=\"$PCIMAGFILE/top_r3_c2.gif\" width=\"61\" height=\"21\" border=\"0\"></td>\n";
	print "          <td><img name=\"top_r3_c4\" src=\"$PCIMAGFILE/top_r3_c4.gif\" width=\"48\" height=\"21\" border=\"0\"></td>\n";
	print "          <td><img src=\"$PCIMAGFILE/shim.gif\" width=\"1\" height=\"21\" border=\"0\" name=\"undefined_2\"></td>\n";
	print "        </tr>\n";
	print "        <!--   This table was automatically created with Macromedia Fireworks 3.0   --> \n";
	print "        <!--   http://www.macromedia.com   --> \n";
	print "      </table>\n";
	print "      <p align=\"center\">　</p>\n";
	print "      <p align=\"center\"><img src=\"$PCIMAGFILE/mailmag.gif\" width=\"254\" height=\"43\"></p>\n";
#	print "      <table border=\"1\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";
#	print "        <tr>\n";
#	print "          <td height=\"153\"> <br>\n";
#	print "            <table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
#	print "              <tr>\n";
#	print "                <td height=\"14\"><font size=\"2\">リクエステム発行のメールマガジンはマスコミにも多数紹介されている<br>\n";
#	print "                  人気マガジンです。インターネットって英語とパソ\コンの知識が非常に重要ですよね？<br>\n";
#	print "                  そこで まずは英語とこれからの仕事では非常に重要と なる<br>\n";
#	print "                  資格 </font><font size=\"2\" color=\"#FF00FF\">マイクロソ\フト オフィス ユーザースペシャリスト試験対策マガジン</font><font size=\"2\">や<br>\n";
#	print "                  留学しないと学べない<font color=\"#FF00FF\">イギリス語学学校の先生によるメールマガジン</font> \n";
#	print "                  <br>\n";
#	print "                  の無料講読を用意しました！</font></td>\n";
#	print "              </tr>\n";
#	print "            </table>\n";
#	print "            <br>\n";
#	print "          </td>\n";
#	print "        </tr>\n";
#	print "      </table>\n";
	print "      <p align=\"center\">　</p>\n";
	print "      <div align=\"center\"> </div>\n";

	print "	<FORM ACTION=$PCSSL_70/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";


	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジン購読の登録・解除ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";



#登録しているメールマガジンすべてを表示します。
	#SQL_CHK_6910_ALL();
	SQL_CHK_6910_ALLTHENMAILMAG();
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
	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "            <center> \n";
	print "                        <input type=\"button\" name=\"Submitm\" value=\"確定\"  onClick=doIt('DSP_MGZMEMBTRKKAKU','')>\n";
	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-2)>\n";
	print "            </center>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";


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

