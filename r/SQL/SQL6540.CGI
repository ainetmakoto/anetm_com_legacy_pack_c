#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrYEAR  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6540_YEARID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6540.".YEARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6540.".YEARNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6540;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6540.".YEARID = ".$PistrYEARID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6540.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrYEAR  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6540_YEARNAM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6540.".YEARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6540.".YEARNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6540;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6540.".YEARNAM = '".$PistrYEARNAM."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6540.".DATAFLG <>30";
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
sub SQL_CHK_6540_YEARIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6540.".YEARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6540.".YEARNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6540;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6540.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6540.".YEARNAM ";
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
sub SQL_CHK_6540_YEARIDALLORDERYEARID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6540.".YEARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6540.".YEARNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6540;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6540.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6540.".YEARID ";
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
sub SQL_INS_6540_YEARID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6540."(";
	$query = $query."YEARID";
	$query = $query.",YEARNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$YearID."";
	$query = $query.",'".$Yearnam."'";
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
#	引数 IN   $PistrYEAR	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6540_YEARID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6540." set ";
	$query = $query."YEARNAM = '".$Yearnam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6540.".YEARID = ".$PistrYEARID."";
	$query = $query." and ".$PCTABLE_6540.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrYEAR	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6540_YEARID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6540." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6540.".YEARID = ".$PistrYEARID."";
	$query = $query." and ".$PCTABLE_6540.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

