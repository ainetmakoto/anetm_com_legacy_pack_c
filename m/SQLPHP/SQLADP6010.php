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
function SQL_CHK_ADP6010_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_ADP6010.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6010_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6010.".TRKTIM ";
	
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
function SQL_CHK_ADP6010_ALLANDDEL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6010.".TRKTIM ";
	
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
function SQL_CHK_ADP6010_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
/$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".TRKYMD ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6010.".TRKTIM ";

////重複を避けます。
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".MEMBID ";

	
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
function SQL_CHK_ADP6010_ALLKENSAK2() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	//////////////////////$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
///重複を避けます。
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6010.".NKYTIM ";
	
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
function SQL_CHK_ADP6010_ALLKENSAK3() {


//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010.",".$PCTABLE_6011;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6011.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6011.".MEMBID = ".$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
//重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_ADP6010.".MEMBID ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".MEMBID ";
	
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
function SQL_CHK_ADP6010_ALLKENSAK4() {


//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
//重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_ADP6010.".MEMBID ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".MEMBID ";
	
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
function SQL_CHK_ADP6010_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	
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
function SQL_CHK_ADP6010_MEMBIDALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6010_MEMBIDPASS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	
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
function SQL_CHK_ADP6010_MEMBIDNKYYMDNKYTIM() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD = '".$PistrNKYYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYTIM = '".$PistrNKYTIM."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	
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
function SQL_CHK_ADP6010_MEMBIDPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6010_EMAILPASSALLSTS() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6010_EMAIL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	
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
function SQL_CHK_ADP6010_EMAILNOTMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBID <> '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}













////////////////////////////////////////////////////////////////////////////////////
//  リクエステムユーザーＩＤでの紹介メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6010_MEMBIDREQMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".SYID ='".$PCSYID_10."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  めるＣＯＭメンバー紹介メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6010_MEMBIDMCMMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".SYID ='".$PCSYID_20."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////ここからは、リクエステムに依存します//////////////////////////////////////////////////////////////////


////////////////////////////////////////////////////////////////////////////////////
//  めるＣＯＭメンバー紹介メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6010_MEMBIDMCMMEMBIDNKYYMDSNKYYMDE() {

//初期化
$intRet = 1;

	$ls_sql1 = " select COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".SYID ='".$PCSYID_20."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD <='".$PistrNKYYMDE."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  リクエステムユーザー紹介メンバーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6010_MEMBIDREQMEMBIDNKYYMDSNKYYMDE() {

//初期化
$intRet = 1;

	$ls_sql1 = " select COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".SYID ='".$PCSYID_10."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD <='".$PistrNKYYMDE."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  リクエステムユーザーＩＤのチェック  1999.10.16
//
//	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6010_MEMBIDRNKREQMEMBIDNKYYMDSNKYYMDE() {

//初期化
$intRet = 1;


//めるCOMIDの募集は除外します。


	$ls_sql1 = " select  ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.", COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";

	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".SYID ='".$PCSYID_10."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".NKYYMD <='".$PistrNKYYMDE."'";

////重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_ADP6010.".OYAMEMBID ";

	//$ls_sql1 = $ls_sql1." order by  UCNT desc limit 30 ";

	$ls_sql1 = $ls_sql1." order by  UCNT desc limit 200 ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////ここまでは、リクエステムに依存します//////////////////////////////////////////////////////////////////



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
function SQL_CHK_ADP6010_ALLGPTOPODER() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".GP desc";
	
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
function SQL_CHK_ADP6010_ALLGPWRSODER() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".GP ";
	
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
function SQL_CHK_ADP6010_ALLVPTOPODER() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".VP desc";
	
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
function SQL_CHK_ADP6010_ALLVPWRSODER() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6010.".VP ";
	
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
function SQL_INS_ADP6010_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_ADP6010."(";
	$query = $query."MEMBID";
	$query = $query.",EMAIL";
	$query = $query.",HNAME";
	$query = $query.",PASS";
	$query = $query.",GP";
	$query = $query.",VP";

	$query = $query.",SIMEI";
	$query = $query.",SIMEIF";
	$query = $query.",YBNNO";
	$query = $query.",ADRKENID";
	$query = $query.",ADRSI";
	$query = $query.",JTELNO";
	$query = $query.",FAXNO";
	$query = $query.",BIRTHDAYNEN";
	$query = $query.",MONTHID";
	$query = $query.",DAYID";
	$query = $query.",SEXID";
	$query = $query.",HEMAIL";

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

	$query = $query.",'".$Simei."'";
	$query = $query.",'".$Simeif."'";
	$query = $query.",'".$Ybnno."'";
	$query = $query.",'".$AdrkenID."'";
	$query = $query.",'".$Adrsi."'";
	$query = $query.",'".$Jtelno."'";
	$query = $query.",'".$Faxno."'";
	$query = $query.",'".$Birthdaynen."'";
	$query = $query.",'".$MonthID."'";
	$query = $query.",'".$DayID."'";
	$query = $query.",'".$SexID."'";
	$query = $query.",'".$Hemail."'";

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
function SQL_UPD_ADP6010_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";

	$query = $query.",SIMEI = '".$Simei."'";
	$query = $query.",SIMEIF = '".$Simeif."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",ADRSI = '".$Adrsi."'";
	$query = $query.",JTELNO = '".$Jtelno."'";
	$query = $query.",FAXNO = '".$Faxno."'";
	$query = $query.",BIRTHDAYNEN = '".$Birthdaynen."'";
	$query = $query.",MONTHID = '".$MonthID."'";
	$query = $query.",DAYID = '".$DayID."'";
	$query = $query.",SEXID = '".$SexID."'";
	$query = $query.",HEMAIL = '".$Hemail."'";

	//$query = $query.",IMODE = ".$Imode."";
	//$query = $query.",LOGIN = ".$Login."";

	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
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
function SQL_UPD_ADP6010_MEMBGP() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."GP = ".$Gp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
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
function SQL_UPD_ADP6010_MEMBVP() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."VP = ".$Vp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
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
function SQL_UPD_ADP6010_MEMBVPADD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."VP = VP + ".$Vpadd."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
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
function SQL_UPD_ADP6010_MEMBHEMAIL() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."HEMAIL = '".$Hemail."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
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
function SQL_UPD_ADP6010_MEMBHNAME() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."HNAME = '".$Hname."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  メンバーログインの更新  2000.03.25
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6010_MEMBLOGIN() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";

////ログイン日付と時刻の追加
	$query = $query.",LINYMD = '".$Trkymd."'";
	$query = $query.",LINTIM = '".$Trktim."'";

	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>30";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メンバーログインの更新  2000.03.25
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6010_MEMBSTS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."MEMBSTS = ".$PCMEMBSTS_30."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>30";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}






////////////////////////////////////////////////////////////////////////////////////
//  メンバーＩモードのみの更新  2000.03.25
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6010_IMODE() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."IMODE = '".$Imode."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>30";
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
function SQL_DEL_ADP6010_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6010." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




?>
