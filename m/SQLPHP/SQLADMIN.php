<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  イベントログのチェック  2000.08.03
//
//	引数 IN   $PistrODERSTS  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADMIN_TABLESALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " show tables from $strDatabase ";

	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_S700.".ACSCGI ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_S700.".ACSNAM ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  ディスクに書き出す  1999.12.02
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  Table is full を回避
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_ADMIN_SQL_BIG_TABLES_D() {

//初期化
$intRet = 1;

	$ls_sql1 = " SET OPTION SQL_BIG_TABLES = 1 ";
	$query=$ls_sql1;
	$result = mysql_query($query);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  メモリに書き出す  1999.12.02
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  スピードアップ
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_ADMIN_SQL_BIG_TABLES_M() {

//初期化
$intRet = 1;

	$ls_sql1 = " set option SQL_BIG_TABLES = 0 ";
	$query=$ls_sql1;
	$result = mysql_query($query);

$intRet = $reccount;

return $result; 
}







?>
