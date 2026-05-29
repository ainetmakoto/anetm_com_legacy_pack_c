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
function SQL_CHK_6082_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6082.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
	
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
function SQL_CHK_6082_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYTIM ";
	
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
function SQL_CHK_6082_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	/////MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYYMD ";

	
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
function SQL_CHK_6082_ODERID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";


	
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
function SQL_CHK_6082_ODERIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	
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
function SQL_CHK_6082_ODERIDMEMBIDLINKFROM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";

////返信者
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID AS TOSMEMBID ";
////依頼人
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".MEMBID AS KHNMEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082.",".$PCTABLE_6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = ".$PCTABLE_6080.".ODERID";

//	//本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
//	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
//
//	//$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
//	//$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
//	//$ls_sql1 = $ls_sql1." ) ";


	//本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." ) ";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";

//	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".MEMBID ";
//
//////オーダーＩＤを追加
//	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".ODERID ";
//

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".ODERID ";

////オーダーＩＤを追加
	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".MEMBID ";

	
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
function SQL_CHK_6082_ODERIDMEMBIDLINKFROMODERID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";

////返信者
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID AS TOSMEMBID ";
////依頼人
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".MEMBID AS KHNMEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082.",".$PCTABLE_6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = ".$PCTABLE_6080.".ODERID";

//	//本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
//	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
//
//	//$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
//	//$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
//	//$ls_sql1 = $ls_sql1." ) ";


	//本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." ) ";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";

	if (strlen($PistrKTOMEMBID) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".MEMBID = '".$PistrKTOMEMBID."'";
	}
	//$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".MEMBID ";
	//$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".ODERID ";

	////オーダーＩＤを追加
	//$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".ODERID ";

	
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
function SQL_CHK_6082_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYYMD ";
	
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
function SQL_INS_6082_ODERIDMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6082."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",ODERSTS";
	$query = $query.",DMCOUNT";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.",SEXID ";
	$query = $query.",ADRKENID ";
	$query = $query.",JANRUID ";
	$query = $query.",NENDAIID ";
	$query = $query.",BRDID ";
	$query = $query.",KOSEIID ";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Odersts."'";
	$query = $query.",'".$Dmcount."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$SexID."'";
	$query = $query.",'".$AdrkenID."'";
	$query = $query.",'".$JanruID."'";
	$query = $query.",'".$NendaiID."'";
	$query = $query.",'".$BrdID."'";
	$query = $query.",'".$KoseiID."'";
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
function SQL_UPD_6082_ODERIDMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6082." set ";
	$query = $query."ODERSTS = '".$Odersts."'";
	$query = $query.",DMCOUNT = '".$Dmcount."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	//$query = $query.",ADRKENID = '".$AdrkenID."'";
	//$query = $query.",NENDAIID = '".$NendaiID."'";
	//$query = $query.",BRDID = '".$BrdID."'";
	//$query = $query.",KOSEIID = '".$KoseiID."'";

	$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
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
function SQL_DEL_6082_ODERIDODERSTS30() {

//初期化
$intRet = 1;


	//$query = " update ".$PCTABLE_6082." set ";
	//$query = $query."DATAFLG = '"."30"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	//$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	//$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	//$result = mysql_query($query);

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6082;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6082.".ODERSTS = '".$PCMEMBSTS_30."'";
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
function SQL_DEL_6082_ODERID() {

//初期化
$intRet = 1;


	//$query = " update ".$PCTABLE_6082." set ";
	//$query = $query."DATAFLG = '"."30"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	//$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	//$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	//$result = mysql_query($query);

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6082;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




?>
