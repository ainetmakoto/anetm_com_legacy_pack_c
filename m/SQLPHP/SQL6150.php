<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ユーザーＩＤのＭＡＸ値  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6150_MAXMSGIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_6150.".MSGID) AS MAXMSGID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6150;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6150.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrMSG  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6150_MSGIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6150.".MSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MSGNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6150;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6150.".MSGID = ".$PistrMSGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6150.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6150_MSGIDALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6150.".MSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MSGNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6150;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6150.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6150.".MSGNAM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6150_MSGIDALLORDERMSGID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6150.".MSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6150.".MSGNAM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6150;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6150.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6150.".MSGID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスマスタ追加  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6150_MSGIDMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6150."(";
	$query = $query."MSGID";
	$query = $query.",MEMBID";
	$query = $query.",MSGNAM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$MsgID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Msgnam."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrMSG	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6150_MSGIDMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6150." set ";
	$query = $query."MSGNAM = '".$Msgnam."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6150.".MSGID = ".$PistrMSGID."";
	$query = $query." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6150.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrMSG	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_6150_MSGIDMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6150." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6150.".MSGID = ".$PistrMSGID."";
	$query = $query." and ".$PCTABLE_6150.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6150.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
