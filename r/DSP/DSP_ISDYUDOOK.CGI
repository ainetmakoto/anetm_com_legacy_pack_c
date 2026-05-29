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
sub DSP_ISDYUDOOK {

##問い合わせメールを配送する

#Fromアドレスを設定しなおします。
#そのまま変身してエラーにするため

	$Email1 = $in{'EMAIL1'};
	$Email2 = $in{'EMAIL2'};
	$Seldom = $in{'SELDOM'};

	if (sub_p16strlength($Email1) eq 0 ) {
		$InputErrMsg1 = "あなたの携帯メールアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}

	if (sub_p16strlength($Seldom) eq 0 ) {
		$InputErrMsg1 = "あなたの携帯メールアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}

	$Email=$Email1.'@'.$Email2.$Seldom;

	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "あなたの携帯メールアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "あなたの携帯メールアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "あなたの携帯メールアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}



	require "$PCMOJPATH/MAIL/MAIL_ISDYUDO.CGI";
	MAIL_ISDYUDO();


#七福神をセット
$AniID=2000;

	$PistrANIID=$AniID;
	$PistrEMAIL=$Email;
	SQL_CHK_5020_EMAILANIID();

	if ($intRet eq 0){

		$PistrSINGQSTR = $Hname;
		COV_SINGQSTR();
		$Hname=$PistrSINGQSTR;

		SQL_INS_5020_EMAIL();
	}



	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();

	print "        <div align=\"center\"><br>\n";
	print "          <br>\n";
	print "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">七福神のメールでビンゴ！：ありがとうございました。</font></b></font><br>\n";
	print "          <br>\n";
	print "        <p><font color=\"#FF66CC\">携帯受付の案内メールを（$Email）宛てに送信いたしました。</font><br>\n";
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

