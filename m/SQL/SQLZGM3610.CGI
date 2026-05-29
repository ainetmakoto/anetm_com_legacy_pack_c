#!/usr/local/bin/perl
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
sub SQL_CHK_ZGM3610_PGMID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ZGM3610.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".MAXHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".STAGEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".QUIZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ZGM3610;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ZGM3610.".PGMID = ".$PistrPGMID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ZGM3610.".DATAFLG <>30";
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
sub SQL_CHK_ZGM3610_PGMIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ZGM3610.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".MAXHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".STAGEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".QUIZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ZGM3610;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ZGM3610.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".PGMID desc";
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
sub SQL_CHK_ZGM3610_PGMIDDESC1 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ZGM3610.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".MAXHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".STAGEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".QUIZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ZGM3610;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ZGM3610.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ZGM3610.".PGMID desc limit 1";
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
sub SQL_CHK_ZGM3610_PGMIDALLORDERPGMID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ZGM3610.".PGMID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".MAXHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".STAGEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".QUIZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ZGM3610.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ZGM3610;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ZGM3610.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3010.".PGMID ";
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
sub SQL_INS_ZGM3610_PGMID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_ZGM3610."(";
	$query = $query."PGMID";
	$query = $query.",MAXHCNT";
	$query = $query.",STAGEID";
	$query = $query.",QUIZID";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$PgmID."";
	$query = $query.",'".$Maxhcnt."'";
	$query = $query.",'".$StageID."'";
	$query = $query.",'".$QuizID."'";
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
sub SQL_UPD_ZGM3610_PGMIDHCNT {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ZGM3610." set ";
	$query = $query."MAXHCNT = '".$Maxhcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ZGM3610.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_ZGM3610.".DATAFLG <>30";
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
sub SQL_DEL_ZGM3610_PGMID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_ZGM3610."  ";
	$query = $query." where ".$PCTABLE_ZGM3610.".PGMID = ".$PistrPGMID."";
	$query = $query." and ".$PCTABLE_ZGM3610.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

