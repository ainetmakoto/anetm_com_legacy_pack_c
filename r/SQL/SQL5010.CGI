#!/usr/local/bin/perl
##########################################
#  システム情報を返します  2000.03.02
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_5010_SYS {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5010.".ACSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5010.".ACSYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5010.".ACSTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5010.".FROMURL ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5010;


	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  システムテーブルに追加  2000.03.02
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_5010_SYS {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_5010."(";
	$query = $query."ACSCNT";
	$query = $query.",ACSYMD";
	$query = $query.",ACSTIM";
	$query = $query.",FROMURL";
	$query = $query.") VALUES (";
	$query = $query."".$Acscnt."";
	$query = $query.",'".$Acsymd."'";
	$query = $query.",'".$Acstim."'";
	$query = $query.",'".$Fromurlnam."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  システム更新  2000.03.02
#
#	引数 IN   $PistrODERID	更新するオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_5010_SYS  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_5010." set ";
	$query = $query."ACSCNT = ".$Acscnt."";
	$query = $query.","."ACSYMD = '".$Acsymd."'";
	$query = $query.","."ACSTIM = '".$Acstim."'";
	$query = $query.","."FROMURL = '".$Fromurlnam."'";
	$objDbh->do($query);



$intRet = 0;

}
1;





##########################################
#  システムテーブルから削除  2000.03.02
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_5010_SYS {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_5010;
	$objDbh->do($query);

$intRet = 0;

}
1;
