#!/usr/local/bin/perl
##########################################
#  イベントログのチェック  2000.08.03
#
#	引数 IN   $PistrODERSTS  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADMIN_TABLESALL {

#初期化
$intRet = 1;

	$ls_sql1 = " show tables from $strDatabase ";

	#$ls_sql1 = $ls_sql1." order by ".$PCTABLE_S700.".ACSCGI ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_S700.".ACSNAM ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  ディスクに書き出す  1999.12.02
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  Table is full を回避
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_ADMIN_SQL_BIG_TABLES_D {

#初期化
$intRet = 1;

	$ls_sql1 = " SET OPTION SQL_BIG_TABLES = 1 ";
	$query=$ls_sql1;
	$objDbh->do($query);

$intRet = $reccount;

}
1;

##########################################
#  メモリに書き出す  1999.12.02
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  スピードアップ
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_ADMIN_SQL_BIG_TABLES_M {

#初期化
$intRet = 1;

	$ls_sql1 = " set option SQL_BIG_TABLES = 0 ";
	$query=$ls_sql1;
	$objDbh->do($query);

$intRet = $reccount;

}
1;






