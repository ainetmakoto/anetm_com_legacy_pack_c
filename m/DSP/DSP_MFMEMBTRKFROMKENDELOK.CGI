#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBTRKFROMKENDELOK {



	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();



	#前回のネットコネクションの内容初期化
	$ZMelmagx='';

	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';

		$AdrkenID = '';
		$NendaiID = '';
		$BrdID = '';
		$KoseiID = '';
		$SexID = '';

		$JanruID = '';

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


			$AdrkenID = '';
			$NendaiID = '';
			$BrdID = '';
			$KoseiID = '';
			$SexID = '';

			$JanruID = '';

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
	        	$TOMembID = $ref->{'MEMBID'};

			$AdrkenID = $ref->{'ADRKENID'};
			$NendaiID = $ref->{'NENDAIID'};
			$BrdID = $ref->{'BRDID'};
			$KoseiID = $ref->{'KOSEIID'};
			$SexID = $ref->{'SEXID'};

			$JanruID = $ref->{'JANRUID'};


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
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;


	}


	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $TOMembID;		  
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


	$PistrTRIMSTR = $Melmagx;
	COV_TRIMSTR();
	$Melmagx=$PistrTRIMSTR;

	$PistrTRIMSTR = $TOHname;
	COV_TRIMSTR();
	$TOHname=$PistrTRIMSTR;




	$PistrTAGSTR = $Dmsubject;
	COV_TAGSTR();
	$TDmsubject=$PistrTAGSTR;

	$PistrTAGSTR = $Melmagx;
	COV_TAGSTR();
	$TMelmagx=$PistrTAGSTR;


	$PistrTAGSTR = $TOHname;
	COV_TAGSTR();
	$TTOHname=$PistrTAGSTR;



	#性別を公開します。
	$Sexnam='未公開';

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

	$PistrJANRUID=$JanruID;
	SQL_CHK_6410_JANRUID();
	if ($intRet eq 0){
		#print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Janrunam = $ref->{'JANRUNAM'};
	}



	#このオーダーのメール交換総数を更新します。
	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	SQL_CHK_6080_ODERID();
	if ($intRet eq 0){
	#ユーザー該当なし

#		#致命的なエラー
#		$InputErrMsg1 = "このネットコネクション募集は削除されました。";
#		DSP_INPUTERRMSG();


	}else{

##クローズします。
##ただし、募集のクローズです。
##ステータスを完了ステータスにします。
##これにより検索に表示されなくなります。

		
		#SQL_DEL_6080_ODERID();


		$ref = $sth->fetchrow_hashref();

		#交換回数の総数を更新します。
        	$Dmcount = $ref->{'DMCOUNT'};
        	$Odersts = $ref->{'ODERSTS'};

		$AdrkenID = $ref->{'ADRKENID'};
		$NendaiID = $ref->{'NENDAIID'};
		$BrdID = $ref->{'BRDID'};
		$KoseiID = $ref->{'KOSEIID'};

		$Odersts = $PCODERSTS_80;

		$PistrSINGQSTR = $Dmsubject;
		COV_SINGQSTR();
		$Dmsubject=$PistrSINGQSTR;
		
		SQL_UPD_6080_ODERID();

	}






	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	SQL_CHK_6082_ODERID();
	if ($intRet eq 0){
	#ユーザー該当なし


#		#致命的なエラー
#		$InputErrMsg1 = "このネットコネクション募集は削除されました。";
#		DSP_INPUTERRMSG();

	}else{
##クローズします。
##ただし、この人からのメールを拒否の方だけを削除します。

		SQL_DEL_6082_ODERIDODERSTS30();

	}

#	#ネットコネクションに登録します。
#	$PistrODERID=$OderID;
#	SQL_CHK_6083_ODERID();
#	if ($intRet eq 0){
#	#ユーザー該当なし
#
#
#		#致命的なエラー
#		$InputErrMsg1 = "このネットコネクション募集は削除されました。";
#		DSP_INPUTERRMSG();
#
#	}else{
###クローズします。
#		SQL_DEL_6083_ODERID();
#
#	}


	print "Content-type: text/html\n\n";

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

