#!/usr/local/bin/perl
##########################################
#  リクエステムポイントオーダーＩＤのすべて  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_IM6019_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  リクエステムポイントオーダーＩＤのＭＡＸ値  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_IM6019_MAXODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_IM6019.".ODERID) AS MAXODERID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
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
sub SQL_CHK_IM6019_MEMBIDYMDTIM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".OLDEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".NEWEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_IM6019.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_IM6019.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_IM6019.".TRKTIM desc";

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
sub SQL_CHK_IM6019_MEMBIDYMDTIMMADA {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".OLDEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".NEWEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_IM6019.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_IM6019.".MOSTS = ".$PCMOFLG_01;
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_IM6019.".MOSTS = ".$PCMOFLG_02;
	$ls_sql1 = $ls_sql1." ) ";


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_IM6019.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_IM6019.".TRKTIM desc";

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
sub SQL_CHK_IM6019_MEMBIDYMDTIMMIHARAI {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".OLDEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".NEWEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_IM6019.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_IM6019.".MOSTS = ".$PCMOFLG_01;


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_IM6019.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_IM6019.".TRKTIM desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  請求中を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_IM6019_MEMBIDYMDTIMSEIKYUTYU {

#初期化
$intRet = 1;


	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".OLDEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".NEWEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_IM6019.".MOSTS = ".$PCMOFLG_02;


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_IM6019.".SQYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_IM6019.".SQYMD desc";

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
sub SQL_CHK_IM6019_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_IM6019.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".OLDEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".NEWEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_IM6019.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_IM6019;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_IM6019.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_IM6019.".ODERID ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムポイントオーダーテーブルに追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_IM6019_ODERID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_IM6019."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",OLDEMAIL";
	$query = $query.",NEWEMAIL";
	$query = $query.",MOSTS";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Oldemail."'";
	$query = $query.",'".$Newemail."'";
	$query = $query.",'".$Mosts."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;








##########################################
#  支払い更新  2000.06.11
#
#	引数 IN   $PistrODERID	更新するオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  支払済みにする
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_IM6019_HASSOUZUMI  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_IM6019." set ";
	$query = $query." MOSTS = ".$Mosts."";
	$query = $query." where ".$PCTABLE_IM6019.".ODERID = '".$PistrODERID."'";
	$query = $query." and ".$PCTABLE_IM6019.".MOSTS = '".$PistrMOSTS."'";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  リクエステムポイントオーダーテーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_IM6019_ODERID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_IM6019;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_IM6019.".ODERID = '".$PistrODERID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;



##########################################
#  リクエステムポイントオーダーテーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_IM6019_TRKYMD {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_IM6019;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_IM6019.".TRKYMD <= '".$PistrTRKYMD."'";
	$objDbh->do($query);

$intRet = 0;

}
1;
