<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrKEIBALACE  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_3030_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3030.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMALVID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMACONID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAJYUNI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMASOU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMARAND ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3030;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3030.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3030.".UMAID = ".$PistrUMAID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3030.".DATAFLG <>30";
	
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
function SQL_CHK_3030_KEIBALACEIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3030.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMALVID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMACONID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAJYUNI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMASOU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMARAND ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3030;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3030.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3030.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3030.".UMASOU desc ";
	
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
function SQL_CHK_3030_KEIBALACEIDALLORDERKEIBALACEID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3030.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAWIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMALVID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMACONID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAJYUNI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIOZ2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMASOU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".UMARAND ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3030.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3030;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3030.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3030.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3030.".UMAID ";
	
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
function SQL_INS_3030_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3030."(";
	$query = $query."KEIBALACEID";
	$query = $query.",UMAID";
	$query = $query.",UMAWIN";
	$query = $query.",UMATYPEID";
	$query = $query.",UMALVID";
	$query = $query.",UMACONID";
	$query = $query.",UMAJYUNI";
	$query = $query.",UMAKITAISU";
	$query = $query.",UMAKITAIOZ";
	$query = $query.",UMAKITAIOZ2";
	$query = $query.",UMAKITAIGP";
	$query = $query.",UMASOU";
	$query = $query.",UMARAND";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$KeibalaceID."";
	$query = $query.",'".$UmaID."'";
	$query = $query.",'".$Umawin."'";
	$query = $query.",'".$UmatypeID."'";
	$query = $query.",'".$UmalvID."'";
	$query = $query.",'".$UmaconID."'";
	$query = $query.",'".$Umajyuni."'";
	$query = $query.",'".$Umakitaisu."'";
	$query = $query.",'".$Umakitaioz."'";
	$query = $query.",'".$Umakitaioz2."'";
	$query = $query.",'".$Umakitaigp."'";
	$query = $query.",'".$Umasou."'";
	$query = $query.",'".$Umarand."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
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
//	引数 IN   $PistrKEIBALACE	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3030_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3030." set ";
	$query = $query."UMAWIN = '".$Umawin."'";
	$query = $query.",UMATYPEID = '".$UmatypeID."'";
	$query = $query.",UMALVID = '".$UmalvID."'";
	$query = $query.",UMACONID = '".$UmaconID."'";
	$query = $query.",UMAJYUNI = '".$Umajyuni."'";
	$query = $query.",UMAKITAISU = '".$Umakitaisu."'";
	$query = $query.",UMAKITAIOZ = '".$Umakitaioz."'";
	$query = $query.",UMAKITAIOZ2 = '".$Umakitaioz2."'";
	$query = $query.",UMAKITAIGP = '".$Umakitaigp."'";
	$query = $query.",UMASOU = '".$Umasou."'";
	$query = $query.",UMARAND = '".$Umarand."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3030.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3030.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3030.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrKEIBALACE	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_3030_KEIBALACEID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3030." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3030.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3030.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
