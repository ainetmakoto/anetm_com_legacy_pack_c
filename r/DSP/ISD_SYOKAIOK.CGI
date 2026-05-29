#!/usr/local/bin/perl
##########################################
#  ユーザーＧＰＲｅｑランキング表示  2000.04.23
#  期間指定版
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub ISD_SYOKAIOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);


	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		ISD_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}else{
	}

$TOEmail=$Email;

	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();


	print "Content-type: text/html\n\n";

	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<HEAD>\n";
	print "<TITLE>お友達紹介</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</HEAD>\n";
	print "<body>\n";

	print "お友達 $TOEmail にメールをお送りしました。ありがとうございます。<br />\n";
	print "あなたのお友達がメールを受け取って、七福神のメールでビンゴへ登録が完了すると、あなたへ 1000000 BPがプレゼント！。<br />\n";

	print "<br />\n";

	$Mailfrom="$Email";


	$Mailbody = "\n";
	$Mailbody .= "$Mailnaiyo\n";

	$Mailbody .= "★ここ $PCSSL_20/rri.cgi?age=$MembID \n";

	##$Mailfrom=$PCEMAIL_R110;
	$MEmail=$TOEmail;
	##$Mailtitle='VCON メールアドレスの変更';
	##送信者へメールを送り届けます。
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	MAIL_BATMAIL();


	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ユーザールームに戻る</a><br />\n";


	print "<hr color=\"#6633FF\" />\n";
	#print "Copyright(c)2001-2003 Ai Net Makoto. All rights reserved.\n";
	#print "<br />\n";
	print "</body>\n";
	print "</HTML>\n";


}
1;

