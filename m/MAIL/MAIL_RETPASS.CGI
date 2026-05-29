#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  パスワード通知  1999.12.08
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub MAIL_RETPASS {

	
	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
#	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
#	DSP_CMRNDOM();

	$recipient = $Email;
	#$Head = "VirtualConnection（バーチャルコネクション）に登録ありがとうございます。";
	$Head = "VirtualConnection（VCON）ユーザー情報のご確認です。";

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
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n";
	$Mailbody .= "\n";
	$Mailbody .= "  $Hname様　ご利用ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "お客様のログインサポートとしまして、\n";
	$Mailbody .= "パスワードの再度ご確認のメールを\n";
	$Mailbody .= "配信させて頂いきました。\n";
	$Mailbody .= "※この情報は、$Email 宛てのみ配信されています。\n";
	$Mailbody .= "\n";
	$Mailbody .= "     ｅ－ｍａｉｌ： $Email \n";
	$Mailbody .= "     パスワード　： $Pass \n";
	$Mailbody .= "     ハンドル名　： $Hname \n";
	$Mailbody .= "\n";
	$Mailbody .= "     で登録されております。\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "（ログインの際、メールアドレス及びパスワードをご入力ください。）\n";
	$Mailbody .= "\n";
	$Mailbody .= "ユーザールーム入り口→ $PCHOME_10/\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "メールアドレス：$Email\n";
	$Mailbody .= "パスワード：$Pass\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "※上記メールアドレス・パスワードは必ず別途お控えください。\n";
	$Mailbody .= "---------------------------------------------------------------\n";
	$Mailbody .= "ツクル君の育てゲーム\n";
	$Mailbody .= "ツクル君の育てゲーム３\n";
	$Mailbody .= "ツクル君のかけっこ！\n";
	$Mailbody .= "ツクル君のメールでビンゴ！\n";
	$Mailbody .= "ツクル君のめくりっこ２！\n";
	$Mailbody .= "ツクル君のピース名鑑\n";
	$Mailbody .= "ツクル君のカルトクイズ\n";
	$Mailbody .= "ツクル君のスピードくじ\n";
	#$Mailbody .= "ネットコネクション\n";
	#$Mailbody .= "メールマガジン\n";
	$Mailbody .= "ツクル君の独り言\n";
	$Mailbody .= "\n";

	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "\n";
	$Mailbody .= "宜しくお願い致します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "$Vtext\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "　◆VirtualConnection（バーチャルコネクション）\n";
	$Mailbody .= "     E-mail: mailto:$PCEMAIL_R110\n";
	$Mailbody .= "\n";
	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;

