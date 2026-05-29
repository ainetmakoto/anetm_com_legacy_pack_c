#!/usr/local/bin/perl
##########################################
#  解約表示  2000.07.26
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_MEMBKAIYAKU {

	DSP_IMODECHK();

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();


	print "Content-type: text/html\n\n";

	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>退会最終確認</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body >\n";
	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=\"Form\" >\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"Action\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"SC\" VALUE =\"ISD_MEMBKAIYAKUOK\" />\n";
	print "<INPUT TYPE=\"hidden\" NAME=\"MEMBID\" value=\"$MembID\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkyymd\"  NAME=\"NYMD\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkytim\"  NAME=\"NTIM\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" />\n";
	print "<center>本当に退会をお受けして宜しいでしょうか？<br />\n";
	print "退会されると今までのBPが無効となります。 <br />\n";
	print "</center>\n";
	print "<input type=\"submit\" name=\"Submit2\" value=\"退会確定\" /><br />\n";
	print "</FORM>\n";
	print "<br />\n";
	print "<hr>\n";
	print "七福神のﾒｰﾙでﾋﾞﾝｺﾞ(ｱｲﾈｯﾄﾏｺﾄ)<br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";
	print "</body>\n";
	print "</html>\n";




}
1;

