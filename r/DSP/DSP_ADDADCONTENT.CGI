#!/usr/local/bin/perl
##########################################
#  表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_ADDADCONTENT {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	$Spdkuji = $in{'SPDKUJI'};
	$Dmsubject = $in{'DMSUBJECT'};


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	if (sub_p16strlength($AC) eq 0){
	}else{
		$AdcontID=$AC;

	}

	$ZMelmagx='';

	$Vmail = '';

	$PistrADCONTID=$AdcontID;
	SQL_CHK_6191_ADCONTID();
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


	$PistrADCONTID=$AdcontID;
	SQL_CHK_6190_ADCONTID();
	$sthz=$sth;
	if ($intRet eq 0){
	}
	else {
		$ref = $sthz->fetchrow_hashref();
        	$AdcontID = $ref->{'ADCONTID'};
        	$Adcontnam = $ref->{'ADCONTNAM'};
        	$Url = $ref->{'URL'};
        	$Imgurl = $ref->{'IMGURL'};
        	$AdjanruID = $ref->{'ADJANRUID'};
        	$Spdkuji = $ref->{'SPDKUJI'};
        	$Dmsubject = $ref->{'DMSUBJECT'};
	}


	$PistrTAGSTR = $Dmsubject;
	COV_TAGSTR();
	$TDmsubject=$PistrTAGSTR;
	
	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";

	print "<title> AD 登録ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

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
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt2(stcall,act)\n";
	print "{\n";
	print "	document.Form2.AC.value = act;\n";
	print "	document.Form2.SC.value = stcall;\n";
	print "	document.Form2.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#CCCCFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

#	print "<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form1>\n";
#	print "<INPUT TYPE=hidden NAME=AC VALUE=\"\">\n";
#	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_ADDADCONTENT\" >\n";
#	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
#	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
#	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
#
#	print "<br>検索キーワード\n";
#	print "<br>広告：日付<INPUT TYPE=text NAME=ADCONTDATENAM size=60  value=\"$Adcontdatenam\"><br>\n";
#	print "<br>広告：編集者<INPUT TYPE=text NAME=ADCONTWRTNAM size=60  value=\"$Adcontwrtnam\"><br>\n";
#	print "<input type=\"submit\" name=\"Submitm\" value=\"検索\" >\n";
#
#	$PistrSINGQSTR2 = $Adcontdatenam;
#	COV_SINGQSTR2();
#	$Adcontdatenam2=$PistrSINGQSTR2;
#
#	$PistrSINGQSTR2 = $Adcontwrtnam;
#	COV_SINGQSTR2();
#	$Adcontwrtnam2=$PistrSINGQSTR2;
#
#	#検索結果
#	$PistrADCONTDATENAM=$Adcontdatenam2;
#	$PistrADCONTWRTNAM=$Adcontwrtnam2;
#	SQL_CHK_6190_ADCONTDATEWRTNAM();
#	if ($intRet eq 0){
#		print "検索該当無し。 <br>\n";
#	}else{
#		while($ref = $sth->fetchrow_hashref()) {
#	        	$AdcontID = $ref->{'ADCONTID'};
#	        	$Adcontdatenam = $ref->{'ADCONTDATENAM'};
#	        	$Adcontwrtnam = $ref->{'ADCONTWRTNAM'};
#
#
#			$JanruID = $ref->{'JANRUID'};
#		}
#
#		#前回のデベロッパーツールの内容をい取得（デベロッパーツール配信予\約の内容）
#
#		$Vmail = '';
#
#		$PistrADCONTID=$AdcontID;
#		SQL_CHK_6191_ADCONTID();
#		$Kair=0;
#		while($ref = $sth->fetchrow_hashref()) {
#
#			$Kair++;
#			if ($Kair eq 1){
#			}else{
#				$Vmail .= "\n";
#			}
#
#		       	$Melmagx = $ref->{'MELMAGX'};
#			$Vmail .= "$Melmagx";
#
#		}
#
#		#$PistrTAGSTR = $Vmail;
#		#COV_TAGSTR();
#		#$Vmail=$PistrTAGSTR;
#
#		$Melmagx=$Vmail;
#
#		$ZMelmagx=$Melmagx;
#
#	}
#
#
#	$AJanruID=$JanruID;
#
#	print "</FORM>\n";

