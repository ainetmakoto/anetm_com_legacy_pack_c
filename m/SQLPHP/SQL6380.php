<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrMONTH  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6380_MONTHID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6380.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6380.".MONTHNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6380;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6380.".MONTHID = ".$PistrMONTHID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6380.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrMONTH  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6380_MONTHNAM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6380.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6380.".MONTHNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6380;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6380.".MONTHNAM = '".$PistrMONTHNAM."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6380.".DATAFLG <>30";
	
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
function SQL_CHK_6380_MONTHIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6380.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6380.".MONTHNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6380;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6380.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6380.".MONTHNAM ";
	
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
function SQL_CHK_6380_MONTHIDALLORDERMONTHID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6380.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6380.".MONTHNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6380;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6380.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6380.".MONTHID ";
	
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
function SQL_INS_6380_MONTHID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6380."(";
	$query = $query."MONTHID";
	$query = $query.",MONTHNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$MonthID."";
	$query = $query.",'".$Monthnam."'";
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
//	引数 IN   $PistrMONTH	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6380_MONTHID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6380." set ";
	$query = $query."MONTHNAM = '".$Monthnam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6380.".MONTHID = ".$PistrMONTHID."";
	$query = $query." and ".$PCTABLE_6380.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrMONTH	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6380_MONTHID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6380." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6380.".MONTHID = ".$PistrMONTHID."";
	$query = $query." and ".$PCTABLE_6380.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
