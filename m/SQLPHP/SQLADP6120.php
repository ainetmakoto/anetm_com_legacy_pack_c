<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_MEMBIDKEISAICOUNTGROUP() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.", count(*) AS C1";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMD() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDIJYO() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD >= '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".DMMSGID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDIJYOGROUP() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",COUNT(*) ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD >= '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_ADP6120.".STRYMD ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDMCMMEMBIDIJYOGROUP() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",COUNT(*) ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD >= '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." group by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDMCMMEMBIDMSEQIDDMMSGID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DMMSGID = '".$PistrDMMSGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDMCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_MCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MSEQID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6120_STRYMDMGZIDMGZSEQKEIBASYO() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".ALLKIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6120.".MGZSEQ ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6120;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".MGZSEQ = '".$PistrMGZSEQ."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".KEIBASYO = '".$PistrKEIBASYO."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6120.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MGZID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6120.".MGZSEQ ";
	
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
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_ADP6120_STRYMDMCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_ADP6120."(";
	$query = $query."STRYMD";
	$query = $query.",DMMSGID";
	$query = $query.",MCMMEMBID";
	$query = $query.",MSEQID";
	$query = $query.",MEMBID";
	$query = $query.",KEIKBN";
	$query = $query.",ODERSTS";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",ADKBNID";
	$query = $query.",HKBSU";
	$query = $query.",ALLKIN";
	$query = $query.",KEIBASYO";
	$query = $query.",KEITAN";
	$query = $query.",MGZID";
	$query = $query.",MGZSEQ";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$Strymd."'";
	$query = $query.",'".$DmmsgID."'";
	$query = $query.",'".$McmmembID."'";
	$query = $query.",'".$MseqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Keikbn."'";
	$query = $query.",'".$Odersts."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$AdkbnID."'";
	$query = $query.",'".$Hkbsu."'";
	$query = $query.",'".$Allkin."'";
	$query = $query.",'".$Keibasyo."'";
	$query = $query.",'".$Keitan."'";
	$query = $query.",'".$MgzID."'";
	$query = $query.",'".$Mgzseq."'";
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
//	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6120_STRYMDMCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6120." set ";
	$query = $query."ODERSTS = '".$Odersts."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6120_STRYMDMCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6120." set ";
	$query = $query."MEMBID = '".$CMMembID."'";
	$query = $query.",ODERSTS = '".$Odersts."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DMMSGID = '".$PistrDMMSGID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6120_STRYMDMCMMEMBIDMSEQIDALLKIN() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6120." set ";
	$query = $query."HKBSU = '".$Hkbsu."'";
	$query = $query.",ALLKIN = '".$Allkin."'";
	$query = $query.",KEIBASYO = '".$Keibasyo."'";
	$query = $query.",KEITAN = '".$Keitan."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DMMSGID = '".$PistrDMMSGID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}






////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6120_STRYMDMGZIDKEIBASYO() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6120." set ";
	$query = $query."MGZSEQ = '".$Mgzseq."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MGZID = '".$PistrMGZID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".KEIBASYO = '".$PistrKEIBASYO."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			MakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_ADP6120_STRYMDMCMMEMBIDMSEQID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_ADP6120;
	$query = $query." where ".$PCTABLE_ADP6120.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6120.".DATAFLG <>30";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
