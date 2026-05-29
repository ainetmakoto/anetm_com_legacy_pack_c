<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '0002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2020.".MONSYUNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   $PistrKENSAK
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '0002'";

	if (strlen($PistrKENSAK) == 0 ) {
	}else{
		//検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2020.".MONSYUNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_MMALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '5002'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2020.".MONSYUNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   $PistrKENSAK
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_MMALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '5002'";

	if (strlen($PistrKENSAK) == 0 ) {
	}else{
	//検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2020.".MONSYUNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_MMMONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020.",".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SECID = ".$PCTABLE_2105.".SECID";
	//$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".SBTID = '5002'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MAKMEMBID = '".$PistrMAKMEMBID."'";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  問題集情報を返します  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2020_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2020.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MONSYUMEMO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SBTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".ALLPOINT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".MAXREC ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2020.".GOKAKUPOINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2020.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2020.".MAKMEMBID = '".$PistrMAKMEMBID."'";

	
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
function SQL_INS_2020_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_2020."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",MONSYUNAM";
	$query = $query.",SBTID";
	$query = $query.",SECID";
	$query = $query.",MONSYUMEMO";
	$query = $query.",ALLPOINT";
	$query = $query.",MEMBID";
	$query = $query.",MAXREC";
	$query = $query.",GOKAKUPOINT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$Monsyunam."'";
	$query = $query.",'".$SbtID."'";
	$query = $query.",'".$SecID."'";
	$query = $query.",'".$Monsyumemo."'";
	$query = $query.",".$Allpoint."";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Maxrec."";
	$query = $query.",".$Gokakupoint."";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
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
function SQL_DEL_2020_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_2020." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_2020.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}


?>
