#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  テキスト形式メール配信  1999.12.08
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub MAIL_BATMAIL {


	if (index($MEmail, 'freeuser@anetm.com')>0){
	##ゲストで参加中は、メール送信しません。
		return;
	}	


	$recipient = $MEmail;
	$Head = "$Mailtitle";
	##メール記録用
	$ISN_EMMAILOGEmsubject=$Head;

#	use MIME::Base64;
#	$mimed = encode_base64($Head);
#
#	&jcode'convert(*Head, "jis");
#
#	chomp $mimed;
#	$Head = "=?ISO-2022-JP?B?".$mimed."?=";

	$Head = COV_ENCSUBJECT($Head);
	$Mailfrom = COV_ENCSUBJECT($Mailfrom);

	if (sub_p16strlength($Retmail) eq 0){
		open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";
	}else{
	#Fromエンベローブの書き換え

		open MAIL , "| $sendmail -t -f$Retmail " or die "メール送信処理失敗\n";
	}

	print MAIL "From: $Mailfrom\n";
	print MAIL "To: $MEmail\n";
	#####print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";


	if (sub_p16strlength($Retmail) eq 0){
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (sub_p16strlength($Errmail) eq 0){
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n\n";

	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。

	##メール記録用
	$ISN_EMMAILOGMailbody=$Mailbody;

	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";

	close(MAIL);

}
1;
