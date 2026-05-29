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
function SQL_CHK_8040_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8040.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".SELID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".POINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8040.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8040.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8040.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8040.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8040.".TRYSU desc";

	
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
function SQL_CHK_8040_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8040.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".SELID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8040.".POINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_8040.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8040.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_8040.".TRYSU desc";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  ＷＥＢテストユーザー回答ログ  1999.11.22
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_8040_USRANSLOG() {

//初期化
$intRet = 1;


	//データチェック
	$query = " insert into ".$PCTABLE_8040."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",MEMBID";
	$query = $query.",TRYSU";
	$query = $query.",QUESID";
	$query = $query.",SELID";
	$query = $query.",POINT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Trysu."";
	$query = $query.",'".$QuesID."'";
	$query = $query.",'".$SelID."'";
	$query = $query.",".$Point."";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  リクエステムポイントオーダーテーブルから削除  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_8040_TRKYMD() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_8040;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_8040.".TRKYMD <= '".$PistrTRKYMD."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}

?>
