#!/usr/local/bin/perl
##########################################
#  クリック広告申し込み掲載するもの表示  2000.06.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_CMRNDOMCLK {


	##VCON系
	$ClkmgzID=10;

	##ヘッダ部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=1;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMDENDYMD();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}


	$Melmagx1=$Vmail;


	##記事中部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=2;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMDENDYMD();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}


	$Melmagx2=$Vmail;


	##フッタ部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=3;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMDENDYMD();
	##SQL_CHK_6662_CLKMGZIDMGZSEQ();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}


	$Melmagx3=$Vmail;


}
1;

