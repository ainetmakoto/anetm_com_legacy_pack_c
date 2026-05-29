<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrNENDAI  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6250_NENDAIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6250.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6250.".NENDAINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6250;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6250.".NENDAIID = ".$PistrNENDAIID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6250.".DATAFLG <>30";
	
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
function SQL_CHK_6250_NENDAIIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6250.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6250.".NENDAINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6250;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6250.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6250.".NENDAINAM ";
	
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
function SQL_CHK_6250_NENDAIIDALLORDERNENDAIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6250.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6250.".NENDAINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6250;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6250.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6250.".NENDAIID ";
	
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
function SQL_INS_6250_NENDAIID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6250."(";
	$query = $query."NENDAIID";
	$query = $query.",NENDAINAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$NendaiID."";
	$query = $query.",'".$Nendainam."'";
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
//	引数 IN   $PistrNENDAI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6250_NENDAIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6250." set ";
	$query = $query."NENDAINAM = '".$Nendainam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6250.".NENDAIID = ".$PistrNENDAIID."";
	$query = $query." and ".$PCTABLE_6250.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrNENDAI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6250_NENDAIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6250." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6250.".NENDAIID = ".$PistrNENDAIID."";
	$query = $query." and ".$PCTABLE_6250.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
