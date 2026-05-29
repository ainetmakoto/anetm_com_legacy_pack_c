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
sub DSP_SPDMAILHASSINOK {


	 $| = 1;


	require "$PCMOJPATH/MAIL/MAIL_MAILHASSIN.CGI";
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>アイネットマコトのスピードくじメール一斉発信完了</title>\n";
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
		$TLength=sub_p16strlength($Mailemailhname);
		$SLength=sub_p16strlength($SStr);

		##print "$TLength,$Spoint<br>\n";
		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;


		if ($SStr2 eq "<MAKORIN_KAIGYO>"){
			$FFlg=1;

			$MHname=$MEmail;

			$AddMailmgzCnt++;

			##さらに、ユーザー登録されていなければ
			$PistrEMAIL=$MEmail;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 1){

				$ref = $sth->fetchrow_hashref();

		        	$MembID = $ref->{'MEMBID'};
		        	$Email = $ref->{'EMAIL'};
			        $Hname = $ref->{'HNAME'};


				$Mailbody ='';
				$Mailbody .= "\n";
				$Mailbody .= "$Hname 様\n";
				$Mailbody .= "\n";
				$Mailbody .= "$Mailnaiyo\n";
				$Mailbody .= "\n";

				$taihisec=$sec;
				$Kujicnt=0;
				$SpointMMMM=$Spoint;
				while(1) {

					$sec++;

					$Kujicnt++;
					if ($Kujicnt > $Maxseq24){
						last;
					}

					#ヘッダ広告
					$Vtext='';
					#フッタ広告
					$Vtext2='';

					##スピードくじ
					$Dsp_Cmrondom2_Basyo=4;
					#広告をランダムにゲット
					DSP_CMRNDOM();

					$Vtextcm1=$Vtext;
					$Vtextcm2=$Vtext2;

					$Mailbody .= "\n";
					$Mailbody .= "$Vtextcm1\n";


				}


				$Spoint=$SpointMMMM;
				$sec=$taihisec;

				##$Mailtitle="【VCON】ツクル君のカルトクイズ（結果） $Monsyunam ";


				##$Mailbody .= "$Spdcm\n";

				$Mailfrom=$Mailfrom;
				$MEmail=$Email;
				MAIL_BATMAIL();

				##メールの記録
				$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
				$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
				$ISN_EMMAILOGEmmelmagseq=0;
				$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
				ISN_EMMAILOG();


				print "$MEmail<br>\n";

			}else{

				print "$MEmail は、存在しませんでした。<br>\n";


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
	print "            <p align=\"center\"><b><font size=\"7\">スピードくじメール一斉発信が完了</font></b></p>\n";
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

