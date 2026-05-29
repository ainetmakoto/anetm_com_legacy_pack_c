#!/usr/local/bin/perl
##########################################
#  オーダー明細登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3050_KEIBALACEID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3050.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3050.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3050.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3050;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_3050.".KEIBALACEID = '".$PistrKEIBALACEID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3050.".MELMAGSEQ ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  オーダー明細テーブルに追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_3050_KEIBALACEID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_3050."(";
	$query = $query."KEIBALACEID";
	$query = $query.",MELMAGSEQ";
	$query = $query.",MELMAGX";
	$query = $query.") VALUES (";
	$query = $query."'".$KeibalaceID."'";
	$query = $query.",".$Melmagseq."";
	$query = $query.",'".$Melmagx."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;






##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_3050_KEIBALACEID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_3050;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_3050.".KEIBALACEID = '".$KeibalaceID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;

