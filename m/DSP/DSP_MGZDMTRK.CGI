#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZDMTRK {



	$Mgzseq = $Maxseq7;

	$PistrTRIMSTR = $MgzID;
	COV_TRIMSTR();
	$MgzID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Mgzseq;
	COV_TRIMSTR();
	$Mgzseq=$PistrTRIMSTR;

	#前回のメールマガジンの内容初期化
	$ZMelmagx='';

	if (length($MgzID) eq 0 or length($Mgzseq) eq 0 ){
	#新規作成


		$Mgzcnt=0;

		$Mgzseq=1;

	       	$Strymd = '';
	       	$Strtim = '';

	       	$Endymd = '';
	       	$Endtim = '';

		$MailtypeID = '';

		$Msubject='';

		$Odersts='';

		$Sinkiflg=1;


	}else{
	#２回目の新規登録

	#メールマガジンに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6930_MGZIDMGZSEQ();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;


			$Mgzcnt=0;
	
		       	$Strymd = '';
		       	$Strtim = '';

		       	$Endymd = '';
		       	$Endtim = '';

			$MailtypeID = '';

			$Msubject='';

			$Odersts='';

		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

		       	$Strymd = $ref->{'STRYMD'};
		       	$Strtim = $ref->{'STRTIM'};

		       	$Endymd = $ref->{'ENDYMD'};
		       	$Endtim = $ref->{'ENDTIM'};

			$MailtypeID = $ref->{'MAILTYPEID'};

			$Msubject = $ref->{'MSUBJECT'};

			$Odersts = $ref->{'ODERSTS'};

		}

		$PistrMAILTYPEID=$MailtypeID;
		SQL_CHK_6480_MAILTYPEID();
		while($ref = $sth->fetchrow_hashref()) {
	        	$Mailtypenam = $ref->{'MAILTYPENAM'};
		}


		$PistrTAGSTR = $Msubject;
		COV_TAGSTR();
		$TMsubject=$PistrTAGSTR;


		#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

		$Vmail = '';

		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6931_MGZIDMGZSEQ();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;


	}




	##まずは、現在の日付を確認し、それをもとに、各日付ＩＤを生成します。

	$Kenymd=$Trkymd;
#	$Keny=$year+0;
#	$Kenm=$mon+0;
#	$Kend=$mday+0;

	$Keny=$year;
	$Kenm=$mon;
	$Kend=$mday;

	$PistrYEARNAM=$Keny;
	SQL_CHK_6540_YEARNAM();
	if ($intRet eq 0){
	#該当していない場合
	$YearID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {
	
	       		$SYearID = $ref->{'YEARID'};
	
		}
	}

	$PistrMONTHNAM=$Kenm;
	SQL_CHK_6380_MONTHNAM();
	if ($intRet eq 0){
	#該当していない場合
	$MonthID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {

	        		$SMonthID = $ref->{'MONTHID'};

		}
	}

	$PistrDAYNAM=$Kend;
	SQL_CHK_6390_DAYNAM();
	if ($intRet eq 0){
	#該当していない場合
	$DayID='0';
	}else{
		while($ref = $sth->fetchrow_hashref()) {

	        		$SDayID = $ref->{'DAYID'};

		}
	}




	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";

	print "<title>メールマガジン配信予\約登録ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"Ｒｅｑつきのお得な情報をもらって商品が貰えます。登録するとゲームやあなただけの懸賞情報も届きますよ！\">\n";
	print "<meta name=\"keywords\" content=\"無料,オプトイン,オプトインメール,懸賞,プレゼント,ゲーム,アイモード,i-mode,Ｒｅｑ,お得,ランキング,ただ,\">\n";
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

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Mgzseq\"  NAME=\"MAXSEQ5\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$Maxseq12\"  NAME=\"MAXSEQ12\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジン配信予\約情報登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\">メールマガジン配信予\約情報登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">ここで登録後、すぐに配信することが可能\です。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">実際の配信件数は、予\約した日付と時刻の時点での購読者を対象とします。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">このため、現時点での購読希望者より若干の増減が発生します。<br>\n";
	print "            </font></p>\n";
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


	if ($Sinkiflg eq 1){
	#最初の登録
		$MZMelmagnam=$TMelmagnam;
		$MZEmail=$TEmail;
	}else{
	#２回目以降は前回の内容を表示します

		$MZMelmagnam=$TMsubject;
		$MZEmail=$TEmail;
	}






	print "              <table  border=\"0\"  \n";
	print "                <tr> \n";
	print "                  <td  bgcolor=\"#CCFFFF\" height=\"25\">配信日付</td>\n";
	print "                  <td  bgcolor=\"#66CCFF\" height=\"25\"> \n";
	print "              <br>\n";
	print "              <br>\n";

	print "		              <select name=\"SYEARID\">\n";
	SQL_CHK_6540_YEARIDALLORDERYEARID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSYearID = $ref->{'YEARID'};
        	$SSYearnam = $ref->{'YEARNAM'};
		if ($SSYearID eq $SYearID ) {
			print "        		<option value=$SSYearID selected>$SSYearnam</option>\n";
		}
		else {
			print "        		<option value=$SSYearID>$SSYearnam</option>\n";
		}
	}
	print "                        </select>\n";

	print "              年 \n";

	print "		              <select name=\"SMONTHID\">\n";
	SQL_CHK_6380_MONTHIDALLORDERMONTHID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSMonthID = $ref->{'MONTHID'};
        	$SSMonthnam = $ref->{'MONTHNAM'};
		if ($SSMonthID eq $SMonthID ) {
			print "        		<option value=$SSMonthID selected>$SSMonthnam</option>\n";
		}
		else {
			print "        		<option value=$SSMonthID>$SSMonthnam</option>\n";
		}
	}
	print "                        </select>\n";

	print "              月 \n";

	print "		              <select name=\"SDAYID\">\n";
	SQL_CHK_6390_DAYIDALLORDERDAYID();
	while($ref = $sth->fetchrow_hashref()) {
        	$SSDayID = $ref->{'DAYID'};
        	$SSDaynam = $ref->{'DAYNAM'};
		if ($SSDayID eq $SDayID ) {
			print "        		<option value=$SSDayID selected>$SSDaynam</option>\n";
		}
		else {
			print "        		<option value=$SSDayID>$SSDaynam</option>\n";
		}
	}
	print "                        </select>\n";

	print "              日 \n";




	print "            <p><b>予\約時刻</b>：<br> \n";
	print "              <input type=\"text\" name=\"MAXSEQ7\"  value=\"$hour\" size=4> 時 \n";
	print "              <font size=\"2\">（例：23）<br>半角数字のみ ２４時間制 0～23を指定してください。</font> <br>\n";
	print "              <br>\n";
	print "              <input type=\"text\" name=\"MAXSEQ8\" value=\"$min\" size=4> 分 から配信開始\n";
	print "              <font size=\"2\">（例：0) <br>半角数字のみ 0～59 を指定してください。</font> <br>\n";
	print "              <br>\n";
	print "            </p>\n";






	print "                  </td>\n";
	print "                </tr>\n";

	print "              </table> \n";

	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td >メールマガジンの内容を下記に入力お願いします  </td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" height=\"407\"> \n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　件名</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <input type=\"text\" name=\"MAILTITLE\" size=\"60\" value=\"$MZMelmagnam\"> \n";
	print "                      <font size=\"2\"> <br>（メールマガジンのタイトルです。） </font>\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">  Fromメールアドレス</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <input type=\"text\" name=\"MAILFROM\" size=\"60\" value=\"$MZEmail\"> \n";
	print "                      <font size=\"2\"> <br>（配送エラー時の戻りアドレスにもなります。） </font>\n";
	print "                  </td>\n";
	print "                </tr>\n";

