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
function SQL_CHK_6180_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6180.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6180.".DATAFLG <>'30'";
	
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
function SQL_CHK_6180_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DTJANRUID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6180.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6180.".NKYTIM ";
	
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
function SQL_CHK_6180_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DTJANRUID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6180.".DATAFLG <>'30'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	/////MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6180.".ODERID desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6180.".NKYYMD desc ";

	if (strlen($PistrLIMIT) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." limit ".$PistrLIMIT."";
	}

	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrODERID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6180_ODERID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DTJANRUID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6180.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6180.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrODERID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6180_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DTJANRUID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6180.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6180.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6180.".NKYYMD ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  リクエステムポイントオーダー登録情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6180_MEMBIDYMDTIM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6180.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6180.".DTJANRUID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6180;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6180.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6180.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6180.".TRKTIM desc";

	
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
function SQL_INS_6180_ODERID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6180."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",DMSUBJECT";
	$query = $query.",ODERSTS";
	$query = $query.",DMCOUNT";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.",DTJANRUID ";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Dmsubject."'";
	$query = $query.",'".$Odersts."'";
	$query = $query.",'".$Dmcount."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$DtjanruID."'";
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
function SQL_UPD_6180_ODERID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6180." set ";
	$query = $query."DMSUBJECT = '".$Dmsubject."'";
	$query = $query.",ODERSTS = '".$Odersts."'";
	$query = $query.",DMCOUNT = '".$Dmcount."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	//$query = $query.",ADRKENID = '".$AdrkenID."'";
	//$query = $query.",NENDAIID = '".$NendaiID."'";
	//$query = $query.",BRDID = '".$BrdID."'";
	//$query = $query.",KOSEIID = '".$KoseiID."'";

	$query = $query." where ".$PCTABLE_6180.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6180.".DATAFLG <>'30'";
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
function SQL_DEL_6180_ODERID() {

//初期化
$intRet = 1;


	//$query = " update ".$PCTABLE_6180." set ";
	//$query = $query."DATAFLG = '"."30"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	//$query = $query." where ".$PCTABLE_6180.".ODERID = '".$OderID."'";
	//$query = $query." and ".$PCTABLE_6180.".DATAFLG <>'30'";
	//$result = mysql_query($query);

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6180;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6180.".ODERID = '".$OderID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




?>
