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
sub CHK_MOBEMAIL {


##携帯のメールアドレスなのかどうかを判定します。

	$chkstr=0;

	##ドメインマスタに含まれるかどうかを調べる

	if (index("/".$Email,'docomo.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'disney.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'ezweb.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'softbank.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'pdx.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'vodafone.ne.jp')>0 ) {
		$chkstr=1;
	}

	if (index("/".$Email,'willcom.com')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'ido.ne.jp')>0 ) {
		$chkstr=1;
	}
	if (index("/".$Email,'emnet.ne.jp')>0 ) {
		$chkstr=1;
	}


}
1;

