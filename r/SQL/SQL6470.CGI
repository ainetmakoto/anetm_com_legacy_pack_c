#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrRANK  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6470_RANKID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6470.".RANKID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6470.".RANKNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6470;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6470.".RANKID = ".$PistrRANKID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6470.".DATAFLG <>30";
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
sub SQL_CHK_6470_RANKIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6470.".RANKID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6470.".RANKNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6470;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6470.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6470.".RANKNAM ";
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
sub SQL_CHK_6470_RANKIDALLORDERRANKID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6470.".RANKID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6470.".RANKNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6470;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6470.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6470.".RANKID ";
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
sub SQL_INS_6470_RANKID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6470."(";
	$query = $query."RANKID";
	$query = $query.",RANKNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$RankID."";
	$query = $query.",'".$Ranknam."'";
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
#	引数 IN   $PistrRANK	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6470_RANKID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6470." set ";
	$query = $query."RANKNAM = '".$Ranknam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6470.".RANKID = ".$PistrRANKID."";
	$query = $query." and ".$PCTABLE_6470.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrRANK	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6470_RANKID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6470." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6470.".RANKID = ".$PistrRANKID."";
	$query = $query." and ".$PCTABLE_6470.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

