#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrJYUSYO  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6350_JYUSYOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6350.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6350.".JYUSYONAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6350;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6350.".JYUSYOID = ".$PistrJYUSYOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6350.".DATAFLG <>30";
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
sub SQL_CHK_6350_JYUSYOIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6350.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6350.".JYUSYONAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6350;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6350.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6350.".JYUSYONAM ";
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
sub SQL_CHK_6350_JYUSYOIDALLORDERJYUSYOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6350.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6350.".JYUSYONAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6350;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6350.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6350.".JYUSYOID ";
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
sub SQL_INS_6350_JYUSYOID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6350."(";
	$query = $query."JYUSYOID";
	$query = $query.",JYUSYONAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$JyusyoID."";
	$query = $query.",'".$Jyusyonam."'";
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
#	引数 IN   $PistrJYUSYO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6350_JYUSYOID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6350." set ";
	$query = $query."JYUSYONAM = '".$Jyusyonam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6350.".JYUSYOID = ".$PistrJYUSYOID."";
	$query = $query." and ".$PCTABLE_6350.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrJYUSYO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6350_JYUSYOID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6350." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6350.".JYUSYOID = ".$PistrJYUSYOID."";
	$query = $query." and ".$PCTABLE_6350.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

