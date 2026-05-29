#!/usr/local/bin/perl

##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrBINGO  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3430_MAXBINGOIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select max( BINGOID ) as MAXBINGOID";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".DATAFLG <>30";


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
sub SQL_CHK_3430_BINGOIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGOSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3430.".BINGOSU ";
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
sub SQL_CHK_3430_BINGOIDALLORDERBINGOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGOSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3430.".MEMBID ";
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
sub SQL_CHK_3430_BINGOIDALLGROUPBINGOIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3430.".MEMBID ";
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
#	引数 IN   $PistrBINGO  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3430_BINGOIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGOSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".DATAFLG <>30";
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
#	引数 IN   $PistrBINGO  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3430_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGOSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_3430.".BINGOID desc ";

	$ls_sql1 = $ls_sql1." limit 5 ";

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
#	引数 IN   $PistrBINGO  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_3430_BINGOIDMEMBIDBINGOSU {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3430.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGOSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".LCLINE4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".BINGO3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3430.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3430;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".BINGOSU = ".$PistrBINGOSU."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3430.".DATAFLG <>30";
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
sub SQL_INS_3430_BINGOIDMEMBID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3430."(";
	$query = $query."BINGOID";
	$query = $query.",MEMBID";
	$query = $query.",FIDKITAIGP";
	$query = $query.",BINGOSU";
	$query = $query.",LCLINE1 ";
	$query = $query.",LCLINE2 ";
	$query = $query.",LCLINE3 ";
	$query = $query.",LCLINE4 ";
	$query = $query.",BINGO1 ";
	$query = $query.",BINGO2 ";
	$query = $query.",BINGO3 ";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$BingoID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Fidkitaigp."'";
	$query = $query.",'".$Bingosu."'";
	$query = $query.",'".$Lcline1get."'";
	$query = $query.",'".$Lcline2get."'";
	$query = $query.",'".$Lcline3get."'";
	$query = $query.",'".$Lcline4get."'";
	$query = $query.",'".$Bingo1."'";
	$query = $query.",'".$Bingo2."'";
	$query = $query.",'".$Bingo3."'";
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
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDFIDKITAIGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."FIDKITAIGP = '".$Fidkitaigp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDBINGOSU {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."BINGOSU = '".$Bingosu."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;



##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDLCLINE1LCLINE2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."LCLINE1 = '".$Lcline1get."'";
	$query = $query.",LCLINE2 = '".$Lcline2get."'";
	$query = $query.",LCLINE3 = '".$Lcline3get."'";
	$query = $query.",LCLINE4 = '".$Lcline4get."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDBINGO1 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."BINGO1 = '".$Bingo1."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDBINGO2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."BINGO2 = '".$Bingo2."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_3430_BINGOIDBINGO3 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3430." set ";
	$query = $query."BINGO3 = '".$Bingo3."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_3430_BINGOIDMEMBID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3430."  ";
	$query = $query." where ".$PCTABLE_3430.".BINGOID = ".$PistrBINGOID."";
	#$query = $query." and ".$PCTABLE_3430.".FID = ".$PistrFID."";
	$query = $query." and ".$PCTABLE_3430.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3430.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

