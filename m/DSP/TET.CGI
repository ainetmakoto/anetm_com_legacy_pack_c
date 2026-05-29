#!/usr/local/bin/perl
##########################################
#  ƒTƒuƒ~ƒbƒg•\Ž¦•\Ž¦  2000.09.14
#
#	ˆø” IN   ‚È‚µ
#	ˆø” OUT  $intRet
#	
#	”õl  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub TET {


	$PistrTRIMSTR = $MembID;
	COV_TRIMSTR();
	$MembID = $PistrTRIMSTR;



#	if ( $MembID =~ /[^0-9]/ ) {
	if ( length($MembID) eq 10 ) {
	}else{
		#”¼Šp‰p”Žš‚Å‚È‚¢‚Æ‚«

		if (length($MembID) eq 0){
		}else{


			$PistrANGOTONUM=$MembID;
			COV_ANGOTONUM();
			$AMembID=$PistrANGOTONUM;


			#‚³‚ç‚ÉA‚u‚b‚n‚mƒ†[ƒU[ID‚Ìæ“ª‚ÉA‚O‚¸‚ß‚µ‚Ä‚P‚OŒ…‚É‚µ‚Ü‚·B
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
		#”¼Šp‰p”Žš‚Å‚È‚¢‚Æ‚«

		if (length($OderID) eq 0){
		}else{


			$PistrANGOTONUM=$OderID;
			COV_ANGOTONUM();
			$AOderID=$PistrANGOTONUM;

			$OderID=$AOderID;

		}

	}





	$TOMembID=$AC;

	$PistrTRIMSTR = $TOMembID;
	COV_TRIMSTR();
	$TOMembID = $PistrTRIMSTR;


#	if ( $TOMembID =~ /[^0-9]/ ) {
	if ( length($TOMembID) eq 10 ) {
	}else{
		#”¼Šp‰p”Žš‚Å‚È‚¢‚Æ‚«

		if (length($TOMembID) eq 0){
		}else{


			$PistrANGOTONUM=$TOMembID;
			COV_ANGOTONUM();
			$ATOMembID=$PistrANGOTONUM;


			#‚³‚ç‚ÉA‚u‚b‚n‚mƒ†[ƒU[ID‚Ìæ“ª‚ÉA‚O‚¸‚ß‚µ‚Ä‚P‚OŒ…‚É‚µ‚Ü‚·B
			$TOMembID=$ATOMembID;
			$TOMembID = substr($TOMembID + 10000000000,1,10);

		}

	}





	$PistrMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ƒ†[ƒU[ŠY“–‚È‚µ

		$InputErrMsg1 = "•s³‚Èˆ—‚ªŽÀs‚³‚ê‚Ü‚µ‚½B";
		DSP_INPUTERRMSG();

	}else{

		$ref = $sth->fetchrow_hashref();
	       	$MembID = $ref->{'MEMBID'};
	       	$XNkyymd = $ref->{'NKYYMD'};
	       	$XNkytim = $ref->{'NKYTIM'};


	}



	$PistrMEMBID=$TOMembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ƒ†[ƒU[ŠY“–‚È‚µ

		$InputErrMsg1 = "•s³‚Èˆ—‚ªŽÀs‚³‚ê‚Ü‚µ‚½B";
		DSP_INPUTERRMSG();

	}else{

		$ref = $sth->fetchrow_hashref();
	       	$MImode = $ref->{'IMODE'};


	}


	if ($MImode eq $PCKANKYO_10){

		$Nextsc='DSP_MFMEMBTOISDEMAIL';

	}else{

		$Nextsc='DSP_MFMEMBTOEMAIL';

	}

	$Url="$PCSSL_20/$PCCGINAME_00?SC=$Nextsc&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ODERID=$OderID&AC=$AC&z=$sec$hour$mon$min$mday$year$Ipnam";

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";
	print "<title>‚u‚b‚n‚m</title>\n";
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

