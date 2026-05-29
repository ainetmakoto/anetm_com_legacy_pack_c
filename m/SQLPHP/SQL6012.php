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
function SQL_CHK_6012_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6012.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".REMOTE_ADDR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".HTTP_REFERER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".HTTP_USER_AGENT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6012;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6012.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6012.".DATAFLG <>30";
	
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
function SQL_CHK_6012_MEMBIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6012.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".REMOTE_ADDR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".HTTP_REFERER ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".HTTP_USER_AGENT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6012.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6012;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6012.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6012.".MEMBID ";
	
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
function SQL_INS_6012_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6012."(";
	$query = $query."MEMBID";
	$query = $query.",REMOTE_ADDR";
	$query = $query.",HTTP_REFERER";
	$query = $query.",HTTP_USER_AGENT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Remote_addr."'";
	$query = $query.",'".$Http_referer."'";
	$query = $query.",'".$Http_user_agent."'";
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
function SQL_UPD_6012_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6012." set ";
	$query = $query."REMOTE_ADDR = '".$Remote_addr."'";
	$query = $query.",HTTP_REFERER = '".$Http_referer."'";
	$query = $query.",HTTP_USER_AGENT = '".$Http_user_agent."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6012.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6012.".DATAFLG <>30";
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
function SQL_DEL_6012_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_6012." ";
	$query = $query." where ".$PCTABLE_6012.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6012.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
