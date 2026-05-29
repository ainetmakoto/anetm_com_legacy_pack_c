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
sub SQL_CHK_8020_MAXDSPCNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_8020.".DSPCNT) AS MAXDSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SECID = ".$PCTABLE_1000.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SBTID = '5002'";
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
sub SQL_CHK_8020_MMALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SECID = ".$PCTABLE_1000.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SBTID = '5002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8020.".MONSYUNAM ";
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
sub SQL_CHK_8020_MMALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SECID = ".$PCTABLE_1000.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SBTID = '5002'";

	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8020.".MONSYUNAM ";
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
sub SQL_CHK_8020_MMMONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020.",".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SECID = ".$PCTABLE_1000.".SECID";

#makorin 20010123 comment upd
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SBTID = '5002'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MAKMEMBID = '".$PistrMAKMEMBID."'";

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
sub SQL_CHK_8020_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MAKMEMBID = '".$PistrMAKMEMBID."'";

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
sub SQL_CHK_8020_STRYMDDESC1 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD <= '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8020.".STRYMD desc ";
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
sub SQL_CHK_8020_STRYMDDESC20 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD >= '".$PistrSTRYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD <= '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8020.".STRYMD desc ";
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
sub SQL_CHK_8020_STRYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD = '".$PistrSTRYMD."'";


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
sub SQL_CHK_8020_STRYMDDSPCNTDESC20 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";

##	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD >= '".$PistrSTRYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".STRYMD <= '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8020.".DSPCNT ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_8020.".STRYMD ";
	$ls_sql1 = $ls_sql1." limit 20 ";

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
sub SQL_INS_8020_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_8020."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",MONSYUNAM";
	$query = $query.",SBTID";
	$query = $query.",SECID";
	$query = $query.",MONSYUMEMO";
	$query = $query.",ALLPOINT";
	$query = $query.",MEMBID";
	$query = $query.",MAXREC";
	$query = $query.",GOKAKUPOINT";
	$query = $query.",DATAFLG";
	$query = $query.",STRYMD";
	$query = $query.",DSPCNT";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$Monsyunam."'";
	$query = $query.",'".$SbtID."'";
	$query = $query.",'".$SecID."'";
	$query = $query.",'".$Monsyumemo."'";
	$query = $query.",".$Allpoint."";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Maxrec."";
	$query = $query.",".$Gokakupoint."";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'".$Dspcnt."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrYEAR	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_8020_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_8020." set ";
	$query = $query."DSPCNT = DSPCNT+1";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_8020.".MONSYUID = ".$PistrMONSYUID."";
	$query = $query." and ".$PCTABLE_8020.".MAKMEMBID = ".$PistrMAKMEMBID."";
	$query = $query." and ".$PCTABLE_8020.".DATAFLG <>30";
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
sub SQL_DEL_8020_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_8020." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_8020.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;