#性別が男だったら、青
#性別が女だったら、赤
#性別が不明だったら、黄色になります。



	
	if ($Sexnam eq '男'){
		#print "<body bgcolor=\"#66FFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		print "<body bgcolor=\"#87CEFA\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

		$MFfont='#0000FF';
		$MBfont='#000000';

	}elsif ($Sexnam eq '女'){
		#print "<body bgcolor=\"#66FFFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		print "<body bgcolor=\"#FFE6F0\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

		$MFfont='#FF0000';
		$MBfont='#000000';

	}else{
		#print "<body bgcolor=\"#FFFF99\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
		print "<body bgcolor=\"#FFFAF0\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

		$MFfont='#FF00FF';
		$MBfont='#000000';

	}

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";
	#print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	#print "        <tr> \n";

	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆このネットコネクション $Janrunam 募集を削除しました◆<br>\n";
	print "          </b></font></p>\n";

	print "        <blockquote> \n";



	print "          <font color=$MBfont>ハンドル名：</font>\n";
	print "        		<font color=$MFfont><b>$TTOHname</b></font>\n";

	print "        <blockquote> \n";
	print "          <p><font size=\"2\" color=#FF0000>募集を削除しましたが、この件名に対するネットコネクションは、保持されたままです。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#FF0000>募集を削除したあとでも、この件名に対するネットコネクションとの<b>メール交換は継続できます。</b><br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#FF0000>募集を削除する目的は、新規参入者を締め切ってしまうものです。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\" color=#0000FF>この件名に対するネットコネクションも削除したい場合は、「完全削除」をしてください。<br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";

	print "        <hr>\n";
	print "        <blockquote> \n";


	print "                <center> \n";


	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td >ネットコネクション $Janrunam 募集の内容</td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" > \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#FFFFFF\" >件名（ネットコネクション $Janrunam 募集のタイトルです。）</td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"85%\" >  <font color=$MBfont>\n";
	print "                    $TDmsubject\n";
	print "                  </font></td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > \n";
	print "                    <br>\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#FFFFFF\" > \n";
	print "                    ネットコネクション $Janrunam 募集の内容\n";
	print "                  </td>\n";

	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"  color=$MBfont> \n";


	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";

	print "                </tr>\n";


	print "              </table> \n";
	print "                </center> \n";

	print "		 <hr>\n";

	print "		 <font color=$MBfont>性別：</font>\n";
	print "		 <font color=$MFfont><b>$Sexnam</b></font>\n";


	print "          <font color=$MBfont>お住まいの地域：</font>\n";
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		if ($SAdrkenID eq $AdrkenID ) {
			print "        		<font color=$MFfont><b>$SAdrkennam</b></font>\n";
		}
		else {
		}
	}
	#print "		 <hr>\n";

	print "          <font color=$MBfont>年齢層：</font>\n";
	SQL_CHK_6250_NENDAIIDALLORDERNENDAIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SNendaiID = $ref->{'NENDAIID'};
        	$SNendainam = $ref->{'NENDAINAM'};
		if ($SNendaiID eq $NendaiID ) {
			print "        		<font color=$MFfont><b>$SNendainam</b></font>\n";
		}
		else {
		}
	}
	#print "		 <hr>\n";

	print "          <font color=$MBfont>血液型：</font>\n";
	SQL_CHK_6320_BRDIDALLORDERBRDID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SBrdID = $ref->{'BRDID'};
        	$SBrdnam = $ref->{'BRDNAM'};
		if ($SBrdID eq $BrdID ) {
			print "        		<font color=$MFfont><b>$SBrdnam</b></font>\n";
		}
		else {
		}
	}
	print "		 <br>\n";


	print "          <font color=$MBfont>性格：</font>\n";
	SQL_CHK_6260_KOSEIIDALLORDERKOSEIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SKoseiID = $ref->{'KOSEIID'};
        	$SKoseinam = $ref->{'KOSEINAM'};
		if ($SKoseiID eq $KoseiID ) {
			print "        		<font color=$MFfont><b>$SKoseinam</b></font>\n";
		}
		else {
		}
	}
	print "		 <br>\n";



	print "            </blockquote>\n";
	print "            <p> \n";

	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";

	#print "          </form>\n";

	print "        <hr>\n";
	print "            <p> \n";



	print "          <p><font size=\"3\" color=#FF0000><b>この募集</b>を削除しました。\n";
	print "            </font></p>\n";
	print "          <p><font size=\"3\" color=#FF0000><b>※もとには、戻せませんのでご了承ください。</b>\n";
	print "            </font></p>\n";
	print "              <center>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\">Copyright(c)2001 Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();




}
1;

