<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  メルマガテスト登録を返します  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_9020_SECIDMGTESTSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_9020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MGTESTSTS ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_9020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_9020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".SECID = '".$PistrSECID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MGTESTSTS = '".$PistrMGTESTSTS."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_9020.".SECID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メルマガテスト登録を返します  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_9020_MAKMEMBIDMGTESTSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_9020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MGTESTSTS ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_9020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_9020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MGTESTSTS = '".$PistrMGTESTSTS."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_9020.".SECID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メルマガテスト登録を返します  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_9020_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_9020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_9020.".MGTESTSTS ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_9020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_9020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_9020.".MGTESTSTS = '".$PistrMGMGSTS."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_9020.".SECID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メルマガテスト登録追加  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_9020_SECID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_9020."(";
	$query = $query."SECID";
	$query = $query.",MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",MGTESTSTS";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$SecID."'";
	$query = $query.",'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$Mgteststs."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  メールマガジンの更新  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_9020_MGMGSTS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_9020." set ";
	$query = $query."MGTESTSTS = '".$Mgteststs."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_9020.".SECID = '".$SecID."'";
	$query = $query." and ".$PCTABLE_9020.".MGTESTSTS = '".$Mgteststs."'";
	$query = $query." and ".$PCTABLE_9020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メールマガジンの更新  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_9020_30() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_9020." set ";
	$query = $query."MGTESTSTS = '"."30"."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_9020.".MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_9020.".MGTESTSTS = '"."20"."'";
	$query = $query." and ".$PCTABLE_9020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メールマガジンの更新  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_9020_20() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_9020." set ";
	$query = $query."MGTESTSTS = '"."20"."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_9020.".MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_9020.".MGTESTSTS = '"."10"."'";
	$query = $query." and ".$PCTABLE_9020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メルマガテスト登録セクションの削除  1999.12.31
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_9020_SECID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_9020." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_9020.".MONSYUID = '".$MonsyuID."'";
	$query = $query." and ".$PCTABLE_9020.".MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_9020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}

?>
