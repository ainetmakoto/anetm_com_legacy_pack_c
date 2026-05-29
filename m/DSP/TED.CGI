#!/usr/local/bin/perl
##########################################
#  サブミット表示表示  2000.09.14
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub TED {

	$PistrTRIMSTR = $MembID;
	COV_TRIMSTR();
	$MembID = $PistrTRIMSTR;


#	if ( $MembID =~ /[^0-9]/ ) {
	if ( length($MembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($MembID) eq 0){
		}else{


			$PistrANGOTONUM=$MembID;
			COV_ANGOTONUM();
			$AMembID=$PistrANGOTONUM;


			#さらに、ＶＣＯＮユーザーIDの先頭に、０ずめして１０桁にします。
			$MembID=$AMembID;
			$MembID = substr($MembID + 10000000000,1,10);

		}

	}



	$OderID=$OyamembID;

	$PistrTRIMSTR = $OderID;
	COV_TRIMSTR();
	$OderID = $PistrTRIMSTR;


#	if ( $OderID =~ /[^0-9]/ ) {
	if ( length($OderID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($OderID) eq 0){
		}else{


			$PistrANGOTONUM=$OderID;
			COV_ANGOTONUM();
			$AOderID=$PistrANGOTONUM;

			$OderID=$AOderID;

		}

	}





	$PistrMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ユーザー該当なし

		$InputErrMsg1 = "不正な処理が実行されました。";
		DSP_INPUTERRMSG();

	}else{

		$ref = $sth->fetchrow_hashref();
	       	$MembID = $ref->{'MEMBID'};
	       	$XNkyymd = $ref->{'NKYYMD'};
	       	$XNkytim = $ref->{'NKYTIM'};


	}


	$Nextsc='DSP_MFMEMBTRKDEL';

	$Url="$PCSSL_20/$PCCGINAME_00?SC=$Nextsc&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ODERID=$OderID&AC=$AC&z=$sec$hour$mon$min$mday$year$Ipnam";

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";
	print "<title>ＶＣＯＮメールサービス</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	#print "<meta http-equiv=\"refresh\" content=\"5\" ; URL=\"$Url\">\n";
	print "</head>\n";
	print "<body >\n";
	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC VALUE =\"$AC\">\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE =\"$Nextsc\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "	document.Form.submit();\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	#print "	<SCRIPT language=JavaScript>\n";
	#print " <!--\n";
	#print "		document.location.href = '$Url';\n";
	#print "	//-->\n";
	#print "	</SCRIPT>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

