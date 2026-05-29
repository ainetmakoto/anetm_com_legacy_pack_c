#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ISDER {


##メールアドレス変更

	$MembID=substr($MailSubject,3,10);
	$XNkyymd=substr($MailSubject,13,8);
	$XNkytim=substr($MailSubject,21,2).':'.substr($MailSubject,23,2).':'.substr($MailSubject,25,2);
	$Emaillen=substr($MailSubject,0,3);

	$PistrMEMBID = $MembID;
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	SQL_CHK_6010_MEMBIDNKYYMDNKYTIM();
	if ($intRet eq 0){

	}else{
	##たしかに存在した
	##さらに、変更前のメールアドレスであるかどうかを検証します
		$ref = $sth->fetchrow_hashref();

        	$OldEmail = $ref->{'EMAIL'};

		$EmaillenMAE=$Emaillen-100;
		$EmailLenMMM=sub_p16strlength($OldEmail);


		if ($EmaillenMAE eq $EmailLenMMM){
		##一致して初めて、メールアドレスの変更権限を得ることが出来ます

			##では、メールアドレスの変更を実施します
			$PistrEMAIL=$MailFromS;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
		        ##初めて利用するとき


				#初期値の設定
				$Mosts = 0;
				$OderID = $year.$mon.$mday.$hour.$min.$sec.$MembID;
		
				$Oldemail=$OldEmail;
				$Newemail=$MailFromS;
				SQL_INS_IM6019_ODERID();


				$Mailbody = "メールアドレスの変更を行います。\n";
				$Mailbody .= "こちらより、お手続きをお願い致します。\n";
				$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=ER&o=$sec$OderID&key=$hour$mday\n";
				$Mailbody .= "\n";

				$Mailbody .= "★七福神 $PCSSL_20/i/ \n";

				$Mailfrom=$PCEMAIL_R110;
				$MEmail=$Newemail;
				$Mailtitle='EB メールアドレスの変更';
				##送信者へメールを送り届けます。
				require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
				MAIL_BATMAIL();



		        }else{
			##すでに登録されているアドレスです

			}


		}



	}


}
1;

