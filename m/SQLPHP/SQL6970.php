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
function SQL_CHK_6970_DESCODERID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6970.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TKRVPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6970;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6970.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6970.".ODERID desc ";
	$ls_sql1 = $ls_sql1." limit 1 ";
	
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
function SQL_CHK_6970_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6970.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TKRVPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6970;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6970.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6970.".TRKTIM ";
	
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
function SQL_CHK_6970_ODERID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6970.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TKRVPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6970;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6970.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6970.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6970.".SEQID  ";
	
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
function SQL_CHK_6970_ODERIDSEQIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6970.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TKRVPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6970;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6970.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6970.".SEQID = '".$PistrSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6970.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6970.".DATAFLG <>'30'";
	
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
function SQL_CHK_6970_MEMBIDYMDTIM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6970.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TKRVPNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6970.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6970;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6970.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6970.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6970.".TRKTIM desc";

	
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
function SQL_INS_6970_ODERIDSEQIDMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6970."(";
	$query = $query."ODERID";
	$query = $query.",SEQID";
	$query = $query.",VP";
	$query = $query.",MOSTS";
	$query = $query.",TKRVPNAM";
	$query = $query.",MEMBID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$SeqID."'";
	$query = $query.",'".$Vp."'";
	$query = $query.",'".$Mosts."'";
	$query = $query.",'".$Tkrvpnam."'";
	$query = $query.",'".$MembID."'";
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
function SQL_UPD_6970_ODERIDSEQIDMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6970." set ";
	$query = $query."MOSTS = '".$Mosts."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6970.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6970.".SEQID = '".$SeqID."'";
	$query = $query." and ".$PCTABLE_6970.".DATAFLG <>'30'";

	$query = $query." and ".$PCTABLE_6970.".MEMBID = '".$MembID."'";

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
function SQL_UPD_6970_ODERIDMOSTS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6970." set ";
	$query = $query."MOSTS = '".$Mosts."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6970.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6970.".MOSTS = '0'";
	$query = $query." and ".$PCTABLE_6970.".DATAFLG <>'30'";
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
function SQL_DEL_6970_ODERIDTKRNOTKRVPBTMCOL() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_6970." set ";
	//$query = $query."DATAFLG = '"."30"."'";
	//$query = $query.",TRKYMD = '".$Trkymd."'";
	//$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6970.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6970.".SEQID = '".$SeqID."'";
	$query = $query." and ".$PCTABLE_6970.".TKRVPBTMCOL = '".$Tkrvpbtmcol."'";
	//$query = $query." and ".$PCTABLE_6970.".DATAFLG <>'30'";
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
function SQL_DEL_6970_ODERID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_6970."  ";
	$query = $query." where ".$PCTABLE_6970.".ODERID <= '".$PistrODERID."'";
	//$query = $query." and ".$PCTABLE_6970.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



?>
