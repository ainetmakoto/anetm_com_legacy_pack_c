<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細登録情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6191_ADCONTID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6191.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6191.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6191.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6191;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6191.".ADCONTID = '".$PistrADCONTID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6191.".MELMAGSEQ ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細テーブルに追加  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6191_ADCONTID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6191."(";
	$query = $query."ADCONTID";
	$query = $query.",MELMAGSEQ";
	$query = $query.",MELMAGX";
	$query = $query.") VALUES (";
	$query = $query."'".$AdcontID."'";
	$query = $query.",".$Melmagseq."";
	$query = $query.",'".$Melmagx."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細テーブルから削除  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6191_ADCONTID() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6191;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6191.".ADCONTID = '".$AdcontID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


?>
