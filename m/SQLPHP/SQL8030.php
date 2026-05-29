<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  問題回答統計情報を返します  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_8030_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8030.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8030.".HIT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8030.".TTLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8020.",".$PCTABLE_8030.",".$PCTABLE_8105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8030.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MONSYUID = ".$PCTABLE_8030.".MONSYUID";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".MAKMEMBID = ".$PCTABLE_8030.".MAKMEMBID";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SECID = ".$PCTABLE_8105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8020.".SBTID = '0002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8030.".HIT desc";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  問題回答統計情報を返します  1999.10.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_8030_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8030.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8030.".HIT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8030.".TTLPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8030;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_8030.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8030.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8030.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  ＷＥＢテスト統計  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_8030_WEBSELTKY() {

//初期化
$intRet = 1;


	//データチェック
	$query = " insert into ".$PCTABLE_8030."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",HIT";
	$query = $query.",TTLPOINT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'"."1"."'";
	$query = $query.",'".$Ttlpoint."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  ＷＥＢテスト統計更新  1999.11.22
//
//	引数 IN   $PistrOSUSUMESEMIID	更新するセミナーＩＤ（おすすめマスタ専用ＩＤ）
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_8030_WEBSELTKYADD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_8030." set ";
	$query = $query."HIT = HIT + ".$Hit;
	$query = $query." ,TTLPOINT = TTLPOINT + ".$Ttlpoint;
	$query = $query." ,DATAFLG = "."'"."10"."'";
	$query = $query." ,TRKYMD = "."'".$Trkymd."'";
	$query = $query." ,TRKTIM = "."'".$Trktim."'";

	$query = $query." where  MONSYUID = "."'".$MonsyuID."'";
	$query = $query." and  MAKMEMBID = "."'".$MakmembID."'";
	$query = $query." and DATAFLG <>'30'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}




?>
