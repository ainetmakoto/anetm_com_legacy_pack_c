<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  イベントログのチェック  2000.08.03
//
//	引数 IN   $PistrODERSTS  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".SEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  最後のイベントのチェック  2000.08.03
//
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SOGIDSEQIDNEWEVN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".TRKTIM desc";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  該当するイベントのチェック  2000.08.03
//
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SOGIDSEQIDKEYEVN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PistrEVNID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  何色のたまごかイベントのチェック  2000.08.03
//
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SOGIDSEQIDTAMAGO() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ( ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1010."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1020."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1030."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1040."";
	$ls_sql1 = $ls_sql1." ) ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  孵化準備からのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_FUKAJYUNBI() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1100."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".EVNTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  孵化準備からのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SINKA1() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_2300."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".EVNTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  えさからのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_YESA() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1410."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".TRKTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  かるい病気からのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_KARUIBYOKI() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1430."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".TRKTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  おもい病気からのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_OMOIBYOKI() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1440."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".TRKTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  幼生獣のタイプがどのタイプかイベントのチェック  2000.08.03
//
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SOGIDSEQIDYOSEI() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ( ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1401."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_1402."";
	$ls_sql1 = $ls_sql1." ) ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  幼生獣のタイプがどのタイプかイベントのチェック  2000.08.03
//
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_SOGIDSEQIDSEITYO() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ( ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_2401."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_2402."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_2403."";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6120.".EVNID = ".$PCSOGEVN_2404."";
	$ls_sql1 = $ls_sql1." ) ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  イベント発生からのチェック  2000.08.03
//
//	引数 IN   
//	引数 IN   
//	引数 IN   
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6120_EVNTIMCHK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6120.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".EVNTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6120.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6120;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6120.".SOGID = ".$PistrSOGID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".SEQID = ".$PistrSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".EVNID = ".$PistrEVNID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and (CONCAT(".$PCTABLE_6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6120.".TRKTIM )";
	$ls_sql1 = $ls_sql1." <= '".$PistrEVNYMD.$PistrEVNTIM."' )";


	//$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6120.".ODERSTS ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}










////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスマスタ追加  2000.01.24
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_6120_SOGIDSEQIDEVNID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6120."(";
	$query = $query."SOGID";
	$query = $query.",SEQID";
	$query = $query.",MEMBID";
	$query = $query.",EVNID";
	$query = $query.",EVNCNT";
	$query = $query.",EVNYMD";
	$query = $query.",EVNTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$SogID."";
	$query = $query.",".$SeqID."";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$EvnID."";
	$query = $query.",".$Evncnt."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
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
//	引数 IN   $PistrODERSTS	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6120_SOGIDSEQIDEVNID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6120." set ";
	$query = $query."EVNCNT = ".$Evncnt."";
	//$query = $query.",EVNYMD = '".$Trkymd."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6120.".SOGID = ".$SogID."";
	$query = $query." and ".$PCTABLE_6120.".SEQID = ".$SeqID."";
	$query = $query." and ".$PCTABLE_6120.".EVNID = ".$EvnID."";
	$query = $query." and ".$PCTABLE_6120.".DATAFLG <>30";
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
function SQL_DEL_6120_SOGIDSEQID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6120."  ";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6120.".SOGID = ".$SogID."";
	$query = $query." and ".$PCTABLE_6120.".SEQID = ".$SeqID."";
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
function SQL_DEL_6120_SOGIDSEQIDEVNID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6120."  ";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6120.".SOGID = ".$SogID."";
	$query = $query." and ".$PCTABLE_6120.".SEQID = ".$SeqID."";
	$query = $query." and ".$PCTABLE_6120.".EVNID = ".$EvnID."";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}

?>
