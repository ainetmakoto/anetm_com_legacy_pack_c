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
sub SQL_CHK_BGM3530_PGMIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".HAGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".OKSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".GPOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_BGM3530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_BGM3530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_BGM3530.".PGMSU ";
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
sub SQL_CHK_BGM3530_PGMIDALLORDERPGMID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".HAGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".OKSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".GPOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_BGM3530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_BGM3530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_BGM3530.".MEMBID ";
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
sub SQL_CHK_BGM3530_PGMIDALLGROUPPGMIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_BGM3530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_BGM3530.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_BGM3530.".MEMBID ";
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
sub SQL_CHK_BGM3530_PGMIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".HAGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".OKSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".GPOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_BGM3530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_CHK_BGM3530_PGMIDMEMBIDPGMSU {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_BGM3530.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".HAGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".ALLSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".WINKOMA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".QUIZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".OKSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NGSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".GPOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".KAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".RANDVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_BGM3530.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_BGM3530;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".PGMSU = ".$PistrPGMSU."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_INS_BGM3530_PGMIDMEMBID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_BGM3530."(";
	$query = $query."PGMID";
	$query = $query.",MEMBID";
	$query = $query.",FIDKITAIGP";
	$query = $query.",KAIQUIZ";
	$query = $query.",KAISU";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$PgmID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Fidkitaigp."'";
	$query = $query.",'".$Kaiquiz."'";
	$query = $query.",'".$Kaisu."'";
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
sub SQL_UPD_BGM3530_PGMIDFIDKITAIGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."FIDKITAIGP = '".$Fidkitaigp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_PGMIDQUIZCNT {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."QUIZCNT = '".$Quizcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_PGMIDKAISUADD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."KAISU = KAISU+1";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_PGMIDKAIQUIZ {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."KAIQUIZ = '".$Kaiquiz."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_PGMIDPGMSU {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."HAGSU = '".$Hagsu."'";
	$query = $query.",ALLSU = '".$Allsu."'";
	$query = $query.",WINKOMA = '".$Winkoma."'";

	$query = $query.",TRYSU = '".$Trysu."'";
	$query = $query.",OKSU = '".$Oksu."'";
	$query = $query.",NGSU = '".$Ngsu."'";
	$query = $query.",GPOZ = '".$Gpoz."'";


	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_PGMIDHCNT {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."HCNT = '".$Hcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_UPD_BGM3530_MEMBIDRANDVAL {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_BGM3530." set ";
	$query = $query."RANDVAL = '".$Randval."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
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
sub SQL_DEL_BGM3530_PGMIDMEMBID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_BGM3530."  ";
	$query = $query." where ".$PCTABLE_BGM3530.".PGMID = ".$PistrPGMID."";
	#$query = $query." and ".$PCTABLE_BGM3530.".FID = ".$PistrFID."";
	$query = $query." and ".$PCTABLE_BGM3530.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_BGM3530.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

