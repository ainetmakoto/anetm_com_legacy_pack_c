<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrKOSEI  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6260_KOSEIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6260.".KOSEIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6260.".KOSEINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6260;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6260.".KOSEIID = ".$PistrKOSEIID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6260.".DATAFLG <>30";
	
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
function SQL_CHK_6260_KOSEIIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6260.".KOSEIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6260.".KOSEINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6260;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6260.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6260.".KOSEINAM ";
	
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
function SQL_CHK_6260_KOSEIIDALLORDERKOSEIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6260.".KOSEIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6260.".KOSEINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6260;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6260.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6260.".KOSEIID ";
	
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
function SQL_INS_6260_KOSEIID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6260."(";
	$query = $query."KOSEIID";
	$query = $query.",KOSEINAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$KoseiID."";
	$query = $query.",'".$Koseinam."'";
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
//	引数 IN   $PistrKOSEI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6260_KOSEIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6260." set ";
	$query = $query."KOSEINAM = '".$Koseinam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6260.".KOSEIID = ".$PistrKOSEIID."";
	$query = $query." and ".$PCTABLE_6260.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrKOSEI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6260_KOSEIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6260." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6260.".KOSEIID = ".$PistrKOSEIID."";
	$query = $query." and ".$PCTABLE_6260.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
