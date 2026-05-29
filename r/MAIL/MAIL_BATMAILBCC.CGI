#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  メールマガジンユーザー追加のお知らせ  1999.12.08
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub MAIL_BATMAILBCC {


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

	open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";


	print MAIL "From: $Mailfrom\n";
	print MAIL "To: $MEmail\n";
	print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";


	if (sub_p16strlength($Retmail) eq 0){
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (sub_p16strlength($Errmail) eq 0){
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}

	if (sub_p16strlength($Repmail) eq 0){
	}else{
		print MAIL "Reply-To: $Repmail\n";
	}



	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n";

	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。

	##メール記録用
	$ISN_EMMAILOGMailbody=$Mailbody;

	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";

	close(MAIL);

}
1;
