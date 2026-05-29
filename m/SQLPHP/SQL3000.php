<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrUMA  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_3000_UMAID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3000.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMANAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMALVID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3000.".UMAID = ".$PistrUMAID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3000.".DATAFLG <>30";
	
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
function SQL_CHK_3000_UMAIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3000.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMANAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMALVID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3000.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3000.".UMANAM ";
	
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
function SQL_CHK_3000_UMAIDALLORDERUMAID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3000.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMANAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3000.".UMALVID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3000.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3000.".UMAID ";
	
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
function SQL_INS_3000_UMAID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3000."(";
	$query = $query."UMAID";
	$query = $query.",UMANAM";
	$query = $query.",UMAWIN";
	$query = $query.",UMATYPEID";
	$query = $query.",UMALVID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$UmaID."";
	$query = $query.",'".$Umanam."'";
	$query = $query.","."0"."";
	$query = $query.",'".$UmatypeID."'";
	$query = $query.",'".$UmalvID."'";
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
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3000_UMAID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3000." set ";
	$query = $query."UMANAM = '".$Umanam."'";
	$query = $query.",UMATYPEID = '".$UmatypeID."'";
	$query = $query.",UMALVID = '".$UmatlvID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3000.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3000.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3000_UMAIDUMAWIN() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3000." set ";
	$query = $query."UMAWIN = '".$Umawin."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3000.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3000.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_3000_UMAID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3000." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3000.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3000.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
