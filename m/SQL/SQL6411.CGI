#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrDTJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6411_DTJANRUID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6411.".DATAFLG <>30";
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
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6411_DTJANRUIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6411.".DTJANRUNAM ";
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
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6411_DTJANRUIDALLORDERDTJANRUID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6411.".DTJANRUID ";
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
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_6411_DTJANRUID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6411."(";
	$query = $query."DTJANRUID";
	$query = $query.",DTJANRUNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$DtjanruID."";
	$query = $query.",'".$Dtjanrunam."'";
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
#	引数 IN   $PistrDTJANRU	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6411_DTJANRUID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6411." set ";
	$query = $query."DTJANRUNAM = '".$Dtjanrunam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$query = $query." and ".$PCTABLE_6411.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrDTJANRU	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6411_DTJANRUID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6411." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$query = $query." and ".$PCTABLE_6411.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

