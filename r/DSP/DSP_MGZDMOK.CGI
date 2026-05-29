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
sub DSP_MGZDMOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


#	#引数に値をセット
#	$PistrMEMBID = $MembID;		  
#	$PistrNKYYMD = $XNkyymd;		  
#	$PistrNKYTIM = $XNkytim;		  
#	#DUPユーザーのﾁｪｯｸ
#	CHK_RGMMEMB();




	#一旦すべてのメールマガジン購読を解除します。
	$PistrMEMBID = $MembID;		  
	SQL_DEL_6017_MEMBID();
	#SQL_DEL_6017_THENMEMBID();

	#そして、購読するメールマガジンのＩＤを追加処理します。

	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq  ){
			last;
		}
		@Fields = ('UK'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}
		if($Ukchk eq 'on'){
		#チェックをつける


			@Fields = ('UL'.$r);
			foreach (@Fields) {
			$MgzID = $in{$_};
			}


			SQL_INS_6017_MEMBID();

		}
	}

#VCON NEWSのメールマガジンは必須。


	#$MgzID=$PCMGZID_01;
	#SQL_INS_6017_MEMBID();

#	require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
#	DSP_RGMMAINMENU();




	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();

	print "        <div align=\"center\"><br>\n";
	print "          <br>\n";
	print "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご登録ありがとうございました。</font></b></font><br>\n";
	print "          <br>\n";
	print "        <p><font color=\"#FF66CC\">次回から有効となります。</font><br>\n";
	print "      <br>\n";
	print "          <br>\n";
	print "          <br>\n";
	#print "          <a href=\"index.htm\">戻る</a><br>\n";
	#print "    <br><br><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">ユーザールームメニューに戻るには、<br>ここをクリックしてください。</a>  \n";
	print "          <br>\n";
	print "        </div>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();


}
1;

