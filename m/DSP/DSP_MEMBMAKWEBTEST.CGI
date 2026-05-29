#!/usr/local/bin/perl
##########################################
#  ƒ†[ƒU[‚v‚d‚a‚p‚`‚b•\¦  2000.03.11
#
#	ˆø” IN   ‚È‚µ
#	ˆø” OUT  $intRet
#	
#	”õl  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBMAKWEBTEST {

	#ˆø”‚É’l‚ğƒZƒbƒg
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPƒ†[ƒU[‚ÌÁª¯¸
	CHK_ANMMEMB();


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<meta http-equiv=Content-Type content=text/html; charset=x-sjis>\n";
	print "<title>–â‘èì¬ƒc[ƒ‹</title>\n";
	print "</head>\n";
	print "\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.Action.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "<body bgcolor=#ffffff>\n";
	print "<div align=center><center>\n";


	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form2>\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_MEMBMAKWEBTEST\">\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "ŒfÚŠJn“ú<input type=text name=STRYMD  size=16 VALUE = ".'"'.$Strymd.'"'."><br>\n";

	print "<INPUT TYPE=submit NAME=Add VALUE=ŒŸõ >@@\n";

	print "</FORM>\n";

	print "<hr>\n";
	print "\n";
	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

$MembID=$PCMAKWEBTEST_SEL;

	if (length($Strymd) eq 0){


		#¡‰ñ‚Ì–â‘è‚ª‚ ‚éê‡‚ÍAƒfƒtƒHƒ‹ƒg‚Å•\¦‚·‚é
		$PistrMAKMEMBID = $MembID;
		$PistrMGTESTSTS = '10';   ##‰‰ñ
		SQL_CHK_9020_MAKMEMBIDMGTESTSTS();
		$ref = $sth->fetchrow_hashref();
	       	$MonsyuID = $ref->{'MONSYUID'};
	       	$MakmembID = $ref->{'MAKMEMBID'};
	}else{

		#“ú•t‚Ìw’è‚ª‚ ‚éê‡‚ÍA‚»‚Ì“ú•t‚Ì–â‘è‚ğæ“¾‚µ‚Ü‚·B
		$PistrSTRYMD=$Strymd;
		SQL_CHK_8020_STRYMD();
		$ref = $sth->fetchrow_hashref();
	       	$MonsyuID = $ref->{'MONSYUID'};
	       	$MakmembID = $ref->{'MAKMEMBID'};

	}

	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_8020_MONSYUIDMAKMEMBID();
	$ref = $sth->fetchrow_hashref();
       	$Monsyunam = $ref->{'MONSYUNAM'};

       	$Strymd = $ref->{'STRYMD'};
       	$Dspcnt = $ref->{'DSPCNT'};

	if ($Dspcnt < 1){
		$Dspcnt=1;
	}


	$PistrTAGSTR=$Monsyunam;
	COV_TAGSTR();
	$Monsyunam=$PistrTAGSTR;


	SQL_CHK_8080_MONSYUIDMAKMEMBID();

	if ($intRet eq 0){

		#$MonsyuID = 'MS'.$year.$mon.$mday.$hour.$min.$sec.'02';
		$MonsyuID = $year.$mon.$mday.$hour.$min.$sec;

	}
	else {

		$r=0;
		while($ref = $sth->fetchrow_hashref()) {

			$r++;
	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$QuesID = $ref->{'QUESID'};
	        	$Questext = $ref->{'QUESTEXT'};
	        	$SelID = $ref->{'SELID'};
	        	$Seltext1 = $ref->{'SELTEXT'};
	        	$Queskst = $ref->{'QUESKST'};
			$OldQuesID = $QuesID;

			#$PistrTAGSTR=$Questext;
			#COV_TAGSTR();
			#$Questext=$PistrTAGSTR;

			$PistrTAGSTR=$Seltext1;
			COV_TAGSTR();
			$Seltext1=$PistrTAGSTR;

			while($ref = $sth->fetchrow_hashref()) {
				$r++;
				if ( $r eq 2){
			        	$Seltext2 = $ref->{'SELTEXT'};

					$PistrTAGSTR=$Seltext2;
					COV_TAGSTR();
					$Seltext2=$PistrTAGSTR;

				}elsif ( $r eq 3){
			        	$Seltext3 = $ref->{'SELTEXT'};

					$PistrTAGSTR=$Seltext3;
					COV_TAGSTR();
					$Seltext3=$PistrTAGSTR;

				}elsif ( $r eq 4){
			        	$Seltext4 = $ref->{'SELTEXT'};

					$PistrTAGSTR=$Seltext4;
					COV_TAGSTR();
					$Seltext4=$PistrTAGSTR;

				}elsif ( $r eq 5){
			        	$Seltext5 = $ref->{'SELTEXT'};

					$PistrTAGSTR=$Seltext5;
					COV_TAGSTR();
					$Seltext5=$PistrTAGSTR;

				}
			}
		}

	}

	#‰ğà•¶‚ğæ‚èo‚·
	$PistrMONSYUID = $MonsyuID;
	$PistrMAKMEMBID = $MakmembID;
	$PistrQUESID = $QuesID;
	SQL_CHK_8100_MONSYUIDMAKMEMBIDQUESID();

	$r=0;
	if ($intRet eq 0){
	}
	else {
		while($ref = $sth->fetchrow_hashref()) {
			$r++;
			if ( $r eq 1){
		        	$Queskst1 = $ref->{'QUESKST'};

				#$PistrTAGSTR=$Queskst1;
				#COV_TAGSTR();
				#$Queskst1=$PistrTAGSTR;

			}elsif ( $r eq 2){
		        	$Queskst2 = $ref->{'QUESKST'};

				#$PistrTAGSTR=$Queskst2;
				#COV_TAGSTR();
				#$Queskst2=$PistrTAGSTR;

			}elsif ( $r eq 3){
		        	$Queskst3 = $ref->{'QUESKST'};

				#$PistrTAGSTR=$Queskst3;
				#COV_TAGSTR();
				#$Queskst3=$PistrTAGSTR;

			}
		}
	}


	#³‰ğ‚ğæ‚èo‚·
	$PistrMONSYUID = $MonsyuID;
	$PistrMAKMEMBID = $MakmembID;
	$PistrQUESID = $QuesID;
	SQL_CHK_8010_MONSYUIDMAKMEMBIDQUESID();
	#Œ”‚ÌŠl“¾
	$reccount = $sth->rows;
			
	if ($reccount eq 0) {
		#–â‘è‚ª–¢“o˜^
		$AnsSelID = 'ERR';
	}
	else {
		#‘¶İ‚·‚ê‚ÎA”»’èƒ`ƒFƒbƒN‚·‚é
		$ref = $sth->fetchrow_hashref();
		$AnsSelID = $ref->{'SELID'};

	}





	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$MonsyuID.'"'." NAME =".'"'."MONSYUID".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$MembID.'"'." NAME =".'"'."MAKMEMBID".'"'." >\n";
	print "   <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."1".'"'." NAME =".'"'."MAXREC".'"'." >\n";
	#print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."‚dƒ[ƒ‹ƒTƒ“ƒvƒ‹i‚Q‚O‚O‚O‚O‚P‚R‚Oj".'"'." NAME =".'"'."MONSYUNAM".'"'." SIZE =".'"'."80".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."9000".'"'." NAME =".'"'."SECID".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."ƒ†[ƒU[ƒuƒ‰ƒ“ƒh".'"'." NAME =".'"'."SECNAM".'"'." SIZE =".'"'."80".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."7002".'"'." NAME =".'"'."SBTID".'"'." >\n";


	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."100".'"'." NAME =".'"'."ALLPOINT".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."100".'"'." NAME =".'"'."GOKAKUPOINT".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."‰ğà‚È‚µ".'"'." NAME =".'"'."MONSYUMEMO".'"'." >\n";


	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Dspcnt.'"'." NAME =".'"'."DSPCNT".'"'." >\n";

	print "\n";
	print "<body bgcolor=#ffffff height=459 width=100%>\n";
	print "<div align=center>\n";
	print "\n";
	print "<table border=0 width=650 height=463>\n";
	print "  <tr>\n";
	print "    <td width=100% bgcolor=#FFFFFF height=459>\n";
	print "      <p align=right>@\n";
	print "      <center>\n";
	print "\n";
	print "    <div align=center><table border=0 width=650>\n";
	print "      <tr>\n";
	print "        <td width=74% valign=top><div align=center><center><table border=0 width=650 height=285> \n";
	print "          <tr> \n";
	print "            <td width=100% height=281><P align=center><img src=".'"'."$PCIMAGFILE/toplogo.gif".'"'."></P><p align=center><br> \n";
	print "            <b>¡@‚p‚`‚b‚’‚…‚‚”‚‚’@‚v‚…‚‚  ¡</b> \n";
	print "            </p> \n";
	print "            <div align=center><center><table border=0 width=663> \n";
	print "              <tr> \n";
	print "                <td  width=20% align=center><font size=3>–â‘è–¼</font></td> \n";
	print "                <td ><small><input type=text name=MONSYUNAM  size=100 VALUE = ".'"'.$Monsyunam.'"'."><br><font size=1 color=#FF0000 >¦–â‘è‚Ìƒ^ƒCƒgƒ‹‚Å‚·B‚R‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "                  </small></td><td ></td> \n";
	print "              </tr> \n";

	print "              <tr> \n";
	print "                <TD align=middle width=\"62\"></TD>  \n";
	print "                <td width=20% align=left><font size=2>YYYYMMDD ‚Ì‚WŒ…w’è‚Å‚¨Šè‚¢‚µ‚Ü‚·B</font><br><font size=2>—áj20010909</font></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td ><small>ŒfÚŠJn“ú•t</small></td>\n";
	print "                <td ><small><input type=text name=STRYMD  size=16 VALUE = ".'"'.$Strymd.'"'."></small></td>\n";
  
	print "              </tr> \n";


	print "                    <TR> \n";
	print "                      <TD align=middle width=\"62\"></TD>  \n";
	print "                      <TD width=\"495\"><font face=\"‚l‚r ƒSƒVƒbƒN\" size=\"2\" color=\"#0000FF\">‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W</font></TD> \n";
	print "                      <TD width=\"86\"></TD></TR> \n";
	print "                    <TR> \n";

	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>–â‘è•¶</font></td> \n";
	print "                  <INPUT TYPE =hidden  VALUE = \"0001\" NAME =\"SEQQ0001\" >\n";
	print "                  <INPUT TYPE =hidden  VALUE = \"0001\" Name =\"KBN0001\" >\n";

	#print "                  <INPUT TYPE =hidden  VALUE = \"0004\" NAME =\"SEQS0001\" >\n";
	print "                  <INPUT TYPE =hidden  VALUE = \"100\" NAME =\"POINT0001\" >\n";
  
	print "                <td width=45%><small><textarea rows=4 cols=71 wrap=hard   name=TXT0001>$Questext</textarea><br><font size=1 color=#FF0000 >¦–â‘è•¶‚Å‚·B‚P‚Q‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "                  </small></td><td></td>  \n";
	print "              </tr> \n";


	print "              <tr> \n";
	print "              <TD align=middle width=".'"'."24%".'"'.">@</TD>\n";
	print "              <TD width=".'"'."61%".'"'."><font size=".'"'."2".'"'." color=".'"'."#FF0033".'"'.">³‰ğ‚Æ‚È‚é‘I‘ğˆ‚ÌƒIƒvƒVƒ‡ƒ“ƒ{ƒ^ƒ“‚ğƒNƒŠƒbƒN‚µ‚Ä‚­‚¾‚³‚¢BƒeƒLƒXƒgƒtƒB[ƒ‹ƒh‚É‚Í‘I‘ğˆ‚ğ“ü‚ê‚Ä‚­‚¾‚³‚¢B</font></TD>\n";
	print "              <TD width=".'"'."15%".'"'.">@</TD>\n";
	print "              </tr> \n";




	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>‘I‘ğˆ‚P</font></td> \n";
	print "                <td width=45%><small>\n";

	if ($AnsSelID eq '0001'){
		print "			<input type=radio name=SEQR0001 value=1 checked>\n";
	}else{
		print "			<input type=radio name=SEQR0001 value=1 >\n";
	}
	print "			<input type=text name=TXT00010001 size=40 maxlength=200 VALUE = ".'"'.$Seltext1.'"'."><font size=1 color=#FF0000 >¦‰ñ“š‚Ì‘I‘ğˆ‚Å‚·B‚S‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "			<INPUT TYPE =hidden  VALUE =\"0001\" Name =\"ID00010001\" > \n";

	print "                  </small></td><td ></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>‘I‘ğˆ‚Q</font></td> \n";
	print "                <td width=45%><small>\n";
	if ($AnsSelID eq '0002'){
		print "			<input type=radio name=SEQR0001 value=2 checked>\n";
	}else{
		print "			<input type=radio name=SEQR0001 value=2 >\n";
	}

	print "			<input type=text name=TXT00010002 size=40 maxlength=200 VALUE = ".'"'.$Seltext2.'"'."><font size=1 color=#FF0000 >¦‰ñ“š‚Ì‘I‘ğˆ‚Å‚·B‚S‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "			<INPUT TYPE =hidden  VALUE =\"0002\" Name =\"ID00010002\" > \n";
	print "                  </small></td> <td ></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>‘I‘ğˆ‚R</font></td> \n";
	print "                <td width=45%><small>\n";

	if ($AnsSelID eq '0003'){
		print "			<input type=radio name=SEQR0001 value=3 checked>\n";
	}else{
		print "			<input type=radio name=SEQR0001 value=3 >\n";
	}

	print "			<input type=text name=TXT00010003 size=40 maxlength=200 VALUE = ".'"'.$Seltext3.'"'."><font size=1 color=#FF0000 >¦‰ñ“š‚Ì‘I‘ğˆ‚Å‚·B‚S‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "			<INPUT TYPE =hidden  VALUE =\"0003\" Name =\"ID00010003\" > \n";
	print "                  </small></td> <td ></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>‘I‘ğˆ‚S</font></td> \n";
	print "                <td width=45%><small>\n";

	if ($AnsSelID eq '0004'){
		print "			<input type=radio name=SEQR0001 value=4 checked>\n";
	}else{
		print "			<input type=radio name=SEQR0001 value=4 >\n";
	}

	print "			<input type=text name=TXT00010004 size=40 maxlength=200 VALUE = ".'"'.$Seltext4.'"'."><font size=1 color=#FF0000 >¦‰ñ“š‚Ì‘I‘ğˆ‚Å‚·B‚S‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "			<INPUT TYPE =hidden  VALUE =\"0004\" Name =\"ID00010004\" > \n";
	print "                  </small></td> <td ></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>‘I‘ğˆ‚T</font></td> \n";
	print "                <td width=45%><small>\n";

	if ($AnsSelID eq '0005'){
		print "			<input type=radio name=SEQR0001 value=5 checked>\n";
	}else{
		print "			<input type=radio name=SEQR0001 value=5 >\n";
	}

	print "			<input type=text name=TXT00010005 size=40 maxlength=200 VALUE = ".'"'.$Seltext5.'"'."><font size=1 color=#FF0000 >¦‰ñ“š‚Ì‘I‘ğˆ‚Å‚·B‚S‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "			<INPUT TYPE =hidden  VALUE =\"0005\" Name =\"ID00010005\" > \n";
	print "                  </small></td> <td ></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center colspan=3><font size=3>–â‘è‚É‘Î‚·‚é‰ğà•¶‚ÍAÅ‘å‚RƒuƒƒbƒN‚Å\\\¬‚Å‚«‚Ü‚·B</font></td> \n";
	print "              </tr> \n";

	print "                    <TR> \n";
	print "                      <TD align=middle width=\"62\"></TD>  \n";
	print "                      <TD width=\"495\"><font face=\"‚l‚r ƒSƒVƒbƒN\" size=\"2\" color=\"#0000FF\">‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W‚X{‚P‚Q‚R‚S‚T‚U‚V‚W</font></TD> \n";
	print "                      <TD width=\"86\"></TD></TR> \n";
	print "                    <TR> \n";

	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>–â‘è‚É‘Î‚·‚é‰ğà•¶-‚P</font></td> \n";
	print "                <td width=45%><small><textarea rows=3 cols=71 wrap=hard   name=KST00010000>$Queskst1</textarea><br><font size=1 color=#FF0000 >¦–â‘è‚Ì‰ğà‚Å‚·B‚P‚Q‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "                  </small></td><td></td>  \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>–â‘è‚É‘Î‚·‚é‰ğà•¶-‚Q</font></td> \n";
	print "                <td width=45%><small><textarea rows=3 cols=71 wrap=hard   name=KST00010001>$Queskst2</textarea><br><font size=1 color=#FF0000 >¦–â‘è‚Ì‰ğà‚Å‚·B‚P‚Q‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "                  </small></td><td></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>–â‘è‚É‘Î‚·‚é‰ğà•¶-‚R</font></td> \n";
	print "                <td width=45%><small><textarea rows=3 cols=71 wrap=hard   name=KST00010002>$Queskst3</textarea><br><font size=1 color=#FF0000 >¦–â‘è‚Ì‰ğà‚Å‚·B‚P‚Q‚O•¶š‚Ü‚Å“ü—Í‚Å‚«‚Ü‚·B</font><br>\n";
	print "                  </small></td><td></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% colspan=3><p align=center><br> \n";

	if ($ActionCD eq 'SMP'){

		print "                <small><INPUT TYPE=button NAME=Add VALUE=Ÿ‚Ö onClick=doIt('DSP_MEMBMAKWEBTESTCHK','SMP')>@@\n";
		print "                </small></td> \n";

	}else{

		print "                <small><INPUT TYPE=button NAME=Add VALUE=C³ onClick=doIt('DSP_MEMBMAKWEBTESTCHK','')>            <INPUT TYPE=button NAME=Add VALUE=V‹K onClick=doIt('DSP_MEMBMAKWEBTESTCHK','NEW')>@@\n";
		print "                </small></td> \n";

	}
	print "              </tr> \n";
	print "            </table> \n";
	print "            </center></div><p align=center>@</td> \n";
	print "          </tr> \n";
	print "        </table> \n";
	print "        </center></div></td> \n";
	print "      </tr> \n";
	print "    </table> \n";
	print "</div><p align=center></center></td>  \n";
	print "  </tr>  \n";
	print "</table>  \n";
	print "</div>  \n";
	print "<P align=center><b>All rights reserved Dot-Adovance</b></P> \n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

