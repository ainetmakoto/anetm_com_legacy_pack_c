#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ER {

##	DSP_IMODECHK();

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。

	$OderID=substr($OyamembID,2,24);

	$PistrODERID = $OderID;
	SQL_CHK_IM6019_ODERID();
	if ($intRet eq 0){
	}else{

		##さらに、変更前のメールアドレスであるかどうかを検証します
		$ref = $sth->fetchrow_hashref();
	       	$OldEmail = $ref->{'OLDEMAIL'};
	       	$NewEmail = $ref->{'NEWEMAIL'};
	       	$Mosts = $ref->{'MOSTS'};
	       	$MembID = $ref->{'MEMBID'};


	}




	$PistrMEMBID = $MembID;
	SQL_CHK_6010_MEMBID();
	if ($intRet eq 0){
	}else{
	##たしかに存在した

	##さらに、変更前のメールアドレスであるかどうかを検証します
		$ref = $sth->fetchrow_hashref();
        	$NowEmail = $ref->{'EMAIL'};


		if ($OldEmail eq $NowEmail){
		##一致して初めて、メールアドレスの変更権限を得ることが出来ます

			##では、メールアドレスの変更を実施します
			$PistrEMAIL=$NewEmail;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
		        ##初めて利用するとき

		        	$Email = $NewEmail;
		        	$MEmail = $NewEmail;

				$PistrMEMBID=$MembID;
				SQL_UPD_6010_MEMBEMAIL();


#				##同時にマイページメールを返します
#				require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
#
#				$Mailbody = "メールアドレスが変わったのでマイページをお届けします！\n";
#				$Mailbody .= "★VCON $PCSSL_20/t.cgi?SC=IL&em=$Email&ps=$Pass \n";
#				$Mailbody .= "\n";
#				$Mailbody .= "上記をブックマークしてねっ\n";
#				$Mailbody .= "★あいなび！ $PCSSL_20/i/ \n";
#				###$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
#
#	
#				$Mailtitle = "あいなび！ マイページ";
#				$Mailfrom='tinfo@anetm.com';
#				$MEmail=$Email;
#				$Retmail='emailerr@anetm.com';
#				$Errmail='emailerr@anetm.com';
#
#				##送信者へメールを送り届けます。
#				MAIL_BATMAIL();


		        }


		}



	}




	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<head>\n";
	print "<title>変更登録</title>\n";
	print "</head>\n";
	print "<body>\n";


	print "<center>\n";
	print "変更前携帯メールアドレス<br>$OldEmail<br>\n";
	print "変更後携帯メールアドレス<br>$Email<br>\n";
	print "</center>\n";

	##print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_TIMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ユーザールームに戻る</a><br>\n";

	print "<a href=\"$PCSSL_20/i/\" >Topへ戻る</a><br>\n";
	print "<hr>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

