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
sub DSP_MFMEMBTRKDELOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();



	$TOMembID=$AC;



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

		}


		$PistrTAGSTR = $Dmsubject;
		COV_TAGSTR();
		$TDmsubject=$PistrTAGSTR;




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




	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	$PistrMEMBID=$KTOMembID;
	SQL_CHK_6082_ODERIDMEMBID();
	if ($intRet eq 0){
	#ユーザー該当なし


		#退避
		$WMembID=$MembID;

		$MembID=$KTOMembID;

##お断りします。
		#ネットコネクションとして登録します。
		$Odersts=$PCMEMBSTS_30;
		$Dmcount=0;
		SQL_INS_6082_ODERIDMEMBID();

		#復元
		$MembID=$WMembID;


	}else{
		$ref = $sth->fetchrow_hashref();

        	$Dmcount = $ref->{'DMCOUNT'};
        	$Odersts = $ref->{'ODERSTS'};
        	#$Dmcount = $Dmcount + 1 ;

##お断りします。
		$Odersts=$PCMEMBSTS_30;

		#退避
		$WMembID=$MembID;

		$MembID=$KTOMembID;
		
		SQL_UPD_6082_ODERIDMEMBID();

		#復元
		$MembID=$WMembID;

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

	#$Mailtitle='Re:'.$TDmsubject;
	$Mailtitle='Re:[No.'."$OderID".']';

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
	print "	<INPUT TYPE=hidden NAME=\"AC\" VALUE =\"$TOMembID\">\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ネットコネクション メールお断りしました◆<br>\n";
	print "          </b></font></p>\n";
	print "          <font color=$MBfont>ハンドル名：</font>\n";
	print "        		<font color=$MFfont><b>$TTOHname</b>様からのメールをお断りしました。</font>\n";
	print "        <hr>\n";

#過去のネットコネクション者のハンドル名一覧を表示します。
	$PistrODERID=$OderID;
	$PistrMEMBID=$KTOMembID;
	SQL_CHK_6082_ODERIDMEMBIDLINKFROMODERID();
	$sthu = $sth;
	if ($intRet eq 0){

		#print "すでに、その方はネットコネクションの対象から外れています。<br>\n";

	}else{

		print "<table> \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " No. \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 最終交換日付 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 相手のハンドル名 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " メール回数 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 受信を拒否する\n";
		print " </td> \n";
		print " </tr> \n";


		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#$KHNMembID = $ref->{'KHNMEMBID'};
			#$TOSMembID = $ref->{'TOSMEMBID'};


			#if ($KHNMembID eq $MembID){
			##本人の場合は、相手のメンバーＩＤを参照する
			#	$TOMembID = $TOSMembID;
			#}else{
			##本人でない場合は、自分のメンバーＩＤを参照する
			#	$TOMembID = $KHNMembID;
			#}

			

			##本人のアドレスを抜き取るためのID
	        	#$TOMembID = $ref->{'MEMBID'};

			$PistrMEMBID=$KTOMembID;
			SQL_CHK_6010_MEMBIDALLSTS();
			if ($intRet eq 0){
			#ユーザー該当なし

			}else{
				$ref = $sth->fetchrow_hashref();

		        	$Email = $ref->{'EMAIL'};
		        	$Hname = $ref->{'HNAME'};
		        	$Membsts = $ref->{'MEMBSTS'};

			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hname;
			COV_TRIMSTR();
			$Hname=$PistrTRIMSTR;




			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;


			#ＶＣＯＮのメンバーＩＤをセット
			$ReqmembID = $KTOMembID;

			#さらに、ＶＣＯＮのメンバーＩＤの先頭０をカットします。
			$ReqmembID=$ReqmembID+0;

			$PistrNUMTOANGO=$ReqmembID;
			COV_NUMTOANGO();
			$AReqmembID=$PistrNUMTOANGO;


			print " <tr> \n";
			print " <td> \n";
			print " $OderID\n";
			print " </td> \n";
			print " <td> \n";
			print " $Nkyymd $Nkytim \n";
			print " </td> \n";
			print " <td> \n";
			print " $THname \n";
			print " </td> \n";
			print " <td> \n";
			print " $Dmcount 回 \n";
			print " </td> \n";
			print " <td> \n";
			print " この人からのメールを拒否 \n";
			print " </td> \n";
			print " </tr> \n";


		}

		print "</table> \n";
	}


	print "        <hr>\n";
	print "            <p> \n";

	print "          <p><font size=\"3\" color=#FF0000>お断りしました<b>$TTOHname</b>様からのメール<br>を受信しません。\n";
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

