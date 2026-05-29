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
sub ISD_SYOKAI {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();


#	#引数に値をセット
#	$PistrMEMBID = $MembID;		  
#	$PistrNKYYMD = $XNkyymd;		  
#	$PistrNKYTIM = $XNkytim;		  
#	#DUPユーザーのﾁｪｯｸ
#	CHK_ANMMEMB();


	print "Content-type: text/html\n\n";
	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<HEAD>\n";
	print "<TITLE>お友達紹介</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</HEAD>\n";
	print "<body>\n";


	##print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	##print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif  ><br />\n";



	print "<font size=\"2\" color=\"#6633FF\" >お友達を紹介してください。\n";
	print "お友達をご紹介いただくと、一人当たり 1000000GPをプレゼントします！<br />\n";
	#print "しかも、毎月の月間ランキング開始時にも 一人当たり 1000000GPプレゼントします！\n";
	print "是非、この機\会をお見逃しなく！<br />\n";
	print "</font>\n";

	print "<hr />\n";
	#print "<a href=\"mailto:?subject=当たるよっ！みてみて&body=$PCSSL_20/mri.cgi?age=$MembID\"  >ここからお友達のメールアドレスをセットして送信してください。</a><br />\n";

	print "お友達のメールアドレスを入力して、送信ボタンを押してください。<br />\n";
	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=\"Form\" >\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"AC\" VALUE=\"\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"SC\" VALUE=\"ISD_SYOKAIOK\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"MEMBID\" value=\"$MembID\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"OYAMEMBID\" value=\"$OyamembID\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"SYID\" value=\"$SyID\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkyymd\"  NAME=\"NYMD\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkytim\"  NAME=\"NTIM\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" />\n";


	print "お友達の携帯メールアドレス<br /><input type=\"text\" name=\"EMAIL\"  size=\"40\"  value=\"\"  istyle=\"3\" /><br />\n";

	print "お友達に伝えたい内容を簡単に添えることが出来ます：<br />\n";
	print "件名<br /><input type=\"text\" name=\"MAILTITLE\"  size=\"40\"  value=\"みてみて\"  istyle=\"3\" /><br />\n";
	print "内容<textarea name=\"MAILNAIYO\" cols=\"20\" rows=\"3\">面白いよ！</textarea>\n";

	print "<center>\n";
	print "<input type=\"submit\" name=\"Submit1\" value=\"送信\"  />\n";
	print "</center>\n";
	print "</FORM>\n";

	print "<br />\n";

	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_ANMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ユーザールームに戻る</a><br />\n";


	print "<hr color=\"#6633FF\" />\n";
	#print "Copyright(c)2001-2003 Ai Net Makoto. All rights reserved.\n";
	#print "<br />\n";
	print "</body>\n";
	print "</HTML>\n";


}
1;

