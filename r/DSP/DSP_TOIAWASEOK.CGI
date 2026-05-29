#!/usr/local/bin/perl
##########################################
#  パスワード通知表示  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_TOIAWASEOK {

##問い合わせメールを配送する

#Fromアドレスを設定しなおします。
#そのまま変身してエラーにするため

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);


	if (sub_p16strlength($Simei) eq 0 ) {
		$InputErrMsg1 = "あなたのお名前を入力してください。";
		DSP_INPUTERRMSG();
	}


	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}

	if ( $Janrunam eq 'ジャンルをお選びください' ) {
		$InputErrMsg1 = "あなたのご質問のジャンルを選択入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Mailnaiyo) eq 0 ) {
		$InputErrMsg1 = "あなたのご質問内容を入力してください。";
		DSP_INPUTERRMSG();
	}


	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";

	#$Mailfrom='QueensEnglishWonderland!_Mial<>';

	$Mailfrom="INFO_BINGO<$PCEMAIL_R100>";

	$Mailtitle='お問い合わせありがとうございました。';

	$MEmail=$Email;

	#テキスト形式にする
	$Mailbody = "  $Simei 様 \n";
	$Mailbody .= "\n";
	$Mailbody .= "こちらは、七福神のメールでビンゴ！運営事務局の鶴丸と申\します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "お問い合わせありがとうございました。 \n";
	$Mailbody .= "このメールは、お問い合わせの控えとなっております。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "●ご質問の日付： $now \n";
	$Mailbody .= "●ご質問のジャンル： $Janrunam \n";
	$Mailbody .= "\n";
	$Mailbody .= "●お名前： $Simei \n";
	$Mailbody .= "●メールアドレス： $Email \n";
	$Mailbody .= "\n";
	$Mailbody .= "●ご質問：$Mailnaiyo \n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "★こちら http://anetm.com/r/info.htm へ\n";
	$Mailbody .= "  記載されております内容の場合は、ご回答しない場合があります。\n";
	$Mailbody .= "\n";
	$Mailbody .= "★お問合せの内容によっては、ご回答に、日数がかかる場合がございます。\n";
	$Mailbody .= "★予\めご諒承ください。 \n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "大変お手数をおかけいたします。\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "では、失礼致します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "アイネットマコト ：　鶴丸\n";
	$Mailbody .= "AT-LINK専用サーバ・サービス http://anetm.com/ATLINK/\n";
	$Mailbody .= "バーチャルコネクション！    http://anetm.com/m/\n";
	$Mailbody .= "七福神のメールでビンゴ！    http://anetm.com/r/\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
$Remote_addr = $ENV{"REMOTE_ADDR"};
$Http_referer = $ENV{"HTTP_REFERER"};
$Http_user_agent = $ENV{"HTTP_USER_AGENT"};

	$Mailbody .= "プラットフォーム\n";
	$Mailbody .= "$Remote_addr\n";
	#$Mailbody .= "$Http_referer\n";
	$Mailbody .= "$Http_user_agent\n";
 
	$Mailbody .= "\n";


	MAIL_BATMAIL();






	$Mailfrom=$Email;

	$Mailtitle="【$Janrunam】七福神フォームからの問い合わせ";

	$MEmail=$PCEMAIL_R100;


	#テキスト形式にする
	$Mailbody = "  $Simei 様 \n";
	$Mailbody .= "\n";
	$Mailbody .= "七福神の問い合わせフォームからの問い合わせ \n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "●ご質問の日付： $now \n";
	$Mailbody .= "●ご質問のジャンル： $Janrunam \n";
	$Mailbody .= "\n";
	$Mailbody .= "●お名前： $Simei \n";
	$Mailbody .= "●メールアドレス： $Email \n";
	$Mailbody .= "\n";
	$Mailbody .= "●ご質問：$Mailnaiyo \n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
$Remote_addr = $ENV{"REMOTE_ADDR"};
$Http_referer = $ENV{"HTTP_REFERER"};
$Http_user_agent = $ENV{"HTTP_USER_AGENT"};

	$Mailbody .= "プラットフォーム\n";
	$Mailbody .= "$Remote_addr\n";
	#$Mailbody .= "$Http_referer\n";
	$Mailbody .= "$Http_user_agent\n";


	MAIL_BATMAIL();

	print "Content-type: text/html\n\n";


	#ヘッダ表示
	DSP_HEAD();

	print "        <div align=\"center\"><br>\n";
	print "          <br>\n";
	print "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">メールでビンゴ！：お問い合わせありがとうございました。</font></b></font><br>\n";
	print "          <br>\n";
	print "        <p><font color=\"#FF66CC\">お問い合わせ情報の控えメールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";
	print "          <br>\n";
	print "          <br>\n";
	print "          <a href=\"index.htm\">戻る</a><br>\n";
	print "          <br>\n";
	print "        </div>\n";

	#フッタ表示
	DSP_FUTTA();




}
1;