#	$PistrADJANRUID=500;
#	SQL_CHK_6190_ADJANRUID();

	print "<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form2>\n";
	print "<INPUT TYPE=hidden NAME=AC VALUE=\"\">\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_ADDADCONTENT\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	SQL_CHK_6190_ADCONTIDALLORDERADCONTID();
	$sthz=$sth;

	if ($intRet eq 0){
		print "メッセージマスタは登録されておりません。 <br>\n";
	}
	else {
		print "<table>\n";
		print "<TR>\n";
		print "<TD colspan=2>\n";
		print "登録済みメッセージ情報";
		print "</TD>\n";
		print "<TD>\n";
		print "$reccount 件 \n";
		print "</TD>\n";
		print "</TR>\n";
		print "</table>\n";
		print "<table>\n";
		while($ref = $sthz->fetchrow_hashref()) {
	        	$VAdcontID = $ref->{'ADCONTID'};
	        	$VAdcontnam = $ref->{'ADCONTNAM'};
	        	$VUrl = $ref->{'URL'};
	        	$VAdjanruID = $ref->{'ADJANRUID'};
	        	$VSpdkuji = $ref->{'SPDKUJI'};
	        	$VDmsubject = $ref->{'DMSUBJECT'};

			$PistrTAGSTR = $VDmsubject;
			COV_TAGSTR();
			$TVDmsubject=$PistrTAGSTR;


			print "<TR>\n";
			#print "<TD>\n";
			#print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_ADDADCONTENTOK&ADCONTID=$VAdcontID&AC=ADEL&NYMD=$XNkyymd&NTIM=$XNkytim&MEMBID=$MembID\">\n";
			#print "<font size=1><b>削除</b></font></a></td>\n";
			#print "</TD>\n";
			print "<TD>\n";
			#print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_ADDADCONTENT&ADCONTID=$VAdcontID&URL=$VUrl&NYMD=$XNkyymd&NTIM=$XNkytim&MEMBID=$MembID\">\n";
			#print "<font size=1><b>変更</b></font></a></td>\n";

			print "                    <input type=\"button\" name=\"b3\" value=\"変更・削除\" onClick=doIt2('DSP_ADDADCONTENT','$VAdcontID')>\n";

			print "</TD>\n";
			print "<TD>\n";
			print "<TD>\n";
			print "<font size=1>\n";
			print "$VAdcontID \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=1>\n";
			print "$VAdcontnam \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=1>\n";
			print "<a href=\"$VUrl\" target=\"_blank\">$VUrl</a> \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=1>\n";
			print "$TVDmsubject \n";
			print "</font >\n";
			print "</TD>\n";
			print "<TD>\n";
			print "<font size=1>\n";
			print "$VSpdkuji \n";
			print "</font >\n";
			print "</TD>\n";

			print "<TD>\n";
			print "<font size=1>\n";


			SQL_CHK_6412_ADJANRUIDALLORDERADJANRUID();
			#件数の獲得
			$reccount = $sth->rows;
			while($ref = $sth->fetchrow_hashref()) {
		        	$SAdjanruID = $ref->{'ADJANRUID'};
		        	$SAdjanrunam = $ref->{'ADJANRUNAM'};
		
				if ($SAdjanruID eq $VAdjanruID ) {
					print "        		$SAdjanrunam\n";
				}
				else {
				}

			}
			print "</font >\n";
			print "</TD>\n";

			print "</TR>\n";
		}
		print "</table>\n";
	}
	print "</FORM>\n";

	print "<hr>\n";


	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC VALUE=\"\">\n";
	print "	<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_ADDADCONTENTOK\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##広告ID自動のとき
#	print "<INPUT TYPE=hidden VALUE =\"$AdcontID\"  NAME=\"ADCONTID\" >\n";

