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
function SQL_CHK_6000_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6000.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6000.".DATAFLG <>'30'";
	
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
function SQL_CHK_6000_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6000.".TRKTIM ";
	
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
function SQL_CHK_6000_ALLANDDEL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6000.".TRKTIM ";
	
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
function SQL_CHK_6000_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	//$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6000.".TRKYMD ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_6000.".TRKTIM ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6000.".MEMBID ";

	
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
function SQL_CHK_6000_ALLKENSAK2() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6000.".DATAFLG <>'30'";
	////////////////$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";

	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6000.".NKYTIM ";
	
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
function SQL_CHK_6000_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	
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
function SQL_CHK_6000_MEMBIDALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	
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
function SQL_CHK_6000_MEMBIDPASS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	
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
function SQL_CHK_6000_MEMBIDYBNNO() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".YBNNO = '".$PistrYBNNO."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	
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
function SQL_CHK_6000_MEMBIDPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	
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
function SQL_CHK_6000_EMAILPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	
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
function SQL_CHK_6000_EMAIL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	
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
function SQL_CHK_6000_EMAILNOTMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6000.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6000.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6000;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6000.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBID <> '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6000.".MEMBSTS ='10'";
	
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
function SQL_INS_6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6000."(";
	$query = $query."MEMBID";
	$query = $query.",EMAIL";
	$query = $query.",HNAME";
	$query = $query.",PASS";
	$query = $query.",YBNNO";
	$query = $query.",ADRKENID";
	$query = $query.",SYOKUID";
	$query = $query.",GP";
	$query = $query.",VP";
	$query = $query.",BIRTHDAYNEN";
	$query = $query.",MONTHID";
	$query = $query.",DAYID";
	$query = $query.",SEXID";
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
	$query = $query.",'".$Ybnno."'";
	$query = $query.",".$AdrkenID."";
	$query = $query.",".$SyokuID."";
	$query = $query.",".$Gp."";
	$query = $query.",".$Vp."";
	$query = $query.",'".$Birthdaynen."'";
	$query = $query.",".$MonthID."";
	$query = $query.",".$DayID."";
	$query = $query.",".$SexID."";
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
function SQL_UPD_6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6000." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",SYOKUID = '".$SyokuID."'";
	$query = $query.",BIRTHDAYNEN = '".$Birthdaynen."'";
	$query = $query.",MONTHID = '".$MonthID."'";
	$query = $query.",DAYID = '".$DayID."'";
	$query = $query.",SEXID = '".$SexID."'";
	$query = $query.",IMODE = ".$Imode."";
	$query = $query.",LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6000.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6000.".DATAFLG <>'30'";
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
function SQL_DEL_6000_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from  ".$PCTABLE_6000."  ";
	$query = $query." where ".$PCTABLE_6000.".MEMBID = '".$MembID."'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
