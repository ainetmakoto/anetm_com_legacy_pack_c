#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrKEIBALACE  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3010_KEIBALACEID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3010.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAIDBIRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KEIBANAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3010.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3010.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3010_KEIBALACEIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3010.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAIDBIRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KEIBANAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3010.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".KEIBALACENAM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3010_KEIBALACEIDALLORDERKEIBALACEID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3010.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAIDBIRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KEIBANAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3010.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".KEIBALACEID desc";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3010_KEIBALACEIDDESC1 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3010.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".UMAIDBIRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3010.".KEIBANAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3010.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".KEIBALACEID desc limit 1";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  オーダーステータスマスタ追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_3010_KEIBALACEID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3010."(";
	$query = $query."KEIBALACEID";
	$query = $query.",UMAID";
	$query = $query.",UMAID2";
	$query = $query.",UMAIDBIRI";
	$query = $query.",WEZID";
	$query = $query.",BABID";
	$query = $query.",KYORIID";
	$query = $query.",KEIBANAM";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$KeibalaceID."";
	$query = $query.",'".$UmaID."'";
	$query = $query.",'".$UmaID2."'";
	$query = $query.",'".$UmaIDBiri."'";
	$query = $query.",'".$WezID."'";
	$query = $query.",'".$BabID."'";
	$query = $query.",'".$KyoriID."'";
	$query = $query.",'".$Keibanam."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrKEIBALACE	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3010_KEIBALACEID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3010." set ";
	$query = $query."KEIBANAM = '".$Keibanam."'";
	$query = $query.",UMAID = '".$UmaID."'";
	$query = $query.",UMAID2 = '".$UmaID2."'";
	$query = $query.",WEZID = '".$WezID."'";
	$query = $query.",BABID = '".$BabID."'";
	$query = $query.",KYORIID = '".$KyoriID."'";

	$query = $query.",UMAIDBIRI = '".$UmaIDBiri."'";

	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3010.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3010.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;



##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrKEIBALACE	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_3010_KEIBALACEID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3010." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3010.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3010.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

