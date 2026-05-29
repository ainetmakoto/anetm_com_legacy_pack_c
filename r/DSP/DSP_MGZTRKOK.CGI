#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZTRKOK {


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MGZDATAINS.CGI";
	CHK_MGZDATAINS();

	#メインメニューを表示する
	require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
	DSP_RGMMAINMENU();


exit;

}
1;

