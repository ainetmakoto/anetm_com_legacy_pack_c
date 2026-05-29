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
sub SQL_CHK_S700_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_S700.".ACSCGI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_S700.".ACSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_S700.".IPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_S700.".FROMURLNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_S700.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_S700.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_S700;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_S700.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_S700.".ACSCGI ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_S700.".ACSNAM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;









##########################################
#  オーダーステータスマスタ追加  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_S700_ACS {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_S700."(";
	$query = $query."ACSCGI";
	$query = $query.",ACSNAM";
	$query = $query.",IPNAM";
	$query = $query.",FROMURLNAM";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$Acscgi."'";
	$query = $query.",'".$Acsnam."'";
	$query = $query.",'".$Ipnam."'";
	$query = $query.",'".$Fromurlnam."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);


$intRet = 0;

}
1;


