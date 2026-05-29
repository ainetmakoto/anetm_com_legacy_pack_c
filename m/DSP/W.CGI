#!/usr/local/bin/perl
##########################################
#  メルマガテスト書き出し  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考   DSP_MMSELWRT
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub W {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	#$PistrMEMBID = $MembID;		  
	#$PistrNKYYMD = $XNkyymd;		  
	#$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	#CHK_ANMMEMB();




	$MonsyuID = substr($AC,0,14);
	$MakmembID = substr($AC,14,8);



	#問題集の情報を取得します。
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_8020_MONSYUIDMAKMEMBID();
	if ($intRet eq 0){
		$InputErrMsg1 = "該当するメルマガテストは登録されておりません。";
		$InputErrMsg2 = "システムエラーが発生しました。";
		$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();
	}
	else {

		while($ref = $sth->fetchrow_hashref()) {
	        	$Monsyunam = $ref->{'MONSYUNAM'};
	        	$Secnam = $ref->{'SECNAM'};
	        	$Allpoint = $ref->{'ALLPOINT'};
	        	$Gokakupoint = $ref->{'GOKAKUPOINT'};
	        	$Monsyumemo = $ref->{'MONSYUMEMO'};
	        	$SbtID = $ref->{'SBTID'};
	        	$SecID = $ref->{'SECID'};

			$PiSbtID = $SbtID;
			GET_SBTIDMSG();
			$Sbtnam = $PiSbtname;

		}
	}


	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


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

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "var subCheckFlg = false;\n";
	print "function subCheck()\n";
	print "{\n";
	print "	if (subCheckFlg){\n";
	print "		return false;\n";
	print "	}else{\n";
	print "		subCheckFlg = true;\n";
	print "		return true;\n";
	print "	}\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";
        #print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	#print "</center> \n";

	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form onSubmit=\"return subCheck()\">\n";
	print "<INPUT TYPE=hidden NAME=Action value=\"AOUT\">\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"WA\">\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden NAME=EMAIL size=23 maxlength=8 value=$Email >\n";
	print "<INPUT TYPE=hidden NAME=HNAME size=23 maxlength=8 value=$Hname >\n";
	print "<INPUT TYPE=hidden NAME=MONSYUID size=23 maxlength=8 value=$MonsyuID >\n";
	print "<INPUT TYPE=hidden NAME=MAKMEMBID size=23 maxlength=8 value=$MakmembID >\n";
	print "<INPUT TYPE=hidden NAME=MAXREC size=23 maxlength=8 value=$Maxrec >\n";
	print "<INPUT TYPE=hidden NAME=SECID value=$SecID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center> \n";

	print "<table border=\"0\" width=\"70%\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "<tr>\n";
	print "<td >\n";

	print "<font size=\"4\"><b>◆問題</b></font><br>\n";




	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_8080_MONSYUIDMAKMEMBID();

	print "<br>\n";
	print "<br>\n";

	if ($intRet eq 0){
		print "該当するテストは登録されておりません。 <br>\n";
	}
	else {





		while($ref = $sth->fetchrow_hashref()) {
	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$QuesID = $ref->{'QUESID'};
	        	$Questext = $ref->{'QUESTEXT'};
	        	$SelID = $ref->{'SELID'};
	        	$Seltext = $ref->{'SELTEXT'};

	        	$Queskst = $ref->{'QUESKST'};





			$QUESSEQ = 'SEQQ'.$QuesID;
			print "<input type=hidden value=$QuesID name=$QUESSEQ>\n";


			$PistrTAGSTR=$Questext;
			COV_TAGSTR();
			$TQuestext=$PistrTAGSTR;
			$PistrTAGSTR=$Seltext;
			COV_TAGSTR();
			$TSeltext=$PistrTAGSTR;


			print "<font size=\"3\"><b>$TQuestext</b></font><br>\n";


			print "<br>\n";
			print "<br>\n";


			print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";



			#選択肢
			$SELSEQ = 'SEQS'.$QuesID;

			print "                            <tr> \n";
			#print "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
			print "                              <td ><font size=\"2\"> \n";
			print "                                <input type=radio name =$SELSEQ value =$SelID \n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#FFFFFF;border:1 solid #9966FF;\"\n";
			#print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			#print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#print " onMouseOver=\"this.focus()\" \n";
			print "> \n";
			print "</font>\n";
			print "<font size=\"3\">$TSeltext</font></td>\n";
			print "                            </tr>\n";

			$OldQuesID = $QuesID;
			while($ref = $sth->fetchrow_hashref()) {
		        	$MonsyuID = $ref->{'MONSYUID'};
		        	$MakmembID = $ref->{'MAKMEMBID'};
		        	$QuesID = $ref->{'QUESID'};
		        	$Questext = $ref->{'QUESTEXT'};
		        	$SelID = $ref->{'SELID'};
		        	$Seltext = $ref->{'SELTEXT'};

				$PistrTAGSTR=$Questext;
				COV_TAGSTR();
				$TQuestext=$PistrTAGSTR;


				$PistrTAGSTR=$Seltext;
				COV_TAGSTR();
				$TSeltext=$PistrTAGSTR;


				if ($OldQuesID eq $QuesID){
				#同じ問題番号のとき


					if (length($Seltext) eq 0){
					}else{

						print "                            <tr> \n";
						#print "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
						print "                              <td ><font size=\"2\"> \n";
						print "                                <input type=radio name =$SELSEQ value =$SelID \n";
						print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#FFFFFF;border:1 solid #9966FF;\"\n";
						#print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
						#print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
						#print " onMouseOver=\"this.focus()\" \n";
						print "> \n";
						print "</font>\n";
						print "<font size=\"3\">$TSeltext</font></td>\n";
						print "                            </tr>\n";
					}


				}else{
				#新しい問題番号が出現した



					print "                          </table>\n";

					print "<font size=\"4\"><b>◆問題</b></font><br>\n";

					$QUESSEQ = 'SEQQ'.$QuesID;
					print "<input type=hidden value=$QuesID name=$QUESSEQ>\n";

					print "<font size=\"3\"><b>$TQuestext</b></font><br>\n";

					print "                          <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";

					#選択肢
					$SELSEQ = 'SEQS'.$QuesID;


					print "                            <tr> \n";
					#print "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
					print "                              <td ><font size=\"2\"> \n";
					print "                                <input type=radio name =$SELSEQ value =$SelID>\n";
					print "                                </font>\n";
					print "                              <font size=\"3\">$TSeltext</font></td>\n";
					print "                            </tr>\n";


					$OldQuesID = $QuesID;
			
				}


			}
		}

	}

	print "                          </table>\n";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	
	if ($MembID eq ''){
		print "<font size=\"2\">GPをプレゼントするので、回答するには、VCONに参加してね。スピードくじも付いてくるよっ！</font><br>\n";
		print "<font size=\"2\"><a href=\"$PCHOME_10/reg.htm\">参加する</a></font><br>\n";
	}else{
		print "<input type=\"submit\" name=\"submit2\" value=\"解答\" \n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		print ">\n";
	}
	print "<br>\n";
	print "<font size=\"2\">正解はE-mailにてお送りします。</font><br>\n";

	print "</center> \n";

	#フッタ表示
	DSP_FUTTA();
	
	exit;







}
1;


