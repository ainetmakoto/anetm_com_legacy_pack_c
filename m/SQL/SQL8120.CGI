#!/usr/local/bin/perl
##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_MMALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SECID = ".$PCTABLE_1000.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SBTID = '5002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8120.".MONSYUNAM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   $PistrKENSAK
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_MMALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SECID = ".$PCTABLE_1000.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SBTID = '5002'";

	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8120.".MONSYUNAM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_MMMONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SECID = ".$PCTABLE_1000.".SECID";

#makorin 20010123 comment upd
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".SBTID = '5002'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".MAKMEMBID = '".$PistrMAKMEMBID."'";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".MAKMEMBID = '".$PistrMAKMEMBID."'";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_STRYMDDESC1 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".STRYMD <= '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8120.".STRYMD desc ";
	$ls_sql1 = $ls_sql1." limit 1 ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_STRYMDDESC20 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".STRYMD >= '".$PistrSTRYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".STRYMD <= '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8120.".STRYMD desc ";
	$ls_sql1 = $ls_sql1." limit 20 ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8120_STRYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8120.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8120.".STRYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8120.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8120.".STRYMD = '".$PistrSTRYMD."'";


	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  メンバー追加  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_8120_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_8120."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",STRYMD";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  メンバーの削除  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_8120_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_8120." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_8120.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;

