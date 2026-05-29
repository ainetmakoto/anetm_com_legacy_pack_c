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
function SQL_CHK_6013_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6013.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6013;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6013.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6013.".DATAFLG <>30";
	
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
function SQL_CHK_6013_ADPMEMBIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6013.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6013;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6013.".ADPMEMBID = '".$PistrADPMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6013.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6013.".DATAFLG <>30";
	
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
function SQL_CHK_6013_ADPMEMBIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6013.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6013;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6013.".ADPMEMBID = '".$PistrADPMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6013.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6013.".MEMBID ";
	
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
function SQL_CHK_6013_MEMBIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6013.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6013.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6013;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6013.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6013.".MEMBID ";
	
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
function SQL_INS_6013_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6013."(";
	$query = $query."MEMBID";
	$query = $query.",ADPMEMBID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$AdpmembID."'";
	$query = $query.",'"."10"."'";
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
function SQL_UPD_6013_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6013." set ";
	$query = $query."ADPMEMBID = '".$AdpmembID."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6013.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6013.".DATAFLG <>30";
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
function SQL_DEL_6013_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_6013." ";
	$query = $query." where ".$PCTABLE_6013.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6013.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
