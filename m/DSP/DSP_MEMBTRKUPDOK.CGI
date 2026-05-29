#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBTRKUPDOK {


#	if ($Kiyakuok eq 'SINAI'){
#
#		$Urlnam = $PCHOME_10;
#		#print "Location: $Urlnam\n\n";
#
#		print "Content-type: text/html\n\n";
#		print "<HTML>\n";
#		print "<HEAD>\n";
#		print "<TITLE>メインメニュー</TITLE>\n";
#		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#		#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Urlnam>\n";
#		print "	<SCRIPT language=JavaScript>\n";
#		print " <!--\n";
#		print "		document.location.href = '$Urlnam';\n";
#		print "	//-->\n";
#		print "	</SCRIPT>\n";
#		print "</HEAD>\n";
#		print "<body >\n";
#		#print "<a href=\"$Urlnam\">１０秒たっても 表\示されない場合、ここをクリックして下さい。</a><br>\n";
#
#		print "</body>\n";
#		print "</HTML>\n";
#		exit;
#	}







	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MEMBDATAINS.CGI";
	CHK_MEMBDATAINS();



	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	
	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){

		##正常な登録へ更新します

		$Regkbn=$PCREGKBNID_00;
		SQL_UPD_6010_REGKBN();

		$MgzID=$PCMGZID_03;
		SQL_INS_6017_MEMBID();

	}


	#メインメニューを表示する
	require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
	DSP_ANMMAINMENU();


exit;

}
1;

