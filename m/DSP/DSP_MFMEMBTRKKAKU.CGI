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
sub DSP_MFMEMBTRKKAKU {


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


	$PistrJANRUID=$JanruID;
	SQL_CHK_6410_JANRUID();
	if ($intRet eq 0){
		print "ジャンル登録されておりません。 <br>\n";
	}else{
		$ref = $sth->fetchrow_hashref();
        	$Janrunam = $ref->{'JANRUNAM'};
	}

	if (length($Dmsubject) eq 0 ) {
		$InputErrMsg1 = "ネットコネクション $Janrunam 募集の件名を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Melmagx) eq 0 ) {
		$InputErrMsg1 = "ネットコネクション $Janrunam 募集の内容を入力してください。";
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


	#ヘッダ表示
	DSP_HEAD();

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";

#メールマガジンの変更は不可。変更したい場合は、一度取り消して、再登録が必要です。
	if ($Maxseq12 eq 'DEL'){
		print "	<INPUT TYPE=hidden NAME=SC  value=\"DSP_MFMEMBTRKDELOK\" >\n";
	}else{

		print "	<INPUT TYPE=hidden NAME=SC  value=\"DSP_MFMEMBTRKOK\" >\n";

	}

	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";



##メールマガジン内容
	print "	<INPUT TYPE=hidden NAME=DMSUBJECT value=\"$CDmsubject\" >\n";

##メールマガジン内容明細
	print "	<INPUT TYPE=\"hidden\" NAME=\"MELMAGX\" value=\"$CMelmagx\" >\n";



	print "	 <input type=\"hidden\" name=\"ADRKENID\" value=\"$AdrkenID\" > \n";
	print "	 <input type=\"hidden\" name=\"NENDAIID\" value=\"$NendaiID\" > \n";
	print "	 <input type=\"hidden\" name=\"BRDID\" value=\"$BrdID\" > \n";
	print "	 <input type=\"hidden\" name=\"KOSEIID\" value=\"$KoseiID\" > \n";
	print "	 <input type=\"hidden\" name=\"SEXID\" value=\"$SexID\" > \n";

	print "<INPUT TYPE=hidden VALUE =\"$JanruID\"  NAME=\"JANRUID\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	print "        <p><font size=\"3\"><b>◆ $Janrunam 募集登録確認ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "          <p><font size=\"3\"><b>★ $Janrunam 募集登録　確認★</b></font><font size=\"3\"><font size=\"2\"><br>\n";
	print "            </b></font></p>\n";


	print "                <center> \n";


	print "$Janrunam 募集の内容<br>\n";

	print "              <table width=\"600\" border=\"0\" > \n";
	print "                <tr> \n";
	print "                  <td width=\"15%\" bgcolor=\"#9966FF\" ><font color=#FFFFFF>件名（ $Janrunam 募集のタイトルです。）</font></td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td width=\"85%\" > \n";
	print "                    $TDmsubject\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>$Janrunam 募集の内容</font>\n";
	print "                  </td>\n";

	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	print "                    $TMelmagx<br>\n";
	print "                     </font></td>\n";
	print "                </tr>\n";


	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>あなたの性別は</font>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	if ($SexID eq $PCASBTYPE_100){
		print "        		<font color=#FF0000><b>未公開</b></font>\n";
	}else{
		SQL_CHK_6310_SEXIDALLORDERSEXID();
		#件数の獲得
		$reccount = $sth->rows;
		while($ref = $sth->fetchrow_hashref()) {
	        	$SSexID = $ref->{'SEXID'};
	        	$SSexnam = $ref->{'SEXNAM'};
			if ($SSexID eq $SexID ) {
				print "        		<font color=#FF0000><b>$SSexnam</b></font>\n";
			}
			else {
			}
		}
	}
	print "                     </font></td>\n";
	print "                </tr>\n";


	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>あなたのお住まいの地域は</font>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		if ($SAdrkenID eq $AdrkenID ) {
			print "        		<font color=#FF0000><b>$SAdrkennam</b></font>\n";
		}
		else {
		}
	}
	print "                     </font></td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>あなたの年代は</font>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	SQL_CHK_6250_NENDAIIDALLORDERNENDAIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SNendaiID = $ref->{'NENDAIID'};
        	$SNendainam = $ref->{'NENDAINAM'};
		if ($SNendaiID eq $NendaiID ) {
			print "        		<font color=#FF0000><b>$SNendainam</b></font>\n";
		}
		else {
		}
	}
	print "                     </font></td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>あなたの血液型は</font>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	SQL_CHK_6320_BRDIDALLORDERBRDID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SBrdID = $ref->{'BRDID'};
        	$SBrdnam = $ref->{'BRDNAM'};
		if ($SBrdID eq $BrdID ) {
			print "        		<font color=#FF0000><b>$SBrdnam</b></font>\n";
		}
		else {
		}
	}
	print "                     </font></td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" > \n";
	print "                     <font color=#FFFFFF>あなたの性格アピールポイントは</font>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "                <tr> \n";
	print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"> \n";
	SQL_CHK_6260_KOSEIIDALLORDERKOSEIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SKoseiID = $ref->{'KOSEIID'};
        	$SKoseinam = $ref->{'KOSEINAM'};
		if ($SKoseiID eq $KoseiID ) {
			print "        		<font color=#FF0000><b>$SKoseinam</b></font>\n";
		}
		else {
		}
	}
	print "                     </font></td>\n";
	print "                </tr>\n";














	print "              </table> \n";
	print "                </center> \n";




	print "              <center>\n";

#メールマガジンの変更は不可。変更したい場合は、一度取り消して、再登録が必要です。
	if ($Maxseq12 eq 'DEL'){

		print "                        <input type=\"submit\" name=\"Submitm\" value=\"取り消し 確定\"  >\n";
	}else{

		print "                        <input type=\"submit\" name=\"Submitm\" value=\"登録 確定\"  >\n";

	}
	print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	print "              </center>\n";

	#print "          </form>\n";

	print "</FORM>\n";


	#フッタ表示
	DSP_FUTTA();




}
1;

