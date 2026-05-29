#!/usr/local/bin/perl
##########################################
#  メール一斉発信  2000.04.17
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZMAILHASSIN {



	$Vmal ='';
	if ($ActionCD eq 'MAILCOM'){
	#アイネットマコトにメール配信します

		SQL_CHK_0011_ALL();
		$sthm = $sth;


		if ($intRet eq 0){
		#ＮＧ

		}
		else {


			while($ref = $sthm->fetchrow_hashref()) {
				#オーダー情報を取得
			       	$VEmail = $ref->{'EMAIL'};
			       	$VHname = $ref->{'HNAME'};

	
				$Vmal .= $VEmail.",".$VHname."\n";

			}
		}

	}



	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>アイネットマコトのマガジン代理登録メール一斉発信</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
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
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=Action >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "<table width=\"100%\" border=\"0\">\n";
	print "  <tr>\n";
	print "    <td> \n";
	print "      <table width=\"100%\" border=\"0\">\n";
	print "        <tr>\n";
	print "          <td>\n";
	print "            <div align=\"center\"> </div>\n";
	print "            <p>　</p>\n";
	print "            <p align=\"center\">　</p>\n";


	print "            <table width=\"50%\" border=\"3\" align=\"center\" bordercolorlight=\"#0000FF\" bordercolordark=\"#0000FF\">\n";
	print "              <tr>\n";
	print "                <td height=\"19\">\n";
	print "                  <div align=\"center\">\n";
	print "                    <p>　</p>\n";
	print "                    <p>　</p>\n";
	print "                  </div>\n";
	print "                </td>\n";
	print "              </tr>\n";
	print "            </table>\n";


	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"4\">メール一斉発信ツール</font></b></p>\n";
	print "              <table border=\"1\" align=\"center\" bordercolorlight=\"#FFFFFF\" bordercolordark=\"#FFFFFF\">\n";
	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　送信者一覧<br>メールアドレス [改行]</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <textarea wrap = soft  rows =10 cols = 50 size = 250 NAME = MAILEMAILHNAME>\n";
	print "$Vmal</textarea >\n";
	print "                    　 </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　メールマガジン</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";

	print "                              <select name=\"MGZID\" size=\"1\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
	#print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
	#print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	#print " onMouseOver=\"this.focus()\" \n";
	print ">\n";


	#print "                          <option>下記より選択してください</option>\n";
	#SQL_CHK_6400_SYOKUIDALLORDERSYOKUID();
	SQL_CHK_6910_ALL();

	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SMgzID = $ref->{'MGZID'};
        	$SEmail = $ref->{'EMAIL'};
        	$SMelmagnam = $ref->{'MELMAGNAM'};

		if ($SMgzID eq $MgzID ) {
			print "        		<option value=$SMgzID selected>$SMelmagnam</option>\n";
		}
		else {
			print "        		<option value=$SMgzID>$SMelmagnam</option>\n";
		}
	}


	print "                              </select>\n";
	print "                              <br>\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　件名</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <input type=\"text\" name=\"MAILTITLE\" size=\"60\" > \n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">  Fromメールアドレス</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <input type=\"text\" name=\"MAILFROM\" size=\"60\" > \n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　送信内容</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <textarea wrap = soft  rows =30 cols = 70 size = 250 NAME = MAILNAIYO>\n";
	print "</textarea >\n";
	print "                    　 </td>\n";
	print "                </tr>\n";
	print "              </table>\n";
	print "              <p align=\"center\">　</p>\n";
	print "              <p align=\"center\"> \n";
	print "                <input type=\"button\" name=\"button\" value=\"送信\"  onClick=doIt('DSP_MGZMAILHASSINOK','')>\n";
	print "                <input type=\"reset\" name=\"Submit2\" value=\"リセット\">\n";
	print "              </p>\n";
	print "              <p>　</p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <div align=\"center\"></div>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved アイネットマコト</b></font></p>\n";
	print "          </td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "      <p>　</p>\n";
	print "      </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

