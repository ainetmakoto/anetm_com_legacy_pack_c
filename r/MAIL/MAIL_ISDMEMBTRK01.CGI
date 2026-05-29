#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  ユーザー追加のお知らせ  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub MAIL_ISDMEMBTRK01 {

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
#	#広告をランダムにゲット
#	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
#	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
#	DSP_CMRNDOM();

	$recipient = $Email;
	#$Head = "VirtualConnection（バーチャルコネクション）に登録ありがとうございます。";
	$Head = "七福神から遊戯受付完了";

#	use MIME::Base64;
#	$mimed = encode_base64($Head);
#
#	&jcode'convert(*Head, "jis");
#
#	chomp $mimed;
#	$Head = "=?ISO-2022-JP?B?".$mimed."?=";


	$Head = COV_ENCSUBJECT($Head);

	open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";

	print MAIL "From: $PCEMAIL_R110\n";
	print MAIL "To: $Email\n";
#	print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";

	if (sub_p16strlength($Retmail) eq 0){
		print MAIL "Return-Path: $PCEMAIL_R110\n";
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (sub_p16strlength($Errmail) eq 0){
		print MAIL "Errors-To: $PCEMAIL_R110\n";
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}


	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n\n";

	$Mailbody = "\n";
	$Mailbody .= "次のURLをブックマークしてねっ！\n";
	##$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=ML&EMAIL=$Email&PASS=$Pass&z=no\n";
	$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=ML&as=$MembID&PASS=$Pass&z=no\n";
	$Mailbody .= "七福神のメールでビンゴ！\n";
	$Mailbody .= "$PCSSL_20/i/\n";

	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;


