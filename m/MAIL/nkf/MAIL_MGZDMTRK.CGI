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
sub MAIL_MGZDMTRK {


	$recipient = $Mfrom;
	$Head = "メールマガジン予\約登録ありがとうございます。";

	use MIME::Base64;
	$mimed = encode_base64($Head);

	&jcode'convert(*Head, "jis");

	chomp $mimed;
	$Head = "=?ISO-2022-JP?B?".$mimed."?=";


	open MAIL , "|$nkfpath -j | $sendmail -t " or die "メール送信処理失敗\n";

	print MAIL "From: $PCEMAIL_R100\n";
	print MAIL "To: $Mfrom\n";
	print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";


	if (length($Retmail) eq 0){
		print MAIL "Return-Path: $PCEMAIL_R100\n";
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (length($Errmail) eq 0){
		print MAIL "Errors-To: $PCEMAIL_R100\n";
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}

	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n";


	$Mailbody = "\n";

	$Mailbody .= "\n";
	$Mailbody .= "  $Melmagnam 発行者 様\n";
	$Mailbody .= "\n";
	$Mailbody .= "メールマガジン予\約  へ\n";
	$Mailbody .= "登録ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "登録が完了いたしました。\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "◆以下の情報で登録させて頂きました。\n";
	$Mailbody .= "------------------------------------------------------------\n";

	$Mailbody .= "\n";
	$Mailbody .= "  件名： $Msubject\n";
	$Mailbody .= "  From： $Mfrom\n";
	$Mailbody .= "\n";
	$Mailbody .= "  配信開始： $Strymd $Strtim から\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "  Ｅメールタイプ： $Mailtypenam\n";
	$Mailbody .= "\n";
	$Mailbody .= "  メールマガジンの内容：\n";
	$Mailbody .= "\n";

	$PistrMGZID=$MgzID;
	$PistrMGZSEQ=$Mgzseq;
	SQL_CHK_6931_MGZIDMGZSEQ();
	while($ref = $sth->fetchrow_hashref()) {

	       	$Melmagx = $ref->{'MELMAGX'};
		$Mailbody .= "$Melmagx\n";

	}


	$Mailbody .= "\n";



	$Mailbody .= "ご不明な点など、ございました場合は、\n";
	$Mailbody .= "ご遠慮なく、おっしゃってください。\n";
	$Mailbody .= "\n";


	$Mailbody .= "\n";
	$Mailbody .= "\n";
	#$Mailbody .= "Requestem　江川\n";
	#$Mailbody .= "\n";
	$Mailbody .= "宜しくお願い致します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	#$Mailbody .= "　◆Requestem（リクエステム）\n";
	#$Mailbody .= "     E-mail: mailto:$PCEMAIL_R100\n";
	$Mailbody .= "\n";
	#&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;


