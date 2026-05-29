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
function SQL_CHK_R6017_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6017.".TRKTIM ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6017_MGZIDCOUNT() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_R6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6017_MGZIDEMAILHNAME() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_R6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6017_MGZIDEMAILHNAMEHSNYMD() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_R6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6017.".HSNYMD <> '".$PistrHSNYMD."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6017_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6017.".MEMBID = '".$PistrMEMBID."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6017_MEMBIDMGZID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6017;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6017.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6017.".MGZID = '".$PistrMGZID."'";
	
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
function SQL_INS_R6017_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6017."(";
	$query = $query."MEMBID";
	$query = $query.",MGZID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$MgzID."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}








////////////////////////////////////////////////////////////////////////////////////
//  メンバーまいぷれぜんとメール配信日付の更新  2000.03.25
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6017_MGZIDMEMBIDHSNYMD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6017." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6017.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6017.".MGZID = '".$MgzID."'";
	//$query = $query." and ".$PCTABLE_R6017.".DATAFLG <>30";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メンバーまいぷれぜんとメール配信日付の更新  2000.03.25
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6017_MGZIDHSNYMD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6017." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6017.".MGZID = '".$MgzID."'";
	//$query = $query." and ".$PCTABLE_R6017.".DATAFLG <>30";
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
function SQL_DEL_R6017_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6017."  ";
	$query = $query." where ".$PCTABLE_R6017.".MEMBID = '".$MembID."'";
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
function SQL_DEL_R6017_THENMEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6017."  ";
	$query = $query." where ".$PCTABLE_R6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_R6017.".MGZID = '".$PCMGZID_01."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_02."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_03."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_09."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_10."'";
	$query = $query." ) ";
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
function SQL_DEL_R6017_DUPMEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6017."  ";
	$query = $query." where ".$PCTABLE_R6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_R6017.".MGZID = '".$PCMGZID_04."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_05."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_06."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_07."'";
	$query = $query." or ".$PCTABLE_R6017.".MGZID = '".$PCMGZID_08."'";
	$query = $query." ) ";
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
function SQL_DEL_R6017_FANMEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6017."  ";
	$query = $query." where ".$PCTABLE_R6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_R6017.".MGZID = '".$PCMGZID_11."'";
	$query = $query." ) ";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}

?>
