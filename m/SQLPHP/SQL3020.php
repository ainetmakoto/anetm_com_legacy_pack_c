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
function SQL_CHK_3020_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3020.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3020;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_3020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_3020.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3020.".TRKTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}






////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrKEIBALACEID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_3020_KEIBALACEID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3020.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3020.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3020.".KEIBALACEID = '".$PistrKEIBALACEID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3020.".DATAFLG <>'30'";
	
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
function SQL_INS_3020_KEIBALACEID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_3020."(";
	$query = $query."KEIBALACEID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$KeibalaceID."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}












////////////////////////////////////////////////////////////////////////////////////
//  登録区分の更新  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3020_KEIBALACEID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3020." set ";
	$query = $query."KEIBALACEID = '".$KeibalaceID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	//$query = $query." where ".$PCTABLE_3020.".KEIBALACEID = '".$KeibalaceID."'";
	//$query = $query." and ".$PCTABLE_3020.".DATAFLG <>'30'";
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
function SQL_DEL_3020_KEIBALACEID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3020." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3020.".KEIBALACEID = '".$KeibalaceID."'";
	$query = $query." and ".$PCTABLE_3020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
