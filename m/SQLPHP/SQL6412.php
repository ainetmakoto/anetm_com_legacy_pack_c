<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6412_ADJANRUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6412.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6412.".ADJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6412.".ADJANRUID = ".$PistrADJANRUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6412.".DATAFLG <>30";
	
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
function SQL_CHK_6412_ADJANRUIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6412.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6412.".ADJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6412.".ADJANRUNAM ";
	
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
function SQL_CHK_6412_ADJANRUIDALLORDERADJANRUID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6412.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6412.".ADJANRUNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6412;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6412.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6412.".ADJANRUID ";
	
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
function SQL_INS_6412_ADJANRUID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6412."(";
	$query = $query."ADJANRUID";
	$query = $query.",ADJANRUNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$AdjanruID."";
	$query = $query.",'".$Adjanrunam."'";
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
//	引数 IN   $PistrADJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6412_ADJANRUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6412." set ";
	$query = $query."ADJANRUNAM = '".$Adjanrunam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6412.".ADJANRUID = ".$PistrADJANRUID."";
	$query = $query." and ".$PCTABLE_6412.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrADJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6412_ADJANRUID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6412." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6412.".ADJANRUID = ".$PistrADJANRUID."";
	$query = $query." and ".$PCTABLE_6412.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
