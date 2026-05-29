#!/usr/local/bin/perl
##########################################
#  問題回答統計情報を返します  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2030_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2030.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2030.".HIT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2030.".TTLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2030.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2030.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MONSYUID = ".$PCTABLE_2030.".MONSYUID";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MAKMEMBID = ".$PCTABLE_2030.".MAKMEMBID";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '0002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2030.".HIT desc";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  問題回答統計情報を返します  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2030_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2030.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2030.".HIT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2030.".TTLPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2030;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_2030.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2030.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2030.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  ＷＥＢテスト統計  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_2030_WEBSELTKY {

#初期化
$intRet = 1;


	#データチェック
	$query = " insert into ".$PCTABLE_2030."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",HIT";
	$query = $query.",TTLPOINT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.","."1"."";
	$query = $query.",".$ALLPoint."";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);

$intRet = 0;

}
1;




##########################################
#  ＷＥＢテスト統計更新  1999.11.22
#
#	引数 IN   $PistrOSUSUMESEMIID	更新するセミナーＩＤ（おすすめマスタ専用ＩＤ）
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_2030_WEBSELTKY  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_2030." set ";
	$query = $query."HIT = ".$Hit;
	$query = $query." ,TTLPOINT = ".$WAllpoint;
	$query = $query." ,DATAFLG = "."'"."10"."'";
	$query = $query." ,TRKYMD = "."'".$Trkymd."'";
	$query = $query." ,TRKTIM = "."'".$Trktim."'";

	$query = $query." where  MONSYUID = "."'".$MonsyuID."'";
	$query = $query." and  MAKMEMBID = "."'".$MakmembID."'";
	$query = $query." and DATAFLG <>'30'";
	$objDbh->do($query);



$intRet = 0;

}
1;



