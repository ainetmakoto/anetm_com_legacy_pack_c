<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrKYORI  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_3120_KYORIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3120.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3120.".KYORINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3120.".KYORIID = ".$PistrKYORIID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3120.".DATAFLG <>30";
	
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
function SQL_CHK_3120_KYORIIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3120.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3120.".KYORINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3120.".KYORINAM ";
	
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
function SQL_CHK_3120_KYORIIDALLORDERKYORIID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3120.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3120.".KYORINAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3120.".KYORIID ";
	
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
function SQL_INS_3120_KYORIID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_3120."(";
	$query = $query."KYORIID";
	$query = $query.",KYORINAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$KyoriID."";
	$query = $query.",'".$Kyorinam."'";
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
//	引数 IN   $PistrKYORI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3120_KYORIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3120." set ";
	$query = $query."KYORINAM = '".$Kyorinam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3120.".KYORIID = ".$PistrKYORIID."";
	$query = $query." and ".$PCTABLE_3120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrKYORI	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_3120_KYORIID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3120." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3120.".KYORIID = ".$PistrKYORIID."";
	$query = $query." and ".$PCTABLE_3120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
