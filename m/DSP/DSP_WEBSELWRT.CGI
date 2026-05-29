#!/usr/local/bin/perl
##########################################
#  ＷＥＢテスト書き出し  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_WEBSELWRT {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	#$PistrMEMBID = $MembID;		  
	#$PistrNKYYMD = $XNkyymd;		  
	#$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	#CHK_ANMMEMB();




	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6010_MEMBIDALLSTS();
	$sthm=$sth;

	$GestFlg=0;

	if ($intRet eq 0){
	#無視

		$GestFlg=1;

        	$Email = '';
        	$Hname = 'ゲスト';
        	$Pass = '';
        	$Ybnno = '';
        	$Gp = '';
        	$Vp = '';
        	$SexID = '';
        	$Hemail = '';
        	$Birthdaynen = '';
        	$MonthID = '';
        	$DayID = '';
        	$SyokuID = '';
        	$GyosyuID = '';
        	$NensyuID = '';
        	$JyukyoID = '';
        	$AdrkenID = '';
        	$HaiguID = '';
        	$KodomoID = '';
        	$HtmlmailID = '';
        	$OyamembID = '';

	       	$Hkmon = '';
	       	$Hktue = '';
	       	$Hkweb = '';
	       	$Hkthu = '';
	       	$Hkfri = '';
	       	$Hksat = '';
	       	$Hksun = '';

	       	$Imode = '';

	}else{
	#新規追加する

		$ref = $sthm->fetchrow_hashref();
        	$Email = $ref->{'EMAIL'};
        	$Hname = $ref->{'HNAME'};
        	$Pass = $ref->{'PASS'};
        	$Ybnno = $ref->{'YBNNO'};
        	$Gp = $ref->{'GP'};
        	$Vp = $ref->{'VP'};
        	$SexID = $ref->{'SEXID'};
        	$Hemail = $ref->{'HEMAIL'};
        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
        	$MonthID = $ref->{'MONTHID'};
        	$DayID = $ref->{'DAYID'};
        	$SyokuID = $ref->{'SYOKUID'};
        	$GyosyuID = $ref->{'GYOSYUID'};
        	$NensyuID = $ref->{'NENSYUID'};
        	$JyukyoID = $ref->{'JYUKYOID'};
        	$AdrkenID = $ref->{'ADRKENID'};
        	$HaiguID = $ref->{'HAIGUID'};
        	$KodomoID = $ref->{'KODOMOID'};
        	$HtmlmailID = $ref->{'HTMLMAILID'};
        	$OyamembID = $ref->{'OYAMEMBID'};

	       	$Hkmon = $ref->{'HKMON'};
	       	$Hktue = $ref->{'HKTUE'};
	       	$Hkweb = $ref->{'HKWEB'};
	       	$Hkthu = $ref->{'HKTHU'};
	       	$Hkfri = $ref->{'HKFRI'};
	       	$Hksat = $ref->{'HKSAT'};
	       	$Hksun = $ref->{'HKSUN'};

	       	$Imode = $ref->{'IMODE'};

	}



	$SMDATA=$ActionCD;

	$Hantei = substr($SMDATA,0,4);


	#問題集ＩＤを取り出す。
	$MonsyuID = substr($SMDATA,4,18);
	$MakmembID = substr($SMDATA,22,10);
	$Maxrec = substr($SMDATA,32,16);

	#問題集の情報を取得します。
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_2020_MONSYUIDMAKMEMBID();

	if ($intRet eq 0){

		#問題集ＩＤを取り出す。
		$MonsyuID = substr($SMDATA,4,18);
		$MakmembID = substr($SMDATA,22,8);
		$Maxrec = substr($SMDATA,30,16);

		#問題集の情報を取得します。
		$PistrMONSYUID=$MonsyuID;
		$PistrMAKMEMBID=$MakmembID;
		SQL_CHK_2020_MONSYUIDMAKMEMBID();
	}

	if ($intRet eq 0){
		$InputErrMsg1 = "該当するＷＥＢテストは登録されておりません。";
		#$InputErrMsg2 = "システムエラーが発生しました。";
		#$InputErrMsg3 = "管理者にも警告を発行しました。";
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

			#$PiSbtID = $SbtID;
			#GET_SBTIDMSG();
			#$Sbtnam = $PiSbtname;

		}
	}

	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "var subCheckFlg = false;\n";
	print "function doAc(obj)\n";
	print "{\n";
	print "	document.Form.Action = obj;\n";
	print "}\n";
	print "function subCheck(obj)\n";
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


	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Monsyunam;
	COV_TAGSTR();
	$TMonsyunam=$PistrTAGSTR;



	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	print "<br>\n";

	print "<FORM ACTION=$PCCGINAME_00 METHOD=POST NAME=Form onSubmit=\"return subCheck()\" >\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC value=\"DSP_WEBSELANS\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden NAME=MONSYUID  value=$MonsyuID >\n";
	print "<INPUT TYPE=hidden NAME=MAKMEMBID  value=$MakmembID >\n";
	print "<INPUT TYPE=hidden NAME=MAXREC  value=$Maxrec >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



	print "以下の選択問題をとかれましたら、「送信する」ボタンを押してください。<br>\n";
	print "<font size=2 color=#FF0000>※ツクル君のスピードくじは現在つきません。</font><br>\n";

	print "<table  border=1 bgcolor=#FFFFFF bordercolor=#FF6600  >\n";
	#print "<tr><td colspan=2>\n";
	#print "<font size=2 color =#000000>\n";
	#print "この問題の解説\n";
	#print "</font>\n";
	#print "</td></tr>\n";
	print "<tr><td bgcolor=#9966FF >\n";
	print "<font size=2 color=#FFFFFF>\n";
	print "問題名\n";
	print "</font>\n";
	print "</td><td>\n";
	print "<font size=2 color=#9966FF>\n";
	print "$TMonsyunam\n";
	print "</font>\n";
	print "</td></tr>\n";
	print "<tr><td bgcolor=#9966FF >\n";
	print "<font size=2 color=#FFFFFF>\n";
	print "問題数\n";
	print "</font>\n";
	print "</td><td>\n";
	print "<font size=2 color=#9966FF>\n";
	print "$Maxrec 問\n";
	print "</font>\n";
	print "</td></tr>\n";
	print "<tr><td bgcolor=#9966FF >\n";
	print "<font size=2 color=#FFFFFF>\n";
	print "満点\n";
	print "</font>\n";
	print "</td><td>\n";
	print "<font size=2 color=#9966FF>\n";
	print "$Allpoint \n";
	print "</font>\n";
	print "</td></tr>\n";
	print "<tr><td bgcolor=#9966FF >\n";
	print "<font size=2 color=#FFFFFF>\n";
	print "合格点数\n";
	print "</font>\n";
	print "</td><td>\n";
	print "<font size=2 color=#9966FF>\n";
	print "$Gokakupoint \n";
	print "</font>\n";
	print "</td></tr>\n";

	print "</table >\n";

	
	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_2080_MONSYUIDMAKMEMBID();

	print "<br>\n";
	print "<br>\n";

	if ($intRet eq 0){
		print "該当するＷＥＢテストは登録されておりません。 <br>\n";
	}
	else {

		while($ref = $sth->fetchrow_hashref()) {
	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$QuesID = $ref->{'QUESID'};
	        	$Questext = $ref->{'QUESTEXT'};
	        	$SelID = $ref->{'SELID'};
	        	$Seltext = $ref->{'SELTEXT'};

			print "<table border=0 bgcolor=#FFFFFF bordercolor=#9966FF  >\n";
			print "<tr  align=left ><td>\n";



			print "<font size=4 color=#000000>\n";
			print "問題　：$QuesID\n";
			print "</font >\n";
			print "<br >\n";
			$QUESSEQ = 'SEQQ'.$QuesID;
			print "<input type=hidden value=$QuesID name=$QUESSEQ>\n";
			print "<font size=2 color=#000000>\n";
			print "<b>\n";
			print "  $Questext\n";
			print "</b>\n";
			print "</font >\n";
			print "<br >\n";
			#選択肢
			$SELSEQ = 'SEQS'.$QuesID;
			print "<select name =$SELSEQ  >\n";
			print "<option value = $SelID  >$Seltext\n";

			$OldQuesID = $QuesID;
			while($ref = $sth->fetchrow_hashref()) {
		        	$MonsyuID = $ref->{'MONSYUID'};
		        	$MakmembID = $ref->{'MAKMEMBID'};
		        	$QuesID = $ref->{'QUESID'};
		        	$Questext = $ref->{'QUESTEXT'};
		        	$SelID = $ref->{'SELID'};
		        	$Seltext = $ref->{'SELTEXT'};

				if ($OldQuesID eq $QuesID){
				#同じ問題番号のとき

					print "<option value = $SelID  >$Seltext\n";
				}else{
				#新しい問題番号が出現した


					print "</select>\n";
					print "<hr size=10 color=FFFFFF>\n";

					print "<font size=4 color=#000000>\n";
					print "問題　：$QuesID\n";
					print "</font >\n";
					print "<br >\n";
					$QUESSEQ = 'SEQQ'.$QuesID;
					print "<input type=hidden value=$QuesID name=$QUESSEQ>\n";
					print "<font size=2 color=#000000>\n";
					print "<b>\n";
					print "  $Questext\n";
					print "</b>\n";
					print "</font >\n";
					print "<br >\n";
					#選択肢
					$SELSEQ = 'SEQS'.$QuesID;
					print "<select name =$SELSEQ  >\n";
					print "<option value = $SelID  selected>$Seltext\n";

					$OldQuesID = $QuesID;
			
				}


			}

			print "</select>\n";
			print "<br>\n";
			print "</td></tr>\n";
			print "</table >\n";
			print "<br>\n";
			#print "<hr>\n";
			print "テストが完了したら、送信ボタンで送信してください。\n";
			print "<br>\n";


		}


	}


	print "<center>\n";


	if ($GestFlg eq 0){
		print "<INPUT TYPE=\"submit\" NAME=AEnd VALUE=\"送信する\" >\n";
	}else{

		print "<font size=5 color=#FF0000>";
		print "回答するには、バーチャルコネクションのユーザー登録が必要です。<br>";
		print "登録されたメールアドレス先に、<br>解答情報が配信されるようになっています。<br>";
		print "<br>";
		print "</font>";

	}

	print "</center>\n";

	#print "</FORM>\n";

	print "<center>\n";
	print "<br>\n";
	print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

	#フッタ表示
	DSP_FUTTA();
	
	exit;






}
1;
