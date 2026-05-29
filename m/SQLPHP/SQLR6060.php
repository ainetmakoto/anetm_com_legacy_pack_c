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
function SQL_CHK_R6060_SUMMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_R6060.".GETVP) AS SUMGETVP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6060.".MEMBID = '".$PistrMEMBID."'";
	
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
function SQL_CHK_R6060_SUMRANK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6060.".MEMBID ";
	$ls_sql1 = $ls_sql1.","."SUM(".$PCTABLE_R6060.".GETVP) AS SUMGETVP ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6060;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." group by SUMGETVP desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6060.".MEMBID desc ";
	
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
function SQL_INS_R6060_GETVP() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6060."(";
	$query = $query."MEMBID";
	$query = $query.",GETVP";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",".$Getvpf."";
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
function SQL_UPD_R6060_GETVP() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6060." set ";
	$query = $query."GETVP = ".$Getvpf."";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6060.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6060.".DATAFLG <>'30'";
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
function SQL_UPD_R6060_TMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6060." set ";
	$query = $query."MEMBID = '".$TMembID."'";
	$query = $query.",DATAFLG = '"."10"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6060.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6060.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}







?>
