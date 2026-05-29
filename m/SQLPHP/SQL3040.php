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
function SQL_CHK_3040_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".UMAID = ".$PistrUMAID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".DATAFLG <>30";
	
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
function SQL_CHK_3040_KEIBALACEIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3040.".UMAID ";
	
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
function SQL_CHK_3040_KEIBALACEIDALLORDERKEIBALACEID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3040.".UMAID ";
	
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
function SQL_CHK_3040_KEIBALACEIDALLGROUPKEIBALACEIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_3040.".MEMBID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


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
function SQL_CHK_3040_KEIBALACEIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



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
function SQL_CHK_3040_KEIBALACEIDMEMBIDUMAID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3040.".KEIBALACEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".UMAKITAIGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3040.".NKYTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".UMAID = ".$PistrUMAID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3040.".DATAFLG <>30";
	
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
function SQL_INS_3040_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3040."(";
	$query = $query."KEIBALACEID";
	$query = $query.",MEMBID";
	$query = $query.",UMAID";
	$query = $query.",UMAKITAIGP";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$KeibalaceID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$UmaID."'";
	$query = $query.",'".$Umakitaigp."'";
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
function SQL_UPD_3040_KEIBALACEIDUMAID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3040." set ";
	$query = $query."UMAKITAIGP = '".$Umakitaigp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3040.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3040.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3040.".DATAFLG <>30";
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
function SQL_DEL_3040_KEIBALACEID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3040."  ";
	$query = $query." where ".$PCTABLE_3040.".KEIBALACEID = ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3040.".UMAID = ".$PistrUMAID."";
	$query = $query." and ".$PCTABLE_3040.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_3040.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrBINGO	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_3040_KEIBALACEIDOLD() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_3040."  ";
	$query = $query." where ".$PCTABLE_3040.".KEIBALACEID <= ".$PistrKEIBALACEID."";
	$query = $query." and ".$PCTABLE_3040.".MEMBID <> '000000000M'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
