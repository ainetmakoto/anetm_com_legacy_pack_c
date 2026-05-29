#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrSEX  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6310_SEXID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6310.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM3 ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6310;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6310.".SEXID = ".$PistrSEXID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6310.".DATAFLG <>30";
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
sub SQL_CHK_6310_SEXIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6310.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM3 ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6310;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6310.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6310.".SEXNAM ";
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
sub SQL_CHK_6310_SEXIDALLORDERSEXID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6310.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6310.".SEXNAM3 ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6310;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6310.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6310.".SEXID ";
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
sub SQL_INS_6310_SEXID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6310."(";
	$query = $query."SEXID";
	$query = $query.",SEXNAM";
	$query = $query.",SEXNAM2";
	$query = $query.",SEXNAM3";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$SexID."";
	$query = $query.",'".$Sexnam."'";
	$query = $query.",'".$Sexnam2."'";
	$query = $query.",'".$Sexnam3."'";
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
#	引数 IN   $PistrSEX	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6310_SEXID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6310." set ";
	$query = $query."SEXNAM = '".$Sexnam."'";
	$query = $query.",SEXNAM2 = '".$Sexnam2."'";
	$query = $query.",SEXNAM3 = '".$Sexnam3."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6310.".SEXID = ".$PistrSEXID."";
	$query = $query." and ".$PCTABLE_6310.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrSEX	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6310_SEXID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6310." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6310.".SEXID = ".$PistrSEXID."";
	$query = $query." and ".$PCTABLE_6310.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

