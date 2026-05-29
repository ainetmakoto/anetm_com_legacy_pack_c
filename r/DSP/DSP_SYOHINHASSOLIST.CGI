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
sub DSP_SYOHINHASSOLIST {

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

	print "<title> 賞品の発送</title>\n";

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
	print "テキスト表\示<a href=\"$PCCGINAME_00?SC=DSP_SYOHINHASSOLISTTEXT&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >賞品発送一覧</a><br>\n";


	print "<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC VALUE=\"\">\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_ADDADCONTENT\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";






	$r=0;


	print "●七福神発送するご当選の賞品 \n";
	$PistrMOSTS=$PCMOFLG_02;
	SQL_CHK_6970_MOSTSDESCODERID();
	$sthu = $sth;
	if ($intRet eq 0){
		print "            <p>ご当選履歴はありません。</p>\n";
	}else{

		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009966 bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#009966 width=\"5%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>日付 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#009966 width=\"20%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>賞品 </b></font>\n";
		print " </td> \n";

		print " <td align=center bgcolor=#009966 width=\"20%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>氏名 </b></font>\n";
		print " </td> \n";

		print " <td align=center bgcolor=#009966 width=\"25%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>住所 </b></font>\n";
		print " </td> \n";

		print " <td align=center bgcolor=#009966 width=\"25%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>コメント </b></font>\n";
		print " </td> \n";

		print " <td align=center bgcolor=#009966 width=\"5%\"> \n";
		print " <font size=\"2\" color=#FFFFFF><b>賞品発送依頼 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$SeqID = $ref->{'SEQID'};
	        	$Vp = $ref->{'VP'};
	        	$Mosts = $ref->{'MOSTS'};
	        	$Tkrvpnam = $ref->{'TKRVPNAM'};
	        	$Trkymd = $ref->{'TRKYMD'};
	        	$Trktim = $ref->{'TRKTIM'};
	        	$MembID = $ref->{'MEMBID'};

			$PistrTAGSTR = $Tkrvpnam;
			COV_TAGSTR();
			$TTkrvpnam=$PistrTAGSTR;

			$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';


			#ここで一旦、ログインできるか確認する
			#引数に値をセット
			$PistrMEMBID = $MembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBIDALLSTS();

		    	$Loginymd = $year.$mon.$mday;
		    	$Logintim = $hour.':'.$min.':'.$sec;

			if ($intRet eq 0){
			#新規追加する


				#SQL_INS_6010_MEMBID();

			}else{
			#すでに登録済みの場合は、無視


				$ref = $sth->fetchrow_hashref();

		        	$Email = $ref->{'EMAIL'};
		        	$Hname = $ref->{'HNAME'};
		        	$Pass = $ref->{'PASS'};
		        	$Ybnno = $ref->{'YBNNO'};
		        	$AdrkenID = $ref->{'ADRKENID'};
		        	$Gp = $ref->{'GP'};
		        	$Vp = $ref->{'VP'};
		        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
		        	$MonthID = $ref->{'MONTHID'};
		        	$DayID = $ref->{'DAYID'};
		        	$SexID = $ref->{'SEXID'};
		        	$SyokuID = $ref->{'SYOKUID'};
		        	$JyusyoID = $ref->{'JYUSYOID'};
		        	$SyID = $ref->{'SYID'};
		        	$Imode = $ref->{'IMODE'};
		        	$OyamembID = $ref->{'OYAMEMBID'};

			       	$Login = $ref->{'LOGIN'};
			       	$Nkyymd = $ref->{'NKYYMD'};
			       	$Nkytim = $ref->{'NKYTIM'};

		        	$Cmpname = $ref->{'CMPNAME'};
		        	$Cmpnamef = $ref->{'CMPNAMEF'};

		        	$Simei = $ref->{'SIMEI'};
		        	$Simeif = $ref->{'SIMEIF'};
		        	$Adrsi = $ref->{'ADRSI'};
		        	$Jtelno = $ref->{'JTELNO'};
		        	$Faxno = $ref->{'FAXNO'};

			}


			##都道府県
			$Adrkennam='';
			$PistrADRKENID=$AdrkenID;
			SQL_CHK_6330_ADRKENID();
			while($ref = $sth->fetchrow_hashref()) {
        			$SAdrkenID = $ref->{'ADRKENID'};
        			$SAdrkennam = $ref->{'ADRKENNAM'};
				$Adrkennam=$SAdrkennam;
			}

			##ヘッダ
			$r++;
			$Vmail = '';

			$PistrODERID = $OderID;		  
			$PistrSEQID = $SeqID;		  
			SQL_CHK_6972_ODERIDSEQID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					#$Vmail .= "\n";
				}
		
			       	$Melmagx = $ref->{'MELMAGX'};
				$Vmail .= "$Melmagx";

			}


			$Melmagx=$Vmail;

			$PistrTAGSTR2 = $Melmagx;
			COV_TAGSTR2();
			$TMelmagx=$PistrTAGSTR2;

			$TZMelmagx=$TMelmagx;

			$PistrTAGSTR = $Adrkennam;
			COV_TAGSTR();
			$TAdrkennam=$PistrTAGSTR;



			$PistrTAGSTR = $Cmpname;
			COV_TAGSTR();
			$TCmpname=$PistrTAGSTR;

			$PistrTAGSTR = $Cmpnamef;
			COV_TAGSTR();
			$TCmpnamef=$PistrTAGSTR;

			$PistrTAGSTR = $Simeif;
			COV_TAGSTR();
			$TSimeif=$PistrTAGSTR;

			$PistrTAGSTR = $Simei;
			COV_TAGSTR();
			$TSimei=$PistrTAGSTR;

			$PistrTAGSTR = $Ybnno;
			COV_TAGSTR();
			$TYbnno=$PistrTAGSTR;

			$PistrTAGSTR = $AdrkenID;
			COV_TAGSTR();
			$TAdrkenID=$PistrTAGSTR;

			$PistrTAGSTR = $Adrsi;
			COV_TAGSTR();
			$TAdrsi=$PistrTAGSTR;

			$PistrTAGSTR = $Jtelno;
			COV_TAGSTR();
			$TJtelno=$PistrTAGSTR;

			$PistrTAGSTR = $Faxno;
			COV_TAGSTR();
			$TFaxno=$PistrTAGSTR;



		#	$PistrTAGSTR = $Ybnno;
		#	COV_TAGSTR();
		#	$TYbnno=$PistrTAGSTR;
		#
		#	$PistrTAGSTR = $AdrkenID;
		#	COV_TAGSTR();
		#	$TAdrkenID=$PistrTAGSTR;

			$PistrTAGSTR = $SyokuID;
			COV_TAGSTR();
			$TSyokuID=$PistrTAGSTR;

			$PistrTAGSTR = $Birthdaynen;
			COV_TAGSTR();
			$TBirthdaynen=$PistrTAGSTR;

			$PistrTAGSTR = $MonthID;
			COV_TAGSTR();
			$TMonthID=$PistrTAGSTR;

			$PistrTAGSTR = $DayID;
			COV_TAGSTR();
			$TDayID=$PistrTAGSTR;

			$PistrTAGSTR = $SexID;
			COV_TAGSTR();
			$TSexID=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Pass;
			COV_TAGSTR();
			$TPass=$PistrTAGSTR;

			print " <tr> \n";
			print "  <td> <font size=2>\n";
			print "$Strymd \n";
			print "  </font></td> \n";
			print "  <td> <font size=2>\n";
			print "$TTkrvpnam \n";
			print "  </font></td> \n";

			print "  <td> <font size=2>\n";
			print "$TSimei ($TSimeif) \n";
			print "  </font></td> \n";
			print "  <td> <font size=2>\n";
			print "〒$TYbnno $TAdrkennam $TAdrsi tel:$TJtelno fax:$TFaxno\n";
			print "  </font></td> \n";

			print "  <td> <font size=2>\n";
			print "  $TZMelmagx &nbsp;</font></td> \n";

			print "  <td> <font size=2>\n";

			if ($Mosts eq 0){
				print "送付申\請していません \n";
			}elsif ($Mosts eq 2){
				print "送付申\請済み \n";
			}elsif ($Mosts eq 4){
				print "発送済み \n";
			}else{
				print "キャンセル、または無効 \n";

			}


			$Ukchk = 'UK'.$r;
			print " <input type=checkbox name=$Ukchk >\n";
			$Uklst = 'UL'.$r;
			print "	<INPUT TYPE=hidden NAME=$Uklst value=$OderID >\n";
			$Uklst = 'US'.$r;
			print "	<INPUT TYPE=hidden NAME=$Uklst value=$SeqID >\n";
			$Uklst = 'UM'.$r;
			print "	<INPUT TYPE=hidden NAME=$Uklst value=$MembID >\n";

			print "  </font></td> \n";
			print " </tr> \n";



		}

		print "</table> \n";

	}

















	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";

	print "</FORM>\n";



	print "              <center>\n";


	print "                        <input type=\"button\" name=\"Submitm\" value=\"発送\" onClick=doIt('DSP_SYOHINHASSOLISTKAKU','AINS')>\n";
	##print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";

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

