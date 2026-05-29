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
sub MAIL_ISDMEMBTRKCMP {


	$recipient = $Email;
	#$Head = "VirtualConnection（バーチャルコネクション）に登録ありがとうございます。";
	$Head = "【VCON】懸賞 ご応募ありが！";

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
	#print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";

	if (length($Retmail) eq 0){
		print MAIL "Return-Path: $PCEMAIL_R110\n";
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (length($Errmail) eq 0){
		print MAIL "Errors-To: $PCEMAIL_R110\n";
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}


	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n\n";

	$Mailbody = "\n";
	$Mailbody .= "\n";
	$Mailbody .= "$Email 様\n";
	$Mailbody .= "ご応募ありがとう！お見事！\n";
	$Mailbody .= "さらに！ビンゴゲームなどで賞品が狙い取り！\n";
	$Mailbody .= "いますぐ、mailto:mri\@anetm.com?subject=VCON&body=oubo ここからご応募ください！（完全無料）\n";
	$Mailbody .= "\n";
	$Mailbody .= "・さらにさらに！\n";
	$Mailbody .= "mailto:rri\@anetm.com?subject=bingo&body=oubo ここでもビンゴゲームで当たり放題！\n";
	$Mailbody .= "お見逃し泣く！（完全無料）ここからもご応募ください！\n";


	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;


