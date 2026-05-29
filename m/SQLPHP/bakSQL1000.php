<?php

////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrODERSTS  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_1000_ODERSTS (){

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_1000.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSJNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSENAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_1000.".ODERSTS = ".$PistrODERSTS."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_1000.".DATAFLG <>30";


$intRet = $reccount;

	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}

////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_1000_ODERSTSALL (){

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_1000.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSJNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSENAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_1000.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_1000.".ODERSTSJNAM ";


$intRet = $reccount;

	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}

////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_1000_ODERSTSALLORDERODERSTS (){

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_1000.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSJNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_1000.".ODERSTSENAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_1000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_1000.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_1000.".ODERSTS ";

$intRet = $reccount;

	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスマスタ追加  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_1000_ODERSTS (){

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_1000."(";
	$query = $query."ODERSTS";
	$query = $query.",ODERSTSJNAM";
	$query = $query.",ODERSTSENAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$Odersts."";
	$query = $query.",'".$Oderstsjnam."'";
	$query = $query.",'".$Oderstsenam."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";


$intRet = 0;

	$result = mysql_query($query);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrODERSTS	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_1000_ODERSTS  (){

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_1000." set ";
	$query = $query."ODERSTS = '".$Odersts."'";
	$query = $query.",ODERSTSJNAM = '".$Oderstsjnam."'";
	$query = $query.",ODERSTSENAM = '".$Oderstsenam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_1000.".ODERSTS = ".$PistrODERSTS."";
	$query = $query." and ".$PCTABLE_1000.".DATAFLG <>30";



$intRet = 0;

	$result = mysql_query($query);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrODERSTS	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_1000_ODERSTS  (){

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_1000." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_1000.".ODERSTS = ".$PistrODERSTS."";
	$query = $query." and ".$PCTABLE_1000.".DATAFLG <>30";



$intRet = 0;

	$result = mysql_query($query);
	//件数の獲得
	$reccount = mysql_num_rows($result);

	return $result;

}

?>
