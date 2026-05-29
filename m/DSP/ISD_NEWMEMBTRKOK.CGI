#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_NEWMEMBTRKOK {

	DSP_IMODECHK();

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $SexID;
	COV_TRIMSTR();
	$SexID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;


	if (length($SyokuID) eq 0 ) {
		$InputErrMsg1 = "職業を選択入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($Birthdaynen) eq 0 ) {
		$InputErrMsg1 = "生年月日（西暦）を入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($Birthdaynen) eq 4 ) {
	}else{
		$InputErrMsg1 = "生年月日（西暦）を４桁で入力してください。";
		ISD_INPUTERRMSG();
	}
	if ( $Birthdaynen =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "生年月日（西暦）を半角数字で入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($MonthID) eq 0 ) {
		$InputErrMsg1 = "生年月日（月）を選択入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($DayID) eq 0 ) {
		$InputErrMsg1 = "生年月日（日）を選択入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($SexID) eq 0 ) {
		$InputErrMsg1 = "性別を選択入力してください。";
		ISD_INPUTERRMSG();
	}



#	if (length($Maxseq24) eq 0 ) {
#		$InputErrMsg1 = "携帯メールアドレスを入力してください。";
#		ISD_INPUTERRMSG();
#	}


	if (length($Email) eq 0 ) {
		$InputErrMsg1 = "携帯メールアドレスを入力してください。";
		ISD_INPUTERRMSG();
	}

#	$Email=$Email.$Maxseq24;

	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "携帯メールアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "携帯メールアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}else{
	}


	if (length($Hname) eq 0 ) {
		$InputErrMsg1 = "ハンドル名を入力してください。";
		ISD_INPUTERRMSG();
	}



	if (length($Pass) eq 0 ) {
		$InputErrMsg1 = "パスワードを入力してください。";
		ISD_INPUTERRMSG();
	}








	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;

	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$Hname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$Pass=$PistrSINGQSTR;





	#ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$Email;
	SQL_CHK_6000_EMAIL();
	if ($intRet eq 0){
	#新規追加する
	
	}else{
	#メールアドレスがすでにある

		if ($intRet > 1){
		#２件以上の場合、変更できなくします。

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			ISD_INPUTERRMSG();
		}else{
			#１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			#変更できなくします。
			while($ref = $sth->fetchrow_hashref()) {
		        	$SMembID = $ref->{'MEMBID'};
				if ($SMembID eq $MembID ) {

				}else{

					$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
					$InputErrMsg2 = "重複の登録はできません。";
					ISD_INPUTERRMSG();
				}
			}

			#print "	<INPUT TYPE=hidden NAME=RET1 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}

	#ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$Email;
	SQL_CHK_6010_EMAIL();
	if ($intRet eq 0){
	#新規追加する
	
	}else{
	#メールアドレスがすでにある

		if ($intRet > 1){
		#２件以上の場合、変更できなくします。

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			ISD_INPUTERRMSG();
		}else{
			#１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			#変更できなくします。
			while($ref = $sth->fetchrow_hashref()) {
		        	$SMembID = $ref->{'MEMBID'};
				if ($SMembID eq $MembID ) {

				}else{

					$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
					$InputErrMsg2 = "重複の登録はできません。";
					ISD_INPUTERRMSG();
				}
			}

			#print "	<INPUT TYPE=hidden NAME=RET2 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}






	$SyID=$PCSYID_99;

	$MembID=$PCSYSTEMUSER_99;

	$PistrTRIMSTR = $OyamembID;
	COV_TRIMSTR();
	$OyamembID=$PistrTRIMSTR;

	if (length($OyamembID) eq 0){

		$OyamembID=$PCSYSTEMUSER_99;
	}else{


	#本登録のみ検索

		#検索の実行
		$PistrMEMBID = $OyamembID;
		SQL_CHK_6010_MEMBID();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし

			$OyamembID=$PCSYSTEMUSER_99;
		}else{
		#ユーザー該当あり

			$SyID=$PCSYID_10;


		}

	}





	#Ｉモードのみで利用のスイッチをＯＮ
	$Imode=$PCKANKYO_10;

	#デフォルトでは、未設定
	$AdrkenID=$PCOPTTYPE_100;
#	$GyosyuID=$PCOPTTYPE_100;
#	$NensyuID=$PCOPTTYPE_100;
#	$JyukyoID=$PCOPTTYPE_100;
#	$HtmlmailID=$PCOPTTYPE_100;
#	$SyokuID=$PCOPTTYPE_100;

	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_KMEMBDATAINS.CGI";
	CHK_KMEMBDATAINS();

###MAKOTOMAX







#############本登録をします。

	require "$PCMOJPATH/DSP/ISDNEWMB.CGI";
	ISDNEWMB();

#############本登録をします。

#VCON NEWSのメールマガジンは必須。


	$MgzID=$PCMGZID_04;
	SQL_INS_6017_MEMBID();




	SQL_UPD_6010_IMODE();



	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";


	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>Thank you!登録が終了いたしました。</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "\n";
	print "<body >\n";
	print "確認メールを（$Email）宛てに送信いたしました。<br />\n";
	print "※バーチャルコネクションの登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。<br />\n";
	print "お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）\n";
	print "<br />\n";
	print " <center>アイネットマコト<br />\n";
	print " </center>\n";
	print "</body>\n";
	print "</html>\n";




exit;

}
1;

