#!/usr/local/bin/perl
##########################################
#  ユーザーＷＥＢＱＡＣ表示  2000.03.11
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBMAKWEBTESTCHK {

	$Maxrec = $in{'MAXREC'};
	$Secnam = $in{'SECNAM'};
	$SbtID = $in{'SBTID'};
	$Monsyunam = $in{'MONSYUNAM'};
	$Seqq0001 = $in{'SEQQ0001'};
	$Kbn0001 = $in{'KBN0001'};
	$Seqs0001 = $in{'SEQS0001'};
	$Point0001 = $in{'POINT0001'};
	$Txt0001 = $in{'TXT0001'};
	$Txt00010001 = $in{'TXT00010001'};
	$Id00010001 = $in{'ID00010001'};
	$Txt00010002 = $in{'TXT00010002'};
	$Id00010002 = $in{'ID00010002'};
	$Txt00010003 = $in{'TXT00010003'};
	$Id00010003 = $in{'ID00010003'};
	$Txt00010004 = $in{'TXT00010004'};
	$Id00010004 = $in{'ID00010004'};
	$Txt00010005 = $in{'TXT00010005'};
	$Id00010005 = $in{'ID00010005'};
	$Kst00010000 = $in{'KST00010000'};
	$Kst00010001 = $in{'KST00010001'};
	$Kst00010002 = $in{'KST00010002'};
	$Seqr0001 = $in{'SEQR0001'};
	$Allpoint = $in{'ALLPOINT'};
	$Gokakupoint = $in{'GOKAKUPOINT'};

	if ($ActionCD eq 'NEW'){
		$MonsyuID = $year.$mon.$mday.$hour.$min.$sec;

	}

	if (length($Strymd) eq 0 ) {
		$InputErrMsg1 = "掲載開始日を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Strymd) eq 8 ) {
	}else{
		$InputErrMsg1 = "掲載開始日を８桁で入力してください。例） $Trkymd";
		DSP_INPUTERRMSG();
	}
	if ( $Strymd =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "掲載開始日を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}


	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<meta http-equiv=Content-Type content=text/html; charset=x-sjis>\n";
	print "<title>問題作成ツール確認</title>\n";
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
	print "<body bgcolor=#FFFFFF>\n";
	print "<div align=center><center>\n";
	print "\n";
	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	#$MonsyuID = 'MS'.$year.$mon.$mday.$hour.$min.$sec.'02';



	$PistrSINGQSTR=$Monsyunam;
	COV_SINGQSTR();
	$CMonsyunam=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt0001;
	COV_SINGQSTR();
	$CTxt0001=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt00010001;
	COV_SINGQSTR();
	$CTxt00010001=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt00010002;
	COV_SINGQSTR();
	$CTxt00010002=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt00010003;
	COV_SINGQSTR();
	$CTxt00010003=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt00010004;
	COV_SINGQSTR();
	$CTxt00010004=$PistrSINGQSTR;

	$PistrSINGQSTR=$Txt00010005;
	COV_SINGQSTR();
	$CTxt00010005=$PistrSINGQSTR;

	$PistrSINGQSTR=$Kst00010000;
	COV_SINGQSTR();
	$CKst00010000=$PistrSINGQSTR;

	$PistrSINGQSTR=$Kst00010001;
	COV_SINGQSTR();
	$CKst00010001=$PistrSINGQSTR;

	$PistrSINGQSTR=$Kst00010002;
	COV_SINGQSTR();
	$CKst00010002=$PistrSINGQSTR;

	

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$MonsyuID.'"'." NAME =".'"'."MONSYUID".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$MembID.'"'." NAME =".'"'."MAKMEMBID".'"'." >\n";

	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "   <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."1".'"'." NAME =".'"'."MAXREC".'"'." >\n";
	#print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."Ｅメールサンプル（２００００１３０）".'"'." NAME =".'"'."MONSYUNAM".'"'." SIZE =".'"'."80".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."9000".'"'." NAME =".'"'."SECID".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."ユーザーブランド".'"'." NAME =".'"'."SECNAM".'"'." SIZE =".'"'."80".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."7002".'"'." NAME =".'"'."SBTID".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CMonsyunam.'"'." NAME =".'"'."MONSYUNAM".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Seqq0001.'"'." NAME =".'"'."SEQQ0001".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Point0001.'"'." NAME =".'"'."POINT0001".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt0001.'"'." NAME =".'"'."TXT0001".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Kbn0001.'"'." NAME =".'"'."KBN0001".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Seqr0001.'"'." NAME =".'"'."SEQR0001".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt00010001.'"'." NAME =".'"'."TXT00010001".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt00010002.'"'." NAME =".'"'."TXT00010002".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt00010003.'"'." NAME =".'"'."TXT00010003".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt00010004.'"'." NAME =".'"'."TXT00010004".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CTxt00010005.'"'." NAME =".'"'."TXT00010005".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Id00010001.'"'." NAME =".'"'."ID00010001".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Id00010002.'"'." NAME =".'"'."ID00010002".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Id00010003.'"'." NAME =".'"'."ID00010003".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Id00010004.'"'." NAME =".'"'."ID00010004".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Id00010005.'"'." NAME =".'"'."ID00010005".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CKst00010000.'"'." NAME =".'"'."KST00010000".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CKst00010001.'"'." NAME =".'"'."KST00010001".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$CKst00010002.'"'." NAME =".'"'."KST00010002".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Allpoint.'"'." NAME =".'"'."ALLPOINT".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Gokakupoint.'"'." NAME =".'"'."GOKAKUPOINT".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Monsyumemo.'"'." NAME =".'"'."MONSYUMEMO".'"'." >\n";

	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Strymd.'"'." NAME =".'"'."STRYMD".'"'." >\n";
	print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'.$Dspcnt.'"'." NAME =".'"'."DSPCNT".'"'." >\n";

	print "\n";
	print "<body bgcolor=#FFCC00>\n";
	print "<div align=center>\n";
	print "\n";
	print "<table border=0 width=650 height=463>\n";
	print "  <tr>\n";
	print "    <td width=100% bgcolor=#FFFFFF height=459>\n";
	print "      <p align=right>　\n";
	print "      <center>\n";
	print "\n";
	print "    <div align=center><table border=0 width=650>\n";
	print "      <tr>\n";
	print "        <td width=74% valign=top><div align=center><center><table border=0 width=650 height=285> \n";
	print "          <tr> \n";
	print "            <td width=100% height=281><p align=center><img border=0 src=$PCIMAGFILE/toplogo.gif></p><p align=center><br> \n";
	print "            <b>■　ＱＡＣｒｅａｔｏｒ　Ｗｅｂ■</b> \n";
	print "            </p> \n";
	print "            <div align=center><center><table border=1 width=650> \n";
	print "              <tr> \n";
	print "                <td  width=20% align=center><font size=3>問題名</font></td> \n";

	$PistrTAGSTR=$Monsyunam;
	COV_TAGSTR();
	$TMonsyunam=$PistrTAGSTR;

	print "                <td ><small>$TMonsyunam<br>\n";
	print "                  </small></td> \n";
	print "              </tr> \n";


	print "              <tr> \n";
	print "                <td  width=20% align=center><font size=3>掲載開始日</font></td> \n";

	$PistrTAGSTR=$Strymd;
	COV_TAGSTR();
	$TStrymd=$PistrTAGSTR;

	print "                <td ><small>$TStrymd<br>\n";
	print "                  </small></td> \n";
	print "              </tr> \n";

	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>問題文</font></td> \n";

	$PistrTAGSTR=$Txt0001;
	COV_TAGSTR();
	$TTxt0001=$PistrTAGSTR;

	print "                <td width=75%><small>$TTxt0001<br>\n";
	print "                  </small></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>選択肢１：</font></td> \n";
	print "                <td width=75%><small>\n";


	$PistrTAGSTR=$Txt00010001;
	COV_TAGSTR();
	$TTxt00010001=$PistrTAGSTR;

	print "$TTxt00010001<br>\n";
	print "                  </small></td> \n";
	if ($Seqr0001 eq 1){
		print "         <td><font size=1>正解</font></td> \n";
		print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."0001".'"'." NAME =".'"'."SEQS0001".'"'." >\n";
	}
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>選択肢２：</font></td> \n";
	print "                <td width=75%><small>\n";

	$PistrTAGSTR=$Txt00010002;
	COV_TAGSTR();
	$TTxt00010002=$PistrTAGSTR;

	print "$TTxt00010002<br>\n";
	print "                  </small></td> \n";
	if ($Seqr0001 eq 2){
		print "         <td><font size=1>正解</font></td> \n";
		print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."0002".'"'." NAME =".'"'."SEQS0001".'"'." >\n";
	}
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>選択肢３：</font></td> \n";
	print "                <td width=75%><small>\n";

	$PistrTAGSTR=$Txt00010003;
	COV_TAGSTR();
	$TTxt00010003=$PistrTAGSTR;

	print "$TTxt00010003<br>\n";
	print "                  </small></td> \n";
	if ($Seqr0001 eq 3){
		print "         <td><font size=1>正解</font></td> \n";
		print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."0003".'"'." NAME =".'"'."SEQS0001".'"'." >\n";
	}
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>選択肢４：</font></td> \n";
	print "                <td width=75%><small>\n";

	$PistrTAGSTR=$Txt00010004;
	COV_TAGSTR();
	$TTxt00010004=$PistrTAGSTR;

	print "$TTxt00010004<br>\n";
	print "                  </small></td> \n";
	if ($Seqr0001 eq 4){
		print "         <td><font size=1>正解</font></td> \n";
		print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."0004".'"'." NAME =".'"'."SEQS0001".'"'." >\n";
	}
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% align=center><font size=3>選択肢５：</font></td> \n";
	print "                <td width=75%><small>\n";

	$PistrTAGSTR=$Txt00010005;
	COV_TAGSTR();
	$TTxt00010005=$PistrTAGSTR;

	print "$TTxt00010005<br>\n";
	print "                  </small></td> \n";
	if ($Seqr0001 eq 5){
		print "         <td><font size=1>正解</font></td> \n";
		print " <INPUT TYPE = ".'"'."hidden".'"'."  VALUE = ".'"'."0005".'"'." NAME =".'"'."SEQS0001".'"'." >\n";
	}
	print "              </tr> \n";
	print "              <tr> \n";

	$PistrTAGSTR=$Kst00010000;
	COV_TAGSTR();
	$TKst00010000=$PistrTAGSTR;

	$PistrTAGSTR=$Kst00010001;
	COV_TAGSTR();
	$TKst00010001=$PistrTAGSTR;

	$PistrTAGSTR=$Kst00010002;
	COV_TAGSTR();
	$TKst00010002=$PistrTAGSTR;


	print "                <td width=20% align=center><font size=3>問題に対する解説文</font></td> \n";
	print "                <td width=75%><small>$TKst00010000$TKst00010001$TKst00010002<br>\n";
	print "                  </small></td> \n";
	print "              </tr> \n";
	print "              <tr> \n";
	print "                <td width=20% colspan=3><p align=center><br> \n";

	if ($ActionCD eq 'SMP'){

		print "                <small><INPUT TYPE=button NAME=Add VALUE=確定 onClick=doIt('DSP_MEMBMAKWEBTESTOK','SMP')>　　\n";
		print "                </small></td> \n";
	}else{

		print "                <small><INPUT TYPE=button NAME=Add VALUE=確定 onClick=doIt('DSP_MEMBMAKWEBTESTOK','')>　　\n";
		print "                </small></td> \n";
	}
	print "              </tr> \n";
	print "            </table> \n";
	print "            </center></div><p align=center>　</td> \n";
	print "          </tr> \n";
	print "        </table> \n";
	print "        </center></div></td> \n";
	print "      </tr> \n";
	print "    </table> \n";
	print "</div><p align=center></center></td>  \n";
	print "  </tr>  \n";
	print "</table>  \n";
	print "</div>  \n";
	print "<P align=center><b>All rights reserved Dot-Advance</b></P> \n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

