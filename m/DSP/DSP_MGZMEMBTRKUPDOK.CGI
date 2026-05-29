#!/usr/local/bin/perl
##########################################
#  メールマガジン購読チェック  2000.02.15
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZMEMBTRKUPDOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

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


	#$MgzID=$PCMGZID_03;
	#SQL_INS_6017_MEMBID();

	require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
	DSP_ANMMAINMENU();

}
1;

