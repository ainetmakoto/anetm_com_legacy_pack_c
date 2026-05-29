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
sub SQL_CHK_UEM6080_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".EMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_UEM6080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_UEM6080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_UEM6080.".NKYTIM ";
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
sub SQL_CHK_UEM6080_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".EMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_UEM6080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_UEM6080.".DATAFLG <>'30'";
	if (sub_p16strlength($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

###MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_UEM6080.".NKYYMD ";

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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_UEM6080_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".EMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_UEM6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_UEM6080.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_UEM6080.".DATAFLG <>'30'";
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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_UEM6080_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".EMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_UEM6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_UEM6080.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_UEM6080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_UEM6080.".NKYYMD ";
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
sub SQL_CHK_UEM6080_MEMBIDYMDTIM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_UEM6080.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".EMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".SPDURL2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_UEM6080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_UEM6080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_UEM6080.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_UEM6080.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_UEM6080.".TRKTIM desc";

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
sub SQL_INS_UEM6080_ODERID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_UEM6080."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",EMSUBJECT";
	$query = $query.",SPDURL1 ";
	$query = $query.",SPDURL2 ";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Emsubject."'";
	$query = $query.",'".$Spdurl1."'";
	$query = $query.",'".$Spdurl2."'";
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
sub SQL_UPD_UEM6080_ODERID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_UEM6080." set ";
	$query = $query."EMSUBJECT = '".$Emsubject."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	$query = $query." where ".$PCTABLE_UEM6080.".ODERID = '".$PistrODERID."'";
	$query = $query." and ".$PCTABLE_UEM6080.".DATAFLG <>'30'";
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
sub SQL_DEL_UEM6080_ODERID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_UEM6080;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_UEM6080.".ODERID = '".$PistrODERID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_UEM6080_NKYYMD {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_UEM6080;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_UEM6080.".NKYYMD < '".$PistrNKYYMD."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


