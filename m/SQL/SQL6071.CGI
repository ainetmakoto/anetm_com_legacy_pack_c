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
sub SQL_CHK_6071_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6071.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6071;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6071.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6071.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6071.".TRKTIM ";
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
sub SQL_CHK_6071_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6071.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6071.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6071;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6071.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6071.".DATAFLG <>'30'";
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
sub SQL_INS_6071_ODERID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6071."(";
	$query = $query."ODERID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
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
sub SQL_UPD_6071_ODERID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6071." set ";
	$query = $query."ODERID = '".$OderID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	#$query = $query." where ".$PCTABLE_6071.".ODERID = '".$OderID."'";
	#$query = $query." and ".$PCTABLE_6071.".DATAFLG <>'30'";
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
sub SQL_DEL_6071_ODERID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6071." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6071.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6071.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



