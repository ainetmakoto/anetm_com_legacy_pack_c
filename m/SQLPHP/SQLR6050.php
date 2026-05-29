<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  メンバーのポイント総数  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6050_SUMMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_R6050.".GETGP) AS SUMGETGP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6050;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6050.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6050.".MEMBID = '".$PistrMEMBID."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  メンバーのポイント総数  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6050_SUMMEMBIDMEMBIDTRKYM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_R6050.".GETGP) AS SUMGETGP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6050;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6050.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6050.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6050.".TRKYMD like '".$PistrTRKYM."%'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}








////////////////////////////////////////////////////////////////////////////////////
//  メンバーのポイントランキング  2000.04.23
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6050_SUMRANK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6050.".MEMBID ";
	$ls_sql1 = $ls_sql1.","."SUM(".$PCTABLE_R6050.".GETGP) AS SUMGETGP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6050;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6050.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." group by SUMGETGP desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6050.".MEMBID desc ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  メンバーのポイントランキング  2000.04.23
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6050_SUMRANKKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6050.".MEMBID ";
	$ls_sql1 = $ls_sql1.","."SUM(".$PCTABLE_R6050.".GETGP) AS SUMGETGP ";
	$ls_sql1 = $ls_sql1.","."COUNT(*) AS COUNTGETGP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6050;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6050.".DATAFLG <>'30'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
		$ls_sql1 = $ls_sql1." group by SUMGETGP desc ";
		$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6050.".MEMBID desc ";
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}

	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  ポイント追加  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_R6050_GETGP() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6050."(";
	$query = $query."MEMBID";
	$query = $query.",GETGP";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",".$Getgpf."";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  ポイント追加  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_R6050_GETGPGPKBN() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6050."(";
	$query = $query."MEMBID";
	$query = $query.",GETGP";
	$query = $query.",GPKBN";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",".$Getgpf."";
	$query = $query.",".$Gpkbn."";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}












////////////////////////////////////////////////////////////////////////////////////
//  ポイントの更新  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6050_GETGP() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6050." set ";
	$query = $query."GETGP = ".$Getgpf."";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6050.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6050.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  ポイント対象者の更新  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  統合のみに利用する
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6050_TMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6050." set ";
	$query = $query."MEMBID = '".$TMembID."'";
	$query = $query.",DATAFLG = '"."10"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6050.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6050.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  ポイント対象者の更新  2000.01.03
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  統合のみに利用する
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_R6050_KENSAK() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_R6050;
	$query = $query." where ".$PCTABLE_R6050.".DATAFLG <>'30'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$query = $query." and ".$PistrKENSAK;
	return $result; 
}
$result = mysql_query($query);


$intRet = 0;

return $result; 
}






?>
