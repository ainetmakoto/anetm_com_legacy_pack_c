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
sub DTDTL {



#暗号化されているＩＤを数値にします。
	$OderID=$OyamembID;


	$PistrTRIMSTR = $OderID;
	COV_TRIMSTR();
	$OderID = $PistrTRIMSTR;


#	if ( $OderID =~ /[^0-9]/ ) {
#	if ( length($OderID) eq 10 ) {
#	}else{
		#半角英数字でないとき

		if (length($OderID) eq 0){
		}else{


			$PistrANGOTONUM=$OderID;
			COV_ANGOTONUM();
			$AOderID=$PistrANGOTONUM;

			$OderID=$AOderID;

		}

#	}



	#前回のデベロッパーツールの内容初期化
	$ZMelmagx='';

	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';


		$DtjanruID = '';

		$Sinkiflg=1;


	}else{
	#２回目の新規登録

	#デベロッパーツールに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		#過去のデベロッパーツール者のハンドル名一覧を表示します。
		$PistrODERID=$OderID;
		SQL_CHK_6180_ODERID();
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


			$DtjanruID = '';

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

			$DtjanruID = $ref->{'DTJANRUID'};

		}


		$PistrTAGSTR = $Dmsubject;
		COV_TAGSTR();
		$TDmsubject=$PistrTAGSTR;


		#前回のデベロッパーツールの内容をい取得（デベロッパーツール配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_6181_ODERID();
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




	#このオーダーのメール交換総数を更新します。
	#デベロッパーツールに登録します。
	$PistrODERID=$OderID;
	SQL_CHK_6180_ODERID();
	if ($intRet eq 0){
	#ユーザー該当なし

		#致命的なエラー
		$InputErrMsg1 = "このデベロッパーツールDtjanruは削除されました。";
		DSP_INPUTERRMSG();


	}else{


	}

	$PistrDTJANRUID=$DtjanruID;
	SQL_CHK_6411_DTJANRUID();
	if ($intRet eq 0){
		print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Dtjanrunam = $ref->{'DTJANRUNAM'};
	}


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>デベロッパーツール $Dtjanrunam登録詳細情報</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "</head>\n";
	print "\n";
	#print "<body bgcolor=\"#F0FDFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";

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

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";


	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";
	#print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	#print "        <tr> \n";

	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆$Dtjanrunam　詳細情報◆<br>\n";
	print "          </b></font></p>\n";

	print "        <blockquote> \n";



	#print "          <font color=$MBfont>ハンドル名：</font>\n";
	#print "        		<font color=$MFfont><b>$TTOHname</b></font>\n";

	if ($MembID eq ''){
	#ゲストです
		print " <font size=1>ゲストで検索</font><br> \n";
		print "          <font color=$MBfont>ハンドル名：</font>\n";
		#print " <a href=\"$PCCGINAME_00?SC=IS&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" > \n";
		print "<font color=$MFfont><b>$TTOHname</b></font>\n";
		#print " <font size=2>メールを送るには登録してね</font></a> \n";

	}


	print "        <hr>\n";
	print "        <blockquote> \n";


	print "                <center> \n";


	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td >$Dtjanrunamの内容</td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" > \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#FFFFFF\" >件名（$Dtjanrunamのタイトルです。）</td>\n";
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
	print "                    $Dtjanrunamの内容\n";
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



	print "            </blockquote>\n";
	print "            <p> \n";

	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";

	#print "          </form>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

