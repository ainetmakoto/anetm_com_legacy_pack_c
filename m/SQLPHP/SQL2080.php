<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  問題集のチェック  1999.11.22
//
//	引数 IN   $PistrMONSYUID     問題集ＩＤ
//	引数 IN   $PistrMAKMEMBID    作成したメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2080_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2080.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2090.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".QUESTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".KBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".QUESKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2090.".SELID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2090.".SELTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2090.".SELTEXTKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2080.",".$PCTABLE_2090;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_2080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2090.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MAKMEMBID = ".$PCTABLE_2090.".MAKMEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MONSYUID = ".$PCTABLE_2090.".MONSYUID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".QUESID = ".$PCTABLE_2090.".QUESID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MAKMEMBID = '".$PistrMAKMEMBID."'";



	$ls_sql1 = $ls_sql1." order by  ";
	$ls_sql1 = $ls_sql1."   ".$PCTABLE_2090.".QUESID ";
	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_2090.".SELID ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  問題集のチェック  1999.11.22
//
//	引数 IN   $PistrMONSYUID     問題集ＩＤ
//	引数 IN   $PistrMAKMEMBID    作成したメンバーＩＤ
//	引数 IN   $PistrQUESID       問題ＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_2080_MONSYUIDMAKMEMBIDQUESID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2080.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".QUESTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".KBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".QUESKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_2080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2080.".QUESID = '".$PistrQUESID."'";




	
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
function SQL_INS_2080_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_2080."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",QUESID";
	$query = $query.",QUESTEXT";
	$query = $query.",KBNID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$QuesID."'";
	$query = $query.",'".$Questext."'";
	$query = $query.",'".$KbnID."'";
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
function SQL_DEL_2080_MONSYUIDMAKMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_2080." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_2080.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



?>
