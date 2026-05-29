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
sub MAIL_MEMBTRK01 {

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
	$Head = "七福神のメールでビンゴ！から遊戯受付完了のご案内です。";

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
	$Mailbody .= "\n";
	$Mailbody .= "  $Email 様\n";
	$Mailbody .= "\n";
	$Mailbody .= "このたびは、七福神のメールでビンゴ！\n";
	$Mailbody .= "のサービスをご利用頂きましてありがとうございます。\n";
	$Mailbody .= "当サービスは、無料ですのでご安心ください。\n";
	$Mailbody .= "\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "◆以下の情報で登録させて頂きました。\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "\n";
	$Mailbody .= "  遊戯者の名前  : $Hname\n";
	$Mailbody .= "  これはランキングに表\示されるハンドル名となります。\n";
	$Mailbody .= "\n";
	$Mailbody .= "  メールアドレス: $Email\n";
	$Mailbody .= "  パスワード    : $Pass\n";
	$Mailbody .= "\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "登録頂いた方には、\n";
	$Mailbody .= "この「 $Gamename 」ゲームの\n";
	$Mailbody .= "のメンテナンスが行える\n";
	$Mailbody .= "専用のユーザールームをご用意しております。\n";
	$Mailbody .= "また、ゲームの追加や、オプションサービスなどの機能\を\n";
	$Mailbody .= "ご用意いたしております。\n";
	$Mailbody .= "\n";
	$Mailbody .= "BPは懸賞に当選するために必要な\n";
	$Mailbody .= "毎月のランキングポイントです。\n";
	$Mailbody .= "さらに属性情報をご登録いただければ、\n";
	$Mailbody .= "永続的に 獲得GPは１０倍アップします。\n";
	$Mailbody .= "\n";
	$Mailbody .= "★スマートフォン、タブレットからお使いの場合は無料のアプリが便利です。\n";
	$Mailbody .= "\n";
	$Mailbody .= "★iPhone/iPad アプリ版のダウンロード先\n";
	$Mailbody .= "http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "★Android アプリ版のダウンロード先\n";
	$Mailbody .= "https://market.android.com/details?id=com.anetm.www.sevenbingo&feature=search_result \n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "★ＰＣからのアクセスの場合は、下記ＵＲＬからお入りください。\n";
	$Mailbody .= "ユーザールーム入り口→ $PCHOME_10/\n";
	$Mailbody .= "ログインの際、メールアドレス及びパスワードをご入力ください。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "メールアドレス：$Email\n";
	$Mailbody .= "パスワード：$Pass\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "※上記メールアドレス・パスワードは必ず別途お控えください。\n";
	$Mailbody .= "---------------------------------------------------------------\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "よろしければ、\n";
	$Mailbody .= "　◆VirtualConnection（VCON）サービス\n";
#	$Mailbody .= "ツクル君の育てゲーム\n";
	$Mailbody .= "ツクル君の育てゲーム３\n";
	$Mailbody .= "ツクル君のかけっこ！\n";
	$Mailbody .= "ツクル君のメールでビンゴ！\n";
	$Mailbody .= "ツクル君のめくりっこ２！\n";
#	$Mailbody .= "ツクル君のピース名鑑\n";
	$Mailbody .= "ツクル君のカルトクイズ\n";
	$Mailbody .= "ツクル君のスピードくじ\n";
#	$Mailbody .= "ツクル君の独り言\n";
	$Mailbody .= "\n";
	$Mailbody .= "も訪れてください。\n";
	$Mailbody .= "それでは、またの機会をお待ちいたしております・・・\n";
	$Mailbody .= "\n";

	$Mailbody .= "$Vtext\n";
	$Mailbody .= "----------------------------------------------------------------------\n";
	$Mailbody .= "七福神のメールでビンゴ！事務局  $PCSSL_20/\n";
	$Mailbody .= "企画・運営：アイネットマコト\n";
	#$Mailbody .= "----------------------------------------------------------------------\n";
	#$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "　◆七福神のメールでビンゴ！\n";
	$Mailbody .= "     E-mail: mailto:$PCEMAIL_R110\n";
	$Mailbody .= "\n";
	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;


