#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_DTMEMBTRKKAKU {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	$PistrTRIMSTR = $Dmsubject;
	COV_TRIMSTR();
	$Dmsubject=$PistrTRIMSTR;


	$PistrTRIMSTR = $Melmagx;
	COV_TRIMSTR();
	$Melmagx=$PistrTRIMSTR;


	$PistrDTJANRUID=$DtjanruID;
	SQL_CHK_6411_DTJANRUID();
	if ($intRet eq 0){
		print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Dtjanrunam = $ref->{'DTJANRUNAM'};
	}

	if (length($Dmsubject) eq 0 ) {
		$InputErrMsg1 = "デベロッパーツール $Dtjanrunam の件名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Melmagx) eq 0 ) {
		$InputErrMsg1 = "デベロッパーツール $Dtjanrunam の内容を入力してください。";
		DSP_INPUTERRMSG();
	}



	$PistrSINGQSTR = $Dmsubject;
	COV_SINGQSTR();
	$CDmsubject=$PistrSINGQSTR;

	$PistrMELMAGXSTR = $Melmagx;
	COV_MELMAGXSTR();
	$CMelmagx=$PistrMELMAGXSTR;



	$PistrTAGSTR = $Dmsubject;
	COV_TAGSTR();
	$TDmsubject=$PistrTAGSTR;

	$PistrTAGSTR2 = $Melmagx;
	COV_TAGSTR2();
	$TMelmagx=$PistrTAGSTR2;




	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "<head>\n";

	print "<title>デベロッパーツール $Dtjanrunam 登録確認ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";

	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#CCCCFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";

#メールマガジンの変更は不可。変更したい場合は、一度取り消して、再登録が必要です。
	if ($Maxseq12 eq 'DEL'){
		print "	<INPUT TYPE=hidden NAME=SC  value=\"DSP_DTMEMBTRKDELOK\" >\n";
	}else{

		print "	<INPUT TYPE=hidden NAME=SC  value=\"DSP_DTMEMBTRKOK\" >\n";

	}

	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



##メールマガジン内容
	print "	<INPUT TYPE=hidden NAME=DMSUBJECT value=\"$CDmsubject\" >\n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX\" value=\"$CMelmagx\" >\n";



	print "<INPUT TYPE=hidden VALUE =\"$DtjanruID\"  NAME=\"DTJANRUID\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";
	#print "      <table border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"left\">\n";
	#print "        <tr> \n";

	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ $Dtjanrunam 登録確認ページ◆<br>\n";
	print "          </b></font></p>\n";

	print "        <blockquote> \n";





	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"3\"><b>★ $Dtjanrunam 登録　確認★</b></font><font size=\"3\"><font size=\"2\"><br>\n";
	print "            </b></font></p>\n";


	print "                <center> \n";


	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td > $Dtjanrunam の内容</td>\n";
	print "                </tr>\n";
	print "              </table> \n";

	print "              <table width=\"600\" border=\"0\" > \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#CCFFFF\" >件名（ $Dtjanrunam のタイトルです。）</td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"85%\" > \n";
	print "                    $TDmsubject\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" > \n";
	print "                     $Dtjanrunam の内容\n";
	print "                  </td>\n";

	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";


	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";

	print "                </tr>\n";


	print "              </table> \n";
	print "                </center> \n";



	print "            </blockquote>\n";
	print "            <p> \n";

	print "		 <hr>\n";


	print "              <center>\n";

#メールマガジンの変更は不可。変更したい場合は、一度取り消して、再登録が必要です。
	if ($Maxseq12 eq 'DEL'){

		print "                        <input type=\"submit\" name=\"Submitm\" value=\"取り消し 確定\"  >\n";
	}else{

		print "                        <input type=\"submit\" name=\"Submitm\" value=\"登録 確定\"  >\n";

	}
	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "              </center>\n";
	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";

	#print "          </form>\n";

	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\">Copyright(c)2001 Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

