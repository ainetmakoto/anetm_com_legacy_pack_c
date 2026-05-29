#!/usr/local/bin/perl
##########################################
#  表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_SYOHINHASSOLISTOK {

$WWWMembID=$MembID;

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
			$OderID = $in{$_};
			}


			@Fields = ('US'.$r);
			foreach (@Fields) {
			$SeqID = $in{$_};
			}

			@Fields = ('UM'.$r);
			foreach (@Fields) {
			$MembID = $in{$_};
			}

			$Mosts=$PCMOFLG_04;
			SQL_UPD_6970_ODERIDSEQIDMEMBID();

##可能であれば、賞品発送済みメールを送ろう！


		}
	}

$MembID=$WWWMembID;

	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();



	#メインメニューを表示する
	require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
	DSP_ANMMAINMENU();

}
1;

