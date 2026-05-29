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
sub SQL_CHK_6081_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6081.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6081.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6081.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6081;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6081.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6081.".MELMAGSEQ ";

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
sub SQL_INS_6081_ODERID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6081."(";
	$query = $query."ODERID";
	$query = $query.",MELMAGSEQ";
	$query = $query.",MELMAGX";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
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
sub SQL_DEL_6081_ODERID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6081;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6081.".ODERID = '".$OderID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;

