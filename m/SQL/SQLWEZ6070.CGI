#!/usr/local/bin/perl
##########################################
#  メンバー一覧  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6070.".NKYTIM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;





##########################################
#  メンバー一覧  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

###MYCHOISでは、重なりが発生するため、TENKIURLIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6070.".NKYYMD ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrTENKIURLID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_TENKIURLID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrTENKIURLID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_TENKIURLIDSTRYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrTENKIURLID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_TENKIURLIDSTRYMDIJYO {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".STRYMD >= '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";

	if (length($PistrLIMIT) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." limit ".$PistrLIMIT;
	}

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6070.".STRYMD ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrTENKIURLID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_STRYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6070.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6070.".NKYYMD ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムポイントオーダー登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_WEZ6070_STRYMDYMDTIM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6070.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YASUMIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".WATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".HARE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KUMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".AME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".YUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".OTHER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KION ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".KOSUI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6070.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6070;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_WEZ6070.".STRYMD = '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_WEZ6070.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6070.".TRKTIM desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバー追加  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_WEZ6070_TENKIURLIDSTRYMD {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_WEZ6070."(";
	$query = $query."TENKIURLID";
	$query = $query.",STRYMD";
	$query = $query.",YASUMIID";
	$query = $query.",WATID";
	$query = $query.",HARE";
	$query = $query.",KUMO";
	$query = $query.",AME";
	$query = $query.",YUKI";
	$query = $query.",OTHER";
	$query = $query.",KION";
	$query = $query.",KOSUI";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$TenkiurlID."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'".$YasumiID."'";
	$query = $query.",'".$WatID."'";
	$query = $query.",'".$Hare."'";
	$query = $query.",'".$Kumo."'";
	$query = $query.",'".$Ame."'";
	$query = $query.",'".$Yuki."'";
	$query = $query.",'".$Other."'";
	$query = $query.",'".$Kion."'";
	$query = $query.",'".$Kosui."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;



##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_WEZ6070_TENKIURLIDSTRYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_WEZ6070." set ";
	$query = $query."YASUMIID = '".$YasumiID."'";
	$query = $query.",WATID = '".$WatID."'";
	$query = $query.",HARE = '".$Hare."'";
	$query = $query.",KUMO = '".$Kumo."'";
	$query = $query.",AME = '".$Ame."'";
	$query = $query.",YUKI = '".$Yuki."'";
	$query = $query.",OTHER = '".$Other."'";
	$query = $query.",KION = '".$Kion."'";
	$query = $query.",KOSUI = '".$Kosui."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	$query = $query." where ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$query = $query." and ".$PCTABLE_WEZ6070.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_WEZ6070.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;








##########################################
#  メンバーの削除  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_WEZ6070_TENKIURLID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_WEZ6070;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  メンバーの削除  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_WEZ6070_TENKIURLIDSTRYMD {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_WEZ6070;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_WEZ6070.".TENKIURLID = '".$PistrTENKIURLID."'";
	$query = $query." and ".$PCTABLE_WEZ6070.".STRYMD = '".$PistrSTRYMD."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


