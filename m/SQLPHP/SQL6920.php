<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  メンバー一覧  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6920_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6920.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6920;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6920.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6920.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6920.".TRKTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}






////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMGZID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6920_MGZID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6920.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6920.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6920;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6920.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6920.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}






////////////////////////////////////////////////////////////////////////////////////
//  メンバー追加  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6920_MGZID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6920."(";
	$query = $query."MGZID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MgzID."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}












////////////////////////////////////////////////////////////////////////////////////
//  登録区分の更新  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6920_MGZID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6920." set ";
	$query = $query."MGZID = '".$MgzID."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	//$query = $query." where ".$PCTABLE_6920.".MGZID = '".$MgzID."'";
	//$query = $query." and ".$PCTABLE_6920.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  メンバーの削除  1999.11.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6920_MGZID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6920." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6920.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6920.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
