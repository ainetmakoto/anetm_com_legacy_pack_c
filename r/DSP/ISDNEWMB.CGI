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
sub ISDNEWMB {


	#ＤＢ更新
	#メンバー基本情報・大項目・小項目を本登録ＤＢへ移行します。
	require "$PCMOJPATH/DSP/CHK_KMBMEMBDATAINS.CGI";
	CHK_KMBMEMBDATAINS();

	if ($SudeTrkFlg eq 1){
	}else{

		if ($Regkbn eq $PCREGKBNID_01){
		##メールアドレスのみ

			#本登録メールを配信します。
			require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK01.CGI";
			MAIL_ISDMEMBTRK01();
		}else{

			#本登録メールを配信します。
			require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK.CGI";
			MAIL_ISDMEMBTRK();

		}

		#require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK2.CGI";
		#MAIL_ISDMEMBTRK2();

		#require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK3.CGI";
		#MAIL_ISDMEMBTRK3();

	}

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

}
1;

