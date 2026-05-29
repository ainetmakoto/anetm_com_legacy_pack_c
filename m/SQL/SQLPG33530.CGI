#!/usr/local/bin/perl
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
sub SQL_CHK_PG33530_PGMIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KUROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".SIROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".T3SU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_PG33530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_PG33530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_PG33530.".PGMSU ";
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
sub SQL_CHK_PG33530_PGMIDALLORDERPGMID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KUROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".SIROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".T3SU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_PG33530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_PG33530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_PG33530.".MEMBID ";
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
sub SQL_CHK_PG33530_PGMIDALLGROUPPGMIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_PG33530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_PG33530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_PG33530.".MEMBID ";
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
#	引数 IN   $PistrPGM  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_PG33530_PGMIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KUROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".SIROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".T3SU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_PG33530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".DATAFLG <>30";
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
#	引数 IN   $PistrPGM  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_PG33530_PGMIDMEMBIDPGMSU {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_PG33530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KUROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".SIROSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".HAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".T3SU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_PG33530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_PG33530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".PGMSU = ".$PistrPGMSU."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_PG33530.".DATAFLG <>30";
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
sub SQL_INS_PG33530_PGMIDMEMBID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_PG33530."(";
	$query = $query."PGMID";
	$query = $query.",MEMBID";
	$query = $query.",HCNT";
	$query = $query.",FIDKITAIGP";
	$query = $query.",KAIQUIZ";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$PgmID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Hcnt."'";
	$query = $query.",'".$Fidkitaigp."'";
	$query = $query.",'".$Kaiquiz."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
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
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_PGMIDFIDKITAIGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."FIDKITAIGP = '".$Fidkitaigp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_PGMIDQUIZCNT {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."QUIZCNT = '".$Quizcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_PGMIDKAIQUIZ {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."KAIQUIZ = '".$Kaiquiz."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_PGMIDPGMSU {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."KUROSU = '".$Kurosu."'";
	$query = $query.",SIROSU = '".$Sirosu."'";
	$query = $query.",HAISU = '".$Haisu."'";
	$query = $query.",T3SU = '".$T3su."'";
	$query = $query.",ALLSU = '".$Allsu."'";
	$query = $query.",WINKOMA = '".$Winkoma."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_PGMIDHCNT {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."HCNT = '".$Hcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;



##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_PG33530_MEMBIDRANDVAL {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_PG33530." set ";
	$query = $query."RANDVAL = '".$Randval."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;

##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrPGM	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_PG33530_PGMIDMEMBID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_PG33530."  ";
	$query = $query." where ".$PCTABLE_PG33530.".PGMID = ".$PistrPGMID."";
	#$query = $query." and ".$PCTABLE_PG33530.".FID = ".$PistrFID."";
	$query = $query." and ".$PCTABLE_PG33530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_PG33530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

