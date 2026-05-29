#!/usr/local/bin/perl
##########################################
#  デベロッパーツール表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_GETWAZ {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


#	#引数に値をセット
#	$PistrMEMBID = $MembID;		  
#	$PistrNKYYMD = $XNkyymd;		  
#	$PistrNKYTIM = $XNkytim;		  
#	#DUPユーザーのﾁｪｯｸ
#	CHK_NMWMEMB();

$Wazimgs ='';

	if ($Hare eq 1){

		if ($Kumo eq 2){
			$Wazimgs .='<img src=images/wez_hare_noti_kumo.gif border=0 '.$Wazimgsize.' alt="晴れ曇り">';
		}elsif ($Ame eq 2){
			$Wazimgs .='<img src=images/wez_hare_noti_ame.gif border=0 '.$Wazimgsize.' alt="晴れ雨">';
		}elsif ($Yuki eq 2){
			$Wazimgs .='<img src=images/wez_hare_noti_yuki.gif border=0 '.$Wazimgsize.' alt="晴れ雪">';
		}else{
			$Wazimgs .='<img src=images/wez_hare.gif border=0 '.$Wazimgsize.' alt="晴れ">';
		}
	}
	if ($Kumo eq 1){

		if ($Hare eq 2){
			$Wazimgs .='<img src=images/wez_kumo_noti_hare.gif border=0 '.$Wazimgsize.' alt="曇り晴れ">';
		}elsif ($Ame eq 2){
			$Wazimgs .='<img src=images/wez_kumo_noti_ame.gif border=0 '.$Wazimgsize.' alt="曇り雨">';
		}elsif ($Yuki eq 2){
			$Wazimgs .='<img src=images/wez_kumo_noti_yuki.gif border=0 '.$Wazimgsize.' alt="曇り雪">';
		}else{
			$Wazimgs .='<img src=images/wez_kumo.gif border=0 '.$Wazimgsize.' alt="曇り">';
		}
	}
	if ($Ame eq 1){

		if ($Hare eq 2){
			$Wazimgs .='<img src=images/wez_ame_noti_hare.gif border=0 '.$Wazimgsize.' alt="雨晴れ">';
		}elsif ($kumo eq 2){
			$Wazimgs .='<img src=images/wez_ame_noti_kumo.gif border=0 '.$Wazimgsize.' alt="雨曇り">';
		}elsif ($Yuki eq 2){
			$Wazimgs .='<img src=images/wez_ame_noti_yuki.gif border=0 '.$Wazimgsize.' alt="雨雪">';
		}else{
			$Wazimgs .='<img src=images/wez_ame.gif border=0 '.$Wazimgsize.' alt="雨">';
		}

	}
	if ($Yuki eq 1){

		if ($Hare eq 2){
			$Wazimgs .='<img src=images/wez_yuki_noti_hare.gif border=0 '.$Wazimgsize.' alt="雪晴れ">';
		}elsif ($kumo eq 2){
			$Wazimgs .='<img src=images/wez_yuki_noti_kumo.gif border=0 '.$Wazimgsize.' alt="雪曇り">';
		}elsif ($Ame eq 2){
			$Wazimgs .='<img src=images/wez_yuki_noti_ame.gif border=0 '.$Wazimgsize.' alt="雪雨">';
		}else{
			$Wazimgs .='<img src=images/wez_yuki.gif border=0 '.$Wazimgsize.' alt="雪">';
		}

	}


}
1;

