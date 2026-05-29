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
sub ISDW {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();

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
		ISD_INPUTERRMSG();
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

	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>クイズ</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body>\n";


	print "<form action=\"$PCCGINAME_00\" method=\"post\" name=\"Form\" >\n";
	print "<input type=\"hidden\" name=\"Action\" value=\"AOUT\" />\n";
	print "<input type=\"hidden\" name=\"SC\" value=\"ISDWA\" />\n";
	print "<input type=\"hidden\" value=\"$MembID\"  name=\"MEMBID\" />\n";
	print "<input type=\"hidden\" value=\"$XNkyymd\"  name=\"NYMD\" />\n";
	print "<input type=\"hidden\" value=\"$XNkytim\"  name=\"NTIM\" />\n";
	print "<input type=\"hidden\" name=\"EMAIL\"  value=\"$Email\" />\n";
	print "<input type=\"hidden\" name=\"HNAME\"  value=\"$Hname\" />\n";
	print "<input type=\"hidden\" name=\"MONSYUID\"  value=\"$MonsyuID\" />\n";
	print "<input type=\"hidden\" name=\"MAKMEMBID\"  value=\"$MakmembID\" />\n";
	print "<input type=\"hidden\" name=\"MAXREC\"  value=\"$Maxrec\" />\n";
	print "<input type=\"hidden\" name=\"SECID\" value=\"$SecID\" />\n";
	print "<input type=\"hidden\" value=\"$sec$hour$mon$min$mday$year$Ipnam\"  name=\"z\" />\n";


	print "<font size=\"2\">◆問題</font><br />\n";




	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_8080_MONSYUIDMAKMEMBID();

	print "<br />\n";
	#print "<br />\n";

	if ($intRet eq 0){
		print "該当するテストは登録されておりません。 <br />\n";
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
			print "<input type=\"hidden\" value=\"$QuesID\" name=\"$QUESSEQ\" />\n";


			$PistrTAGSTR=$Questext;
			COV_TAGSTR();
			$TQuestext=$PistrTAGSTR;
			$PistrTAGSTR=$Seltext;
			COV_TAGSTR();
			$TSeltext=$PistrTAGSTR;


			print "<font size=\"2\">$TQuestext</font><br />\n";







			#選択肢
			$SELSEQ = 'SEQS'.$QuesID;

			print "<input type=\"radio\" name=\"$SELSEQ\" value=\"$SelID\" />\n";
			print "<font size=\"2\">$TSeltext</font><br />\n";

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

						print "<input type=\"radio\" name=\"$SELSEQ\" value=\"$SelID\" />\n";
						print "<font size=\"2\">$TSeltext</font><br />\n";
					}


				}else{
				#新しい問題番号が出現した



					print "<hr />\n";

					print "<font size=\"2\">◆問題</font><br />\n";

					$QUESSEQ = 'SEQQ'.$QuesID;
					print "<input type=\"hidden\" value=\"$QuesID\" name=\"$QUESSEQ\" />\n";

					print "<font size=\"2\">$TQuestext</font><br />\n";


					#選択肢
					$SELSEQ = 'SEQS'.$QuesID;


					print "<input type=\"radio\" name=\"$SELSEQ\" value=\"$SelID\" />\n";
					print "<font size=\"2\">$TSeltext</font><br />\n";


					$OldQuesID = $QuesID;
			
				}


			}
		}

	}

	print "<br />\n";

#	print "<font size=\"2\">正解はE-mailにてお送りします。</font><br />\n";
#	
#	if ($MembID eq ''){
#		print "<font size=\"2\">GPをプレゼントするので、回答するには、VCONに参加してね。スピードくじも付いてくるよっ！</font><br />\n";
#		print "<font size=\"2\"><a href=\"$PCHOME_10/reg.htm\">参加する</a></font><br />\n";
#	}else{
		print "<input type=\"submit\" name=\"submit2\" value=\"解答\" />\n";
#	}

	print "<br />\n";
	print "ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝ(ｱｲﾈｯﾄﾏｺﾄ)<br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_ANMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";

	print "</form>\n";


	print "</body>\n";
	print "</html>\n";



}
1;


