#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub NEWMB {


	#ＤＢ更新
	#メンバー基本情報を本登録ＤＢへ移行します。
	require "$PCMOJPATH/DSP/CHK_KMBMEMBDATAINS.CGI";
	CHK_KMBMEMBDATAINS();

	if ($SudeTrkFlg eq 1){

		if ($Regkbn eq $PCREGKBNID_01){
		##メールアドレスのみ

			#本登録メールを配信します。
			#require "$PCMOJPATH/MAIL/MAIL_MEMBTRK01KI.CGI";
			#MAIL_MEMBTRK01KI();
		}


	}else{


		if ($Regkbn eq $PCREGKBNID_01){
		##メールアドレスのみ

			#本登録メールを配信します。
			require "$PCMOJPATH/MAIL/MAIL_MEMBTRK01.CGI";
			MAIL_MEMBTRK01();

		}else{

			#本登録メールを配信します。
			require "$PCMOJPATH/MAIL/MAIL_MEMBTRK.CGI";
			MAIL_MEMBTRK();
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

