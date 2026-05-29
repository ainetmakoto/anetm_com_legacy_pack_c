<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrDTJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6411_DTJANRUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6411.".DATAFLG <>30";
	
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
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6411_DTJANRUIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6411.".DTJANRUNAM ";
	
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
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6411_DTJANRUIDALLORDERDTJANRUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6411.".DTJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6411.".DTJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6411;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6411.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6411.".DTJANRUID ";
	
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
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6411_DTJANRUID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6411."(";
	$query = $query."DTJANRUID";
	$query = $query.",DTJANRUNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$DtjanruID."";
	$query = $query.",'".$Dtjanrunam."'";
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
//	引数 IN   $PistrDTJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6411_DTJANRUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6411." set ";
	$query = $query."DTJANRUNAM = '".$Dtjanrunam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$query = $query." and ".$PCTABLE_6411.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrDTJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6411_DTJANRUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6411." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6411.".DTJANRUID = ".$PistrDTJANRUID."";
	$query = $query." and ".$PCTABLE_6411.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
