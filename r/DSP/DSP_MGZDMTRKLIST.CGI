#!/usr/local/bin/perl
##########################################
#  メールマガジンリスト表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRKLIST {


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<title>メールマガジン配信予\約・作成・履歴一覧</title>\n";
	print "<meta content=text/html; charset=shift_jis http-equiv=Content-Type>\n";
	print "<meta content='Microsoft FrontPage 4.0' FrontPage 3.0 name=GENERATOR>\n";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doIt(stcall,act)\n";
	print "	{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "	}\n";
	print "	//-->\n";
	print "	</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body >\n";
	print "\n";
	print "<div align=center><center>\n";
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	print "\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<table border=0 width=600>\n";
	print "  <tr>\n";
	print "    <td width=100%><p align=center><strong><font size=".'"'."5".'"'.">メールマガジン配信予\約・作成・履歴一覧</font></strong></p> \n";
	print "      <p align=center>　</p> \n";
	print "</center> \n";
	#print "      <p align=center>　※広告のキャンセルは、広告ボタンを押してからできます。</p> \n";

	print "<br>\n";
	print "</p>\n";
	#print "<div align=center><center>\n";
	print "\n";


	#print "<h1>入金確認一覧</h1><br>\n";


#配信予約対象のメールマガジンを表示します。
	$PistrMGZID=$MgzID;
	SQL_CHK_6910_MGZID();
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







#指定したメールマガジンの予約・作成履歴すべてを表示します。
	$PistrKENSAK='';
	$PistrMGZID=$MgzID;
	SQL_CHK_6930_MGZID();
	$sthm = $sth;

	$VMgzseq='';

	if ($intRet eq 0){
	#ＮＧ

		print "配信したメールマガジン履歴はありません。<br>\n";
	}
	else {

		print "<table border=0 width=700>\n";
		print "  <tr>\n";
		print "    <td width=100%><p align=center><big><strong>メールマガジン予\約・配信履歴一覧表\ </strong></big></p>\n";
		print "    <p>　</p>\n";
		print "    <div align=center><center><table border=1  bordercolor=#000000 bordercolorlight=#000000 bordercolordark=#000000>\n";
		print "      <tr>\n";
		print "        <td width=5 align=center bgcolor=#D9FFD9><small>SEQ</small></td>\n";
		print "        <td width=35 align=center bgcolor=#D9FFD9><small>開始日付</small></td>\n";
		print "        <td width=35 align=center bgcolor=#D9FFD9><small>開始時刻</small></td>\n";
		print "        <td width=35 align=center bgcolor=#D9FFD9><small>終了日付</small></td>\n";
		print "        <td width=35 align=center bgcolor=#D9FFD9><small>終了時刻</small></td>\n";
		print "        <td width=100 align=center bgcolor=#D9FFD9><small>メールマガジン件名</small></td>\n";
		print "        <td width=15 align=center bgcolor=#D9FFD9><small>配信実績数</small></td>\n";
		print "        <td width=45 align=center bgcolor=#D9FFD9><small>ステータス</small></td>\n";
		print "        <td width=45 align=center bgcolor=#D9FFD9><small>詳細</small></td>\n";
		print "      </tr>\n";



		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

			#オーダー情報を取得
	        	$VMgzID = $ref->{'MGZID'};
	        	$VMgzseq = $ref->{'MGZSEQ'};
	        	$VMgzcnt = $ref->{'MGZCNT'};
	        	$VMsubject = $ref->{'MSUBJECT'};
		       	$VStrymd = $ref->{'STRYMD'};
		       	$VStrtim = $ref->{'STRTIM'};
		       	$VEndymd = $ref->{'ENDYMD'};
		       	$VEndtim = $ref->{'ENDTIM'};

		       	$VOdersts = $ref->{'ODERSTS'};

			$PistrODERSTS=$VOdersts;
			SQL_CHK_1000_ODERSTS();
			if ($intRet eq 0){
			       	$VOderstsjnam='';
			}else{
				$ref = $sth->fetchrow_hashref();
			       	$VOderstsjnam = $ref->{'ODERSTSJNAM'};
			}


			print "      <tr>\n";
			print "        <td width=5 align=center ><small>$VMgzseq</small></td>\n";
			print "        <td width=35 align=center ><small>$VStrymd</small></td>\n";
			print "        <td width=35 align=center ><small>$VStrtim</small></td>\n";
			print "        <td width=35 align=center ><small>$VEndymd</small></td>\n";
			print "        <td width=35 align=center ><small>$VEndtim</small></td>\n";
			print "        <td width=100 align=center ><small>$VMsubject</small></td>\n";
			print "        <td width=15 align=center ><small>$VMgzcnt 名</small></td>\n";

			print "        <td width=45 align=center ><small>$VOderstsjnam</small></td>\n";

			if ($VOdersts eq $PCODERSTS_50){
				print "        <td width=45 align=center ><small><a href=\"$PCCGINAME_00?SC=DSP_MGZDMTRK&MGZID=$VMgzID&MAXSEQ7=$VMgzseq&MAXSEQ12=DEL&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">確認・取消</a></small></td>\n";
			}else{
				print "        <td width=45 align=center ><small><a href=\"$PCCGINAME_00?SC=DSP_MGZDMTRK&MGZID=$VMgzID&MAXSEQ7=$VMgzseq&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">確認</a></small></td>\n";
			}		
			print "      </tr>\n";

		}


		print "</table>\n";

	}


	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";


	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";
	print "<p align=center>　</p>\n";
	print "<center>\n";
	print "<a href=\"$PCCGINAME_00?SC=DSP_MGZDMTRK&MGZID=$MgzID&MAXSEQ7=$VMgzseq&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">新規作成する</a>\n";
	print "    　</center></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "    </div>\n";
	print "	</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

