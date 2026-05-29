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
sub DSP_MEMBKAIYAKU {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_6050_SUMMEMBIDMEMBIDTRKYM();
	if ($intRet eq 0){
		$GetMonGp = 0;
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref->{'SUMGETGP'};
	}

	print "Content-type: text/html\n\n";

	#ヘッダ表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();


	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=Action >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MEMBKAIYAKUOK\">\n";
	print "	<INPUT TYPE=hidden NAME=MEMBID value=$MembID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "      <center>\n";
	##print "		<img src=$PCIMAGFILE/tittle.gif  border=0>\n";
	#print "          <p><b><font color=\"#FF66CC\">退会処理最終確認です。</font></b></p>\n";
	#print "          <p>本当に退会をお受けして宜しいでしょうか？<br>\n";
	#print "            退会されると今までのＧＰが無効となります。 <br>\n";
	#print "          </p>\n";
	#print "          <p>　</p>\n";


	print "<font size=\"3\" color=#FF6600><b>退会処理最終確認画面です。<br>\n";

	print "退会されますと、現在遊戯中のゲーム等の記録が抹消されます。<br>\n";
	print "また、同時にこれまで獲得頂きましたＧＰはすべて無効となり、<br>\n";
	print "得られました賞品当選権利もなくなります。<br>\n";
	print "<br>\n";
	print "退会することで、お客様のデータは安全に削除されます。<br>\n";
	print "<br>\n";

	print "退会でよろしければ「退会確定 します」ボタンをおしてねっ</b></font><br>\n";
	print "<br>\n";
	print "<br>\n";


	print "            <input type=\"submit\" name=\"Submit\" value=\"退会確定 します\"  \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "            <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1) \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "          <p>　</p>\n";
	print "      </center>\n";
	print "</FORM>\n";


	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();


}
1;

