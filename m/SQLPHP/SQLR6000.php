<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ログイン統計  1999.12.02
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_R6000.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6000.".DATAFLG <>'30'";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6000.".TRKTIM ";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_ALLANDDEL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6000.".TRKTIM ";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
/$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6000.".TRKYMD ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6000.".TRKTIM ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6000.".MEMBID ";

	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_ALLKENSAK2() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_R6000.".DATAFLG <>'30'";
	////////////////$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6000.".NKYTIM ";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	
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
//		ｽﾃｰﾀｽに依存しません。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_MEMBIDALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤとパスワードのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 IN   $PistrPASS    検索するパスワード
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_MEMBIDPASS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}








////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤとパスワードのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 IN   $PistrPASS    検索するパスワード
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//		ｽﾃｰﾀｽに依存しません。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_MEMBIDPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩＤとパスワードのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 IN   $PistrPASS    検索するパスワード
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//		ｽﾃｰﾀｽに依存しません。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_EMAILPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_EMAIL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_R6000_EMAILNOTMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBID <> '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6000.".MEMBSTS ='10'";
	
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_R6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6000."(";
	$query = $query."MEMBID";
	$query = $query.",EMAIL";
	$query = $query.",HNAME";
	$query = $query.",PASS";
	$query = $query.",GP";
	$query = $query.",VP";
	$query = $query.",OYAMEMBID";
	$query = $query.",SYID";
	$query = $query.",IMODE";
	$query = $query.",LOGIN";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",MEMBSTS";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Email."'";
	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Pass."'";
	$query = $query.",".$Gp."";
	$query = $query.",".$Vp."";
	$query = $query.",'".$OyamembID."'";
	$query = $query.",".$SyID."";
	$query = $query.",".$Imode."";
	$query = $query.",".$Login."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",".$Membsts."";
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_R6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6000." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	$query = $query.",IMODE = ".$Imode."";
	$query = $query.",LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6000.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_R6000.".DATAFLG <>'30'";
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
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_R6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from  ".$PCTABLE_R6000."  ";
	$query = $query." where ".$PCTABLE_R6000.".MEMBID = '".$MembID."'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