#	#print "                  <table>\n";
#	print "                  <tr>\n";
#	print "                  <td colspan=2>\n";
#	print "                    下記のリクエステム宝くじを、印字したい個所に入れてください。\n";
#	print "                    <input type=text size=80 value=\"$PCNOSEKAEURL3\">\n";
#	print "                  </td>\n";
#	print "                  </tr>\n";
#	#print "                  </table>\n";


	print "                  <tr>\n";
	print "                  <td colspan=2>\n";
	print "                    下記のスピードくじを、印字したい個所に入れてください。\n";
	print "                    <input type=text size=80 value=\"$PCNOSEKAEURL2\">\n";
	print "                  </td>\n";
	print "                  </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" height=\"20\"> \n";
	print "                    <p>  メールマガジンの内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br>（横全角40文字又は半角80文字で作成して下さい。１行ごとに改行してください。最後の行は改行しないで下さい。） </font></p>\n";
	print "                  </td>\n";

	print "                  <td bgcolor=\"#00CCCC\"> <font size=\"2\"> \n";


	print "                    <textarea name=\"MELMAGX\" cols=\"80\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print "             <font size=\"2\"><font size=\"2\" color=#FF0000>一行（８０文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";
	print "                     </font></td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"45%\" bgcolor=\"#CCFFFF\" height=\"25\">Ｅメールタイプ</td>\n";
	print "                  <td width=\"55%\" bgcolor=\"#66CCFF\" height=\"25\"> \n";


	print "                    <select size=\"1\" name=\"MAILTYPEID\">\n";
	SQL_CHK_6480_MAILTYPEIDALLORDERMAILTYPEID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SMailtypeID = $ref->{'MAILTYPEID'};
        	$SMailtypenam = $ref->{'MAILTYPENAM'};
		if ($SMailtypeID eq $MailtypeID ) {
			print "        		<option value=$SMailtypeID selected>$SMailtypenam</option>\n";
		}
		else {
			print "        		<option value=$SMailtypeID>$SMailtypenam</option>\n";
		}
	}
	print "      </select>（Ｅメールタイプを選んでください。）<br>\n";

	print "                  </td>\n";
	print "                </tr>\n";

	print "              </table> \n";
	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	if ($Maxseq12 eq 'DEL'){
	#配信を取り消すことができるのは、ステータスが、掲載準備中のときのみ

		if ($Odersts eq $PCODERSTS_50){
			print "                        <input type=\"button\" name=\"Submitm1\" value=\"この配信を取り消す\"  onClick=doIt('DSP_MGZDMTRKKAKU','DEL')><br>\n";
		}

		print "                        <input type=\"button\" name=\"Submitm2\" value=\"新規登録\"  onClick=doIt('DSP_MGZDMTRKKAKU','')>\n";
	}else{
		print "                        <input type=\"button\" name=\"Submitm\" value=\"新規登録\"  onClick=doIt('DSP_MGZDMTRKKAKU','')>\n";
	}
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Copyright(c)2000Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

