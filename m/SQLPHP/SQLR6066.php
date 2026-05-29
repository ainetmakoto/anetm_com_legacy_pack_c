<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  メンバー一覧  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6066_ALL() {

//初期化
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
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  メンバー一覧  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6066_ALLKENSAK() {

//初期化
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
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
/$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6066.".TRKYMD ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6066.".TRKTIM ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6066.".MEMBID ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバー一覧  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6066_MEMBID() {

//初期化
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


	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  メンバー一覧  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6066_EMAIL() {

//初期化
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


	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}








////////////////////////////////////////////////////////////////////////////////////
//  メンバー追加  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_R6066_MEMBID() {

//初期化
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
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メールを配信しながら配信日時を更新します  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6066_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6066." set ";
	$query = $query."CNT = '".$Cnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_R6066.".MEMBID = '".$MembID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メンバーの削除  1999.11.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_R6066_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from  ".$PCTABLE_R6066."  ";
	$query = $query." where ".$PCTABLE_R6066.".MEMBID = '".$MembID."'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
