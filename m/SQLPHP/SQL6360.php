<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADRKEN  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6360_ARIDADRKENIDJYUSYOID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".ARID = ".$PistrARID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".ADRKENID = ".$PistrADRKENID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".JYUSYOID = ".$PistrJYUSYOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADRKEN  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6360_ARID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".ARID = ".$PistrARID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".JYUSYOID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADRKEN  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6360_ARIDGROUPADRKENID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".ARID = ".$PistrARID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADRKEN  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6360_ADRKENID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".ADRKENID = ".$PistrADRKENID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".JYUSYOID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADRKEN  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6360_JYUSYOID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".JYUSYOID = ".$PistrJYUSYOID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".JYUSYOID ";
	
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
function SQL_CHK_6360_ADRKENIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".JYUSYOID ";
	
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
function SQL_CHK_6360_ADRKENIDALLORDERADRKENID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6360.".JYUSYOID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6360;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6360.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6360.".ARID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".ADRKENID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6360.".JYUSYOID ";
	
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
function SQL_INS_6360_ADRKENID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_6360."(";
	$query = $query."ADRKENID";
	$query = $query.",ARID";
	$query = $query.",JYUSYOID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$AdrkenID."";
	$query = $query.",".$ArID."";
	$query = $query.",".$JyusyoID."";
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
//	引数 IN   $PistrADRKEN	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6360_ADRKENID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6360." set ";
	$query = $query."ARID = '".$ArID."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",JYUSYOID = '".$JyusyoID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6360.".ARID = ".$PistrARID."";
	$query = $query." and ".$PCTABLE_6360.".ADRKENID = ".$PistrADRKENID."";
	$query = $query." and ".$PCTABLE_6360.".JYUSYOID = ".$PistrJYUSYOID."";
	$query = $query." and ".$PCTABLE_6360.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrADRKEN	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6360_ADRKENID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6360." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6360.".ARID = ".$PistrARID."";
	$query = $query." and ".$PCTABLE_6360.".ADRKENID = ".$PistrADRKENID."";
	$query = $query." and ".$PCTABLE_6360.".JYUSYOID = ".$PistrJYUSYOID."";
	$query = $query." and ".$PCTABLE_6360.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
