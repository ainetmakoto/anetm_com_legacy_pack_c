#!/usr/local/bin/perl
##########################################
#  ネットコネクション表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBNGEMAIL {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';


		$Sinkiflg=1;


	}else{
	#２回目の新規登録

	#ネットコネクションに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		#過去のネットコネクション者のハンドル名一覧を表示します。
		$PistrODERID=$OderID;
		SQL_CHK_6080_ODERID();
		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;

	        	$OderID = '';
	        	$Odersts = '';
	        	$Dmsubject = '';
	        	$Dmcount = 0;

	        	$Nkyymd = '';
	        	$Nkytim = '';

		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#本人のアドレスを抜き取るためのID
	        	#######$MembID = $ref->{'MEMBID'};
	        	$TOMembID = $ref->{'MEMBID'};

		}


		$PistrTAGSTR = $Dmsubject;
		COV_TAGSTR();
		$TDmsubject=$PistrTAGSTR;

		#前回のネットコネクションの内容をい取得（ネットコネクション配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_6081_ODERID();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= ">$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;



	}



	$PistrTRIMSTR = $TOMembID;
	COV_TRIMSTR();
	$TOMembID = $PistrTRIMSTR;

	$KTOMembID=$TOMembID;

#	if ( $TOMembID =~ /[^0-9]/ ) {
	if ( length($TOMembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($TOMembID) eq 0){
		}else{


			$PistrANGOTONUM=$TOMembID;
			COV_ANGOTONUM();
			$ATOMembID=$PistrANGOTONUM;


			#さらに、ＶＣＯＮユーザーIDの先頭に、０ずめして１０桁にします。
			$KTOMembID=$ATOMembID;
			$KTOMembID = substr($KTOMembID + 10000000000,1,10);

		}

	}


	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $KTOMembID;		  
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

	}



	$PistrTRIMSTR = $Dmsubject;
	COV_TRIMSTR();
	$Dmsubject=$PistrTRIMSTR;

	$PistrTRIMSTR = $TOHname;
	COV_TRIMSTR();
	$TOHname=$PistrTRIMSTR;




	$PistrTAGSTR = $Dmsubject;
	COV_TAGSTR();
	$TDmsubject=$PistrTAGSTR;

	$PistrTAGSTR = $TOHname;
	COV_TAGSTR();
	$TTOHname=$PistrTAGSTR;

	$Mailtitle='【これは、いけないです！】:'.$TDmsubject;


	#このオーダーのメール交換総数を更新します。
	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	SQL_CHK_6080_ODERID();
	if ($intRet eq 0){
	#ユーザー該当なし

		#致命的なエラー
		$InputErrMsg1 = "このネットコネクション募集は削除されました。";
		DSP_INPUTERRMSG();


	}else{


	}

	print "Content-type: text/html\n\n";





	if ($Sexnam eq '男'){
		#print "<body bgcolor=\"#66FFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		$Formbgcolor = "bgcolor=\"#6633FF\" \n";

		$MFfont='#0000FF';
		$MBfont='#000000';

	}elsif ($Sexnam eq '女'){
		#print "<body bgcolor=\"#66FFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		$Formbgcolor = "bgcolor=\"#FFE6F0\" \n";

		$MFfont='#FF0000';
		$MBfont='#000000';

	}else{
		#print "<body bgcolor=\"#FFFF99\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		$Formbgcolor = "bgcolor=\"#FFFAF0\" \n";

		$MFfont='#FF00FF';
		$MBfont='#000000';

	}



	#ヘッダ表示
	DSP_HEAD();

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

