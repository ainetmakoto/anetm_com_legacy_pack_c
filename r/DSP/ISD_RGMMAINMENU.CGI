#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_RGMMAINMENU {



	DSP_IMODECHK();


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "Content-type: text/html\n\n";

	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";

	print "<title>七福神ユーザールーム</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "\n";
	print "<body >\n";

	#今月の懸賞対象
	$SDaynam=$year.$mon.'01';
	$EDaynam=$year.$mon.'31';

	#print " ブラウザ→ <br />$Browservir<br />\n";

	print " <center>\n";

	print " 七福神のﾒｰﾙでﾋﾞﾝｺﾞ！へようこそ。<br />\n";
	#print " ここは、あなただけのユーザールーム。<br />\n";
	print " </center>\n";
	print " <hr>\n";
	##print "<a href=\"$PCSSL_80/$PCCGINAME_00?SC=ISD_MFMEMBTRKROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"   accesskey=\"1\">[1]メルフレ</a><br />\n";


	print "・七福神のゲーム<br />\n";
	##print "<a href=\"$PCSSL_60/$PCCGINAME_01?SC=ISD_SGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"   accesskey=\"1\">[1]育てゲーム</a><br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"   accesskey=\"2\">[2]メールでビンゴ！</a><br />\n";
	print "<hr />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_GPRANKOK&SDAYNAM=$SDaynam&EDAYNAM=$EDaynam&MAXSEQ=10&RANKID=$PCRANKID_00&z=$sec$hour$mon$min$mday$year$Ipnam\"   accesskey=\"5\">[5]ランキングTop10</a><br />\n";
	print "<hr />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_SYOKAI&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"   accesskey=\"8\">[8]お友達紹介でBPボーナス！</a><br />\n";
	print "<hr />\n";
	print "ハンドルネーム<br />$THname<br />\n";
	print "ＢＰ<br />$Gp<br />\n";

	if ($Nowrank eq -2){
		print "今月順位 は只今集計中です<br />\n";
	}elsif ($Nowrank < 1){
		print "今月順位 現在は<br />1000位超過<br />\n";
	}else{
		print "今月順位 現在は<br />$Nowrank 位<br />\n";
	}

	$EmailLen=sub_p16strlength($Email);
	$EmailLen=$EmailLen+100;
#
#	$updmail=$MembID.$XNkyymd.substr($XNkytim,0,2).substr($XNkytim,4,2).substr($XNkytim,6,2).$EmailLen.$Email;

	$updmail=$EmailLen.$MembID.$XNkyymd.substr($XNkytim,0,2).substr($XNkytim,3,2).substr($XNkytim,6,2).$sec;

	print "<hr />\n";
	print "<a href=\"mailto:reu\@anetm.com?subject=$updmail&body=このまま送信\"  >ﾒｰﾙｱﾄﾞﾚｽ変更</a><br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >情報変更</a><br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_MEMBKAIYAKU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  >退会</a><br />\n";
	print "<br />\n";

	#print "<a href=\"http://anetm.com/m/i/\"   ><img src=\"http://anetm.com/m/images/ivcon.gif\" border=\"0\"></a><br />\n";
	#print "<a href=\"http://anetm.com/m/i/\"   >今が当たり時！<br />ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝはここ</a><br />\n";

	#print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_BINGOROOM2&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  >.</a><br />\n";

##共通設定
	$PistrEMAIL = $Email;		  
	rdbt();

	#print "<a href=\"http://anetm.com/si/i/\"   ><img src=\"http://anetm.com/si/images/isi.gif\" border=\"0\"></a><br />\n";

	if ($intRetSIM eq 1){
		print "            <a href=\"../si/si.cgi?yID=$sec$mon$mday&SC=ISD_SIMMAINMENU&x=$sec&NYMD=$SIMXNkyymd&NTIM=$SIMXNkytim&as=$SIMMembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >★お悩み解決！<br />知りたがりぃ!?はここ</a><br />\n";
	}else{
		print "            <a href=\"../si/i/\" >★お悩み解決！<br />知りたがりぃ!?はここ</a><br />\n";
	}

	#print "<a href=\"http://anetm.com/si/i/\"   >★お悩み解決！<br />知りたがりぃ!?はここ</a><br />\n";
	print "<br />\n";


	if ($intRetANM eq 1){
		print "            <a href=\"../m/m.cgi?yID=$sec$mon$mday&SC=ISD_ANMMAINMENU&x=$sec&NYMD=$ANMXNkyymd&NTIM=$ANMXNkytim&as=$ANMMembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><img src=\"http://anetm.com/m/images/ivcon.gif\" border=\"0\"><br />今が当たり時！<br />ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝはここ</a><br />\n";
		#print "<br />\n";
	}else{
		print "            <a href=\"../m/i/\" ><img src=\"http://anetm.com/m/images/ivcon.gif\" border=\"0\"><br />今が当たり時！<br />ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝはここ</a><br />\n";
	}


	print "<br />\n";
	print "<hr />\n";

	print "</body>\n";
	print "</html>\n";




}
1;

