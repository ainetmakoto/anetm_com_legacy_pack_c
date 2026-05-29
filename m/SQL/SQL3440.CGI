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
sub SQL_CHK_3440_BINGOIDFID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".FID = ".$PistrFID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_CHK_3440_BINGOIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3440.".FID ";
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
sub SQL_CHK_3440_BINGOIDALLORDERBINGOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3440.".FID ";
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
sub SQL_CHK_3440_BINGOIDALLGROUPBINGOIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3440.".MEMBID ";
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
sub SQL_CHK_3440_BINGOIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3440.".FID ";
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
sub SQL_CHK_3440_BINGOIDMEMBIDFID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".FID = ".$PistrFID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPEN {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".FIDH = '".$PistrFIDH."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPENLIST {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDH ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".FIDH = '".$PistrFIDH."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3440.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3440.".TRKTIM ";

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
sub SQL_CHK_3440_BINGOIDMEMBIDFIDNCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3440.".FIDN ";
	$ls_sql1 = $ls_sql1.",COUNT(*) AS C1 ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3440;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3440.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_3440.".BINGOID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3440.".FIDN ";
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
sub SQL_INS_3440_BINGOIDFID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3440."(";
	$query = $query."BINGOID";
	$query = $query.",MEMBID";
	$query = $query.",FID";
	$query = $query.",FIDN";
	$query = $query.",FIDH";
	$query = $query.",FIDKITAIGP";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$BingoID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$FID."'";
	$query = $query.",'".$Fidn."'";
	$query = $query.",'".$Fidh."'";
	$query = $query.",'".$Fidkitaigp."'";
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
sub SQL_UPD_3440_BINGOIDFID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3440." set ";
	$query = $query."FIDKITAIGP = '".$Fidkitaigp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3440.".FID = ".$PistrFID."";
	$query = $query." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_UPD_3440_BINGOIDFIDH {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3440." set ";
	$query = $query."FIDH = '".$Fidh."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3440.".FIDN = '".$PistrFIDN."'";
	$query = $query." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_DEL_3440_BINGOID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3440."  ";
	$query = $query." where ".$PCTABLE_3440.".BINGOID = ".$PistrBINGOID."";
	#$query = $query." and ".$PCTABLE_3440.".FID = ".$PistrFID."";
	$query = $query." and ".$PCTABLE_3440.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3440.".DATAFLG <>30";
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
sub SQL_DEL_3440_BINGOIDOLD  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3440."  ";
	$query = $query." where ".$PCTABLE_3440.".BINGOID <= ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3440.".MEMBID <> '000000000M'";
	$objDbh->do($query);



$intRet = 0;

}
1;

