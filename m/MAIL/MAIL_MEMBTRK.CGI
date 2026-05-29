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
sub MAIL_MEMBTRK {

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
	DSP_CMRNDOM();

	$recipient = $Email;
	#$Head = "VirtualConnection（バーチャルコネクション）に登録ありがとうございます。";
	$Head = "VirtualConnection（VCON）に登録ありがとうございます。";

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
	$Mailbody .= "  $Hname 様\n";
	$Mailbody .= "\n";
	$Mailbody .= "VirtualConnection（バーチャルコネクション）へ\n";
	$Mailbody .= "ユーザー登録ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "登録が完了いたしました。\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "◆以下の情報で登録させて頂きました。\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "\n";
	#$Mailbody .= "  郵便番号: $Ybnno\n";
	$Mailbody .= "  都道府県: $Adrkennam\n";
	$Mailbody .= "  職業: $Syokunam\n";
	$Mailbody .= "  生年月日: $Birthdaynen 年 $Monthnam 月 $Daynam 日\n";
	$Mailbody .= "  性別: $Sexnam\n";
	$Mailbody .= "  ハンドルネーム: $Hname\n";
	$Mailbody .= "  e-mail: $Email\n";
	$Mailbody .= "  パスワード: $Pass\n";
	$Mailbody .= "\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "登録頂いた方には、専用のユーザールームをご用意しております。\n";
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

	$Mailbody .= "\n";
	$Mailbody .= "　◆VirtualConnection（VCON）サービス\n";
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


