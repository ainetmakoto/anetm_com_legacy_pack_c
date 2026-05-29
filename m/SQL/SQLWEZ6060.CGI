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
sub SQL_CHK_WEZ6060_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_WEZ6060.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6060.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6060.".NKYTIM ";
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
sub SQL_CHK_WEZ6060_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_WEZ6060.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

###MYCHOISでは、重なりが発生するため、TENKIURLIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6060.".NKYYMD ";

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
sub SQL_CHK_WEZ6060_TENKIURLID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6060;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6060.".TENKIURLID = '".$PistrTENKIURLID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6060.".DATAFLG <>'30'";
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
sub SQL_CHK_WEZ6060_ADRKENID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TENKIURLURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_WEZ6060.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_WEZ6060;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_WEZ6060.".ADRKENID = '".$PistrADRKENID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_WEZ6060.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_WEZ6060.".TENKIURLID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_WEZ6060.".NKYYMD ";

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
sub SQL_INS_WEZ6060_TENKIURLID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_WEZ6060."(";
	$query = $query."TENKIURLID";
	$query = $query.",ADRKENID";
	$query = $query.",TENKIURLNAM";
	$query = $query.",TENKIURLURL";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$TenkiurlID."'";
	$query = $query.",'".$AdrkenID."'";
	$query = $query.",'".$Tenkiurlnam."'";
	$query = $query.",'".$Tenkiurlurl."'";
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
sub SQL_UPD_WEZ6060_TENKIURLID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_WEZ6060." set ";
	$query = $query."TENKIURLNAM = '".$Tenkiurlnam."'";
	$query = $query.",TENKIURLURL = '".$Tenkiurlurl."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	$query = $query." where ".$PCTABLE_WEZ6060.".TENKIURLID = '".$PistrTENKIURLID."'";
	$query = $query." and ".$PCTABLE_WEZ6060.".DATAFLG <>'30'";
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
sub SQL_DEL_WEZ6060_TENKIURLID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_WEZ6060;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_WEZ6060.".TENKIURLID = '".$PistrTENKIURLID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;




