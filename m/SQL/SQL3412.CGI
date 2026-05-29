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
sub SQL_CHK_3412_BINGOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3412.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F5 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F6 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F7 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F8 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F9 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F10 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F11 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F12 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F13 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F14 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F15 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3412.".BINGOID = ".$PistrBINGOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3412.".DATAFLG <>30";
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
sub SQL_CHK_3412_BINGOIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3412.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F5 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F6 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F7 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F8 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F9 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F10 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F11 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F12 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F13 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F14 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F15 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".BINGOID desc";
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
sub SQL_CHK_3412_BINGOIDDESC1 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3412.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F5 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F6 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F7 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F8 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F9 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F10 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F11 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F12 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F13 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F14 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F15 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3412.".BINGOID desc limit 1";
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
sub SQL_CHK_3412_BINGOIDDESC2 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3412.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F5 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F6 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F7 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F8 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F9 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F10 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F11 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F12 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F13 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F14 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F15 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3412.".BINGOID desc limit 2";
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
sub SQL_CHK_3412_BINGOIDALLORDERBINGOID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3412.".BINGOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F4 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F5 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F6 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F7 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F8 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F9 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F10 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F11 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F12 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F13 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F14 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".F15 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3412.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".BINGOID ";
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
sub SQL_INS_3412_BINGOID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3412."(";
	$query = $query."BINGOID";
	$query = $query.",F1 ";
	$query = $query.",F2 ";
	$query = $query.",F3 ";
	$query = $query.",F4 ";
	$query = $query.",F5 ";
	$query = $query.",F6 ";
	$query = $query.",F7 ";
	$query = $query.",F8 ";
	$query = $query.",F9 ";
	$query = $query.",F10 ";
	$query = $query.",F11 ";
	$query = $query.",F12 ";
	$query = $query.",F13 ";
	$query = $query.",F14 ";
	$query = $query.",F15 ";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$BingoID."";
	$query = $query.",'".$TyusenF1."'";
	$query = $query.",'".$TyusenF2."'";
	$query = $query.",'".$TyusenF3."'";
	$query = $query.",'".$TyusenF4."'";
	$query = $query.",'".$TyusenF5."'";
	$query = $query.",'".$TyusenF6."'";
	$query = $query.",'".$TyusenF7."'";
	$query = $query.",'".$TyusenF8."'";
	$query = $query.",'".$TyusenF9."'";
	$query = $query.",'".$TyusenF10."'";
	$query = $query.",'".$TyusenF11."'";
	$query = $query.",'".$TyusenF12."'";
	$query = $query.",'".$TyusenF13."'";
	$query = $query.",'".$TyusenF14."'";
	$query = $query.",'".$TyusenF15."'";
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
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_3412_BINGOID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3412."  ";
	$query = $query." where ".$PCTABLE_3412.".BINGOID = ".$PistrBINGOID."";
	$query = $query." and ".$PCTABLE_3412.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

