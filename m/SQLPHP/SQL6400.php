<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrSYOKU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6400_SYOKUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6400.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6400.".SYOKUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6400;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6400.".SYOKUID = ".$PistrSYOKUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6400.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6400_SYOKUIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6400.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6400.".SYOKUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6400;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6400.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6400.".SYOKUNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6400_SYOKUIDALLORDERSYOKUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6400.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6400.".SYOKUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6400;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6400.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6400.".SYOKUID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスマスタ追加  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6400_SYOKUID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6400."(";
	$query = $query."SYOKUID";
	$query = $query.",SYOKUNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$SyokuID."";
	$query = $query.",'".$Syokunam."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrSYOKU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6400_SYOKUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6400." set ";
	$query = $query."SYOKUNAM = '".$Syokunam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6400.".SYOKUID = ".$PistrSYOKUID."";
	$query = $query." and ".$PCTABLE_6400.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrSYOKU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6400_SYOKUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6400." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6400.".SYOKUID = ".$PistrSYOKUID."";
	$query = $query." and ".$PCTABLE_6400.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
