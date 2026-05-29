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
function SQL_CHK_6914_MGZID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6914.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6914.".MGZIMGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6914.".MGZIMG ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6914;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6914.".MGZID = '".$PistrMGZID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6914.".MGZIMGSEQ ";

	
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
function SQL_INS_6914_MGZID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6914."(";
	$query = $query."MGZID";
	$query = $query.",MGZIMGSEQ";
	$query = $query.",MGZIMG";
	$query = $query.") VALUES (";
	$query = $query."'".$MgzID."'";
	$query = $query.",".$Mgzimgseq."";
	$query = $query.",'".$Mgzimg."'";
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
function SQL_DEL_6914_MGZID() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6914;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6914.".MGZID = '".$MgzID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


?>