#性別が男だったら、青
#性別が女だったら、赤
#性別が不明だったら、黄色になります。



	

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" >\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ネットコネクション これは、ルール違反です。管理者へ通知ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "          <font color=$MBfont>ハンドル名：</font>\n";
	print "        		<font color=$MFfont><b>$TTOHname</b>様のネットコネクション募集内容は、不適切です。</font>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\" color=#FF0000>これは、不適切、プライバシーの侵害などがあるものを見つけられた場合は、この「ルール違反通知」をご利用ください。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">お客様のプライバシーを守り、ご利用の皆様が快適にサービスを利用できる安全なシステムです。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#0000FF>また、「ルール違反通知」を <b>あなたが行ったことは、募集登録者にはわかりません</b> のでご安心下さい。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#0000FF>通知していただいた内容に関して、管理者から確認のご連絡をさせて頂きます。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#FF0000>「ルール違反通知」によって、管理者へ通報メールされ、適切でないと管理者側で判断した場合、無条件に削除されます。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#FF0000><b>皆様のご協力のもとで、このサイトは運営されておリます。ご協力、ありがとうございます。</b><br>\n";
	print "            </font></p>\n";
	print "          <p><b><font color=#FF0000>このページを表\示しただけでは、管理者への通知は行われません。<br>通知する場合は、「送信」ボタンを押してください。</b></br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";


	print "        <hr>\n";
	print "        <blockquote> \n";







	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td >通知の理由を、下記に入力お願いします  </td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" height=\"407\"> \n";

	print "                <tr> \n";
	print "                  <td ><font size=\"2\">　件名</font></td>\n";
	print "                  <td > \n";
	print "                    <input type=\"text\" name=\"MAILTITLE\" size=\"60\" value=\"$Mailtitle\"> \n";
	print "                      <font size=\"2\"> <br>件名（メールのタイトルです。） </font>\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td ><font size=\"2\">  Fromメールアドレス</font></td>\n";
	print "                  <td > \n";

	print "                     $PCEMAIL_R510 <font size=2 color=FF0000>※ お客様のメールアドレスは、公表\いたしません\n";
	print "                    <input type=\"hidden\" name=\"MAILFROM\" size=\"60\" value=\"$PCEMAIL_R510\"> \n";
	#print "                      <font size=\"2\"> <br>（配送エラー時の戻りアドレスにもなります。） </font>\n";

	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td  height=\"20\"> \n";
	print "                    <p>  メールの内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br>（横全角35文字又は半角70文字で作成して下さい。１行ごとに改行してください。最後の行は改行しないで下さい。） </font></p>\n";
	print "                  </td>\n";

	print "                  <td > <font size=\"2\"> \n";


	print "                    <textarea name=\"MELMAGX\" cols=\"71\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print "             <font size=\"2\"><font size=\"2\" color=#FF0000>一行（７１文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";
	print "                     </font></td>\n";
	print "                </tr>\n";
	
	#print "                <tr> \n";
	#print "                  <td width=\"45%\"  height=\"25\">Ｅメールタイプ</td>\n";
	#print "                  <td width=\"55%\"  height=\"25\"> \n";


	#print "                    <select size=\"1\" name=\"MAILTYPEID\">\n";
	#SQL_CHK_6480_MAILTYPEIDALLORDERMAILTYPEID();
	##件数の獲得
	#$reccount = $sth->rows;
	#while($ref = $sth->fetchrow_hashref()) {
        #	$SMailtypeID = $ref->{'MAILTYPEID'};
        #	$SMailtypenam = $ref->{'MAILTYPENAM'};
	#	if ($SMailtypeID eq $MailtypeID ) {
	#		print "        		<option value=$SMailtypeID selected>$SMailtypenam</option>\n";
	#	}
	#	else {
	#		print "        		<option value=$SMailtypeID>$SMailtypenam</option>\n";
	#	}
	#}
	#print "      </select>（Ｅメールタイプを選んでください。）<br>\n";

	#print "                  </td>\n";
	#print "                </tr>\n";

	print "              </table> \n";
	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";

	print "              <center>\n";

	#print "                        <input type=\"submit\" name=\"Submitm2\" value=\"送信\"  onClick=doIt('DSP_MFMEMBNGEMAILKAKU','')>\n";
	print "                        <input type=\"submit\" name=\"Submitm2\" value=\"送信\"  onClick=doIt('DSP_MFMEMBNGEMAILOK','')>\n";
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

