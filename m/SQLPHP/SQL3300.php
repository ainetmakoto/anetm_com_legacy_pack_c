<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrUMA  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3300.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMALVID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMACONID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMASOUPLUS ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3300;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3300.".WEZID = ".$PistrWEZID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".BABID = ".$PistrBABID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".KYORIID = ".$PistrKYORIID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".UMATYPEID = ".$PistrUMATYPEID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".UMALVID = ".$PistrUMALVID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".UMACONID = ".$PistrUMACONID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_3300.".DATAFLG <>30";
	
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
function SQL_CHK_3300_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_3300.".WEZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".BABID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".KYORIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMATYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMALVID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMACONID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_3300.".UMASOUPLUS ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_3300;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_3300.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_3300.".UMANAM ";
	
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
function SQL_INS_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_3300."(";
	$query = $query."WEZID";
	$query = $query.",BABID";
	$query = $query.",KYORIID";
	$query = $query.",UMATYPEID";
	$query = $query.",UMALVID";
	$query = $query.",UMASOUPLUS";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$WezID."";
	$query = $query.",'".$BabID."'";
	$query = $query.",'".$KyoriID."'";
	$query = $query.",'".$UmatypeID."'";
	$query = $query.",'".$UmalvID."'";
	$query = $query.",'".$Umasouplus."'";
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
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3300." set ";
	$query = $query."WEZID = '".$WezID."'";
	$query = $query.",BABID = '".$BabID."'";
	$query = $query.",KYORIID = '".$UKyoriID."'";
	$query = $query.",UMATYPEID = '".$UmatypeID."'";
	$query = $query.",UMALVID = '".$UmatlvID."'";
	$query = $query.",UMASOUPLUS = '".$Umasouplus."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3300.".WEZID = ".$PistrWEZID."";
	$query = $query." and ".$PCTABLE_3300.".BABID = ".$PistrBABID."";
	$query = $query." and ".$PCTABLE_3300.".KYORIID = ".$PistrKYORIID."";
	$query = $query." and ".$PCTABLE_3300.".UMATYPEID = ".$PistrUMATYPEID."";
	$query = $query." and ".$PCTABLE_3300.".UMALVID = ".$PistrUMALVID."";
	$query = $query." and ".$PCTABLE_3300.".UMACONID = ".$PistrUMACONID."";
	$query = $query." and ".$PCTABLE_3300.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONIDUMASOUPLUS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3300." set ";
	$query = $query."UMASOUPLUS = '".$Umasouplus."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3300.".WEZID = ".$PistrWEZID."";
	$query = $query." and ".$PCTABLE_3300.".BABID = ".$PistrBABID."";
	$query = $query." and ".$PCTABLE_3300.".KYORIID = ".$PistrKYORIID."";
	$query = $query." and ".$PCTABLE_3300.".UMATYPEID = ".$PistrUMATYPEID."";
	$query = $query." and ".$PCTABLE_3300.".UMALVID = ".$PistrUMALVID."";
	$query = $query." and ".$PCTABLE_3300.".UMACONID = ".$PistrUMACONID."";
	$query = $query." and ".$PCTABLE_3300.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrUMA	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_3300." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_3300.".WEZID = ".$PistrWEZID."";
	$query = $query." and ".$PCTABLE_3300.".BABID = ".$PistrBABID."";
	$query = $query." and ".$PCTABLE_3300.".KYORIID = ".$PistrKYORIID."";
	$query = $query." and ".$PCTABLE_3300.".UMATYPEID = ".$PistrUMATYPEID."";
	$query = $query." and ".$PCTABLE_3300.".UMALVID = ".$PistrUMALVID."";
	$query = $query." and ".$PCTABLE_3300.".UMACONID = ".$PistrUMACONID."";
	$query = $query." and ".$PCTABLE_3300.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
