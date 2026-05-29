#!/usr/local/bin/perl
##########################################
#  メンバーのポイント総数  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_R6060_SUMMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_R6060.".GETVP) AS SUMGETVP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6060.".MEMBID = '".$PistrMEMBID."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;










##########################################
#  メンバーのポイントランキング  2000.04.23
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_R6060_SUMRANK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6060.".MEMBID ";
	$ls_sql1 = $ls_sql1.","."SUM(".$PCTABLE_R6060.".GETVP) AS SUMGETVP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." group by SUMGETVP desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6060.".MEMBID desc ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  ポイント追加  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_R6060_GETVP {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6060."(";
	$query = $query."MEMBID";
	$query = $query.",GETVP";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",".$Getvpf."";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;











##########################################
#  ポイントの更新  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_R6060_GETVP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6060." set ";
	$query = $query."GETVP = ".$Getvpf."";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6060.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  ポイント対象者の更新  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  統合のみに利用する
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_R6060_TMEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6060." set ";
	$query = $query."MEMBID = '".$TMembID."'";
	$query = $query.",DATAFLG = '"."10"."'";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6060.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;






