<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ログイン統計  1999.12.02
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6910_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6910.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6910.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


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
function SQL_CHK_6910_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".BIGMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSYUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6910.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6910.".NKYTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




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
function SQL_CHK_6910_ALLTHENMAILMAG() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".BIGMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSYUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6910.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and (";
	$ls_sql1 = $ls_sql1." ".$PCTABLE_6910.".MGZID ='".$PCMGZID_01."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_02."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_03."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_09."'";
	$ls_sql1 = $ls_sql1." ) ";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6910.".NKYTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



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
function SQL_CHK_6910_ALLDUPMAILMAG() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".BIGMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSYUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6910.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and (";
	$ls_sql1 = $ls_sql1." ".$PCTABLE_6910.".MGZID ='".$PCMGZID_04."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_05."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_06."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_07."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6910.".MGZID ='".$PCMGZID_08."'";
	$ls_sql1 = $ls_sql1." ) ";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6910.".NKYTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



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
function SQL_CHK_6910_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".BIGMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSYUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6910.".DATAFLG <>'30'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	/////MYCHOISでは、重なりが発生するため、MGZIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6910.".TRKYMD ";

	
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
function SQL_CHK_6910_MGZID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6910.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".BIGMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSYUKI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6910.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6910;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6910.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6910.".DATAFLG <>'30'";
	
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
function SQL_INS_6910_MGZID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6910."(";
	$query = $query."MGZID";
	$query = $query.",MELMAGNAM";
	$query = $query.",BIGMSG";
	$query = $query.",EMAIL";
	$query = $query.",SIMEI";
	$query = $query.",URL";
	$query = $query.",HKSYUKI";
	$query = $query.",HKMON";
	$query = $query.",HKTUE";
	$query = $query.",HKWEB";
	$query = $query.",HKTHU";
	$query = $query.",HKFRI";
	$query = $query.",HKSAT";
	$query = $query.",HKSUN";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MgzID."'";
	$query = $query.",'".$Melmagnam."'";
	$query = $query.",'".$Bigmsg."'";
	$query = $query.",'".$Email."'";
	$query = $query.",'".$Simei."'";
	$query = $query.",'".$Url."'";
	$query = $query.",'".$Hksyuki."'";
	$query = $query.",".$Hkmon."";
	$query = $query.",".$Hktue."";
	$query = $query.",".$Hkweb."";
	$query = $query.",".$Hkthu."";
	$query = $query.",".$Hkfri."";
	$query = $query.",".$Hksat."";
	$query = $query.",".$Hksun."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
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
function SQL_UPD_6910_MGZID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6910." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",MELMAGNAM = '".$Melmagnam."'";
	$query = $query.",BIGMSG = '".$Bigmsg."'";
	$query = $query.",SIMEI = '".$Simei."'";
	$query = $query.",URL = '".$Url."'";
	$query = $query.",HKSYUKI = '".$Hksyuki."'";
	$query = $query.",HKMON = ".$Hkmon."";
	$query = $query.",HKTUE = ".$Hktue."";
	$query = $query.",HKWEB = ".$Hkweb."";
	$query = $query.",HKTHU = ".$Hkthu."";
	$query = $query.",HKFRI = ".$Hkfri."";
	$query = $query.",HKSAT = ".$Hksat."";
	$query = $query.",HKSUN = ".$Hksun."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6910.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6910.".DATAFLG <>'30'";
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
function SQL_DEL_6910_MGZID() {

//初期化
$intRet = 1;


	$query = " update ".$PCTABLE_6910." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6910.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6910.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