#広告ID指定のとき
	print "広告ID <INPUT TYPE=text VALUE =\"$AdcontID\"  NAME=\"ADCONTID\" ><br>\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ AD 登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	#print "        <hr>\n";
	#print "        <blockquote> \n";
	#print "          <p><font size=\"2\">AD 登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	#print "            </font></p>\n";
	#print "        </blockquote>\n";



	print "        <hr>\n";
	print "        <blockquote> \n";



	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td > AD の内容を下記に入力お願いします  </td>\n";
	print "                </tr>\n";
	print "              </table> \n";


	print "          AD のジャンル は？<br>\n";
	print "                    <select size=\"1\" name=\"ADJANRUID\">\n";
#	SQL_CHK_6410_JANRUIDALLORDERJANRUID();
#	#件数の獲得
#	$reccount = $sth->rows;
#	while($ref = $sth->fetchrow_hashref()) {
#        	$SJanruID = $ref->{'JANRUID'};
#        	$SJanrunam = $ref->{'JANRUNAM'};
#		
#		if ($SJanruID eq 500){
#			if ($SJanruID eq $AJanruID ) {
#				print "        		<option value=$SJanruID selected>$SJanrunam</option>\n";
#			}
#			else {
#				print "        		<option value=$SJanruID>$SJanrunam</option>\n";
#			}
#		}
#
#	}

	##当面は、固定
	$SJanruID=0;
	$SJanrunam='すべてのＤＭに掲載する';
	print "        		<option value=$SJanruID>$SJanrunam</option>\n";

	print "      </select>（どのジャンルの？・・・。）<br><font size=2 color=#FF0000>※必須項目です。</font><br>\n";
	print "		 <hr>\n";

	print "              <table width=\"600\" border=\"0\" > \n";



	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" height=\"20\"> \n";
	print "                    <p>   $Janrunam の内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br></font></p>\n";
	print "                  </td>\n";

	print "                  <td bgcolor=\"#00CCCC\"> \n";

	print "                     <table>\n";
	print "                      <tr>\n";
	print "                       <td>\n";

	#print "                        広告：ＩＤ<br>※必須\n";
	#print "                        <INPUT TYPE=text NAME=ADCONTID size=20 maxlength=8  value=\"$AdcontID\"><hr>\n";

	print "                         下記のＵＲＬを、スピードくじＵＲＬの印字部分と入れ替えてください。\n";
	print "                          <input type=text size=80 value=\"$PCNOSEKAEURL2\"><br>\n";

	print "                        広告：タイトル<br>※必須\n";
	print "                        <INPUT TYPE=text NAME=DMSUBJECT size=80 value=\"$TDmsubject\"><hr>\n";

	print "                        広告：スピードくじの有無 0:つけない 1:つける<br>※必須\n";
	print "                        <INPUT TYPE=text NAME=SPDKUJI size=5 value=\"$Spdkuji\" maxlength=1 ><hr>\n";

	print "                        広告：ＵＲＬ<br>※必須\n";
	print "                        <INPUT TYPE=text NAME=URL size=80 value=\"$Url\"><hr>\n";

	print "                        広告：内容<br>\n";
	print "                        <textarea name=\"MELMAGX\" cols=\"80\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea><hr>\n";



	print "                       </td>\n";
	print "                      </tr>\n";
	print "                     </table>\n";
	print "                   </td>\n";
	print "                </tr>\n";

	print "              </table> \n";
	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";



	print "              <center>\n";

	#print "                        <input type=\"submit\" name=\"Submitm\" value=\"新規登録\" >\n";
	#print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";

	if (length($AdcontID) eq 0){
		print "                        <input type=\"button\" name=\"Submitm\" value=\"新規登録\" onClick=doIt('DSP_ADDADCONTENTOK','AINS')>\n";
		print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	}else{
		print "                        <input type=\"button\" name=\"Submitm\" value=\"変更\"  onClick=doIt('DSP_ADDADCONTENTOK','AINS')>\n";
		print "                        <input type=\"button\" name=\"Submitm\" value=\"削除\"  onClick=doIt('DSP_ADDADCONTENTOK','ADEL')>\n";
	}

	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Copyright(c)2001 Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

