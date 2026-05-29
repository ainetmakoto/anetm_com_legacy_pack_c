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
sub DSP_MGZMAILHASSINOK {


	 $| = 1;


	require "$PCMOJPATH/MAIL/MAIL_MAILHASSIN.CGI";

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>アイネットマコトのマガジン代理登録メール一斉発信完了</title>\n";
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
	print "            <div align=\"center\"> </div>\n";
	print "            <p>　</p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "$Mailtitle: $Mailfrom:  <br>\n";
	print "$MEmail,$MHname<br>\n";

	#メール配信するアドレスを取得する
	$Kseq=0;
	$Spoint=0;

	$PistrDQKSTR=$Mailemailhname;
	COV_DQKSTR();
	$Mailemailhname=$PistrDQKSTR;

	$TLength=sub_p16strlength($Mailemailhname);

	$FFlg=1;
	$EFlg=0;
	#1:メールアドレス

	$AddMailmgz=0;
	$AddMailmgzCnt=0;

	while(1) {
		$Kseq++;
		$SStr=substr($Mailemailhname,$Spoint,1);
		$SStr2=substr($Mailemailhname,$Spoint,16);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>"){
			$FFlg=1;

			$MHname=$MEmail;

			$AddMailmgzCnt++;

			#該当しなければ
			$PistrEMAIL=$MEmail;
			$PistrMGZID=$MgzID;
			SQL_CHK_6037_EMAILMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし

				##さらに、ユーザー登録されていなければ
				$PistrEMAIL=$MEmail;
				SQL_CHK_6010_EMAIL();
				if ($intRet eq 0){

					#メールを配信する
					MAIL_MAILHASSIN();

					$Email=$MEmail;

					SQL_INS_6037_EMAIL();

					print "$MEmail フリーで購読追加<br>\n";
					$AddMailmgz++;
				}else{

					$ref = $sth->fetchrow_hashref();
		        		$MembID = $ref->{'MEMBID'};
					SQL_INS_6017_MEMBID();

					print "$MEmail ユーザーで購読追加<br>\n";
					#print "$MEmail は、ユーザー追加済みでした。<br>\n";
				}

			}else{
				print "$MEmail は、追加済みでした。<br>\n";
			}


			$MEmail="";
			$MHname="";
			$EFlg=1;
			$Spoint=$Spoint+15;

		}

		if ($EFlg eq 0){

			if ($FFlg eq 1){
			#メールアドレスの生成

				$MEmail=$MEmail.$SStr;
			}	


		}
		$EFlg=0;	
	
	}	
	

	print "            <p align=\"center\">$AddMailmgzCnt 件中 $AddMailmgz 件新規に追加しました。</p>\n";
	print "            <p align=\"center\"><b><font size=\"7\">メール一斉発信が完了</font></b></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <div align=\"center\"></div>\n";
#	print "            <p align=\"center\">｜<a href=\"http://megajapan.com/m/mailcom/\">HOME</a>｜</p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved アイネットマコト</b></font></p>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

