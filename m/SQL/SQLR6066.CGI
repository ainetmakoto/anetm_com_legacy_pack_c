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
sub SQL_CHK_R6066_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6066.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6066;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6066.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6066.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6066.".TRKTIM ";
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
sub SQL_CHK_R6066_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6066.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6066;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6066.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6066.".TRKYMD ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6066.".TRKTIM ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6066.".MEMBID ";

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
sub SQL_CHK_R6066_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6066.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6066;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6066.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6066.".MEMBID ='".$PistrMEMBID."'";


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
sub SQL_CHK_R6066_EMAIL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6066.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6066.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6066;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6066.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6066.".EMAIL ='".$PistrEMAIL."'";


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
sub SQL_INS_R6066_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6066."(";
	$query = $query."MEMBID";
	$query = $query.",EMAIL";
	$query = $query.",CNT";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Email."'";
	$query = $query.",'1'";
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
#  メールを配信しながら配信日時を更新します  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_R6066_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6066." set ";
	$query = $query."CNT = '".$Cnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_R6066.".MEMBID = '".$MembID."'";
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
sub SQL_DEL_R6066_MEMBID {

#初期化
$intRet = 1;

	$query = " delete  from  ".$PCTABLE_R6066."  ";
	$query = $query." where ".$PCTABLE_R6066.".MEMBID = '".$MembID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;



