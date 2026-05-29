<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細登録情報を返します  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6123_STRYMDMCMMEMBIDMSEQIDDMMSGIDMEMBIDADKBNID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6123.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".ADKBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6123.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6123;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6123.".STRYMD = '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6123.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6123.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6123.".DMMSGID = '".$PistrDMMSGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6123.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6123.".ADKBNID = '".$PistrADKBNID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6123.".MELMAGSEQ ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細テーブルに追加  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_ADP6123_STRYMDMCMMEMBIDMSEQIDDMMSGIDMEMBIDADKBNID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_ADP6123."(";
	$query = $query."STRYMD";
	$query = $query.",DMMSGID";
	$query = $query.",MCMMEMBID";
	$query = $query.",MSEQID";
	$query = $query.",MEMBID";
	$query = $query.",MELMAGSEQ";
	$query = $query.",ADKBNID";
	$query = $query.",MELMAGX";
	$query = $query.") VALUES (";
	$query = $query."'".$Strymd."'";
	$query = $query.",'".$DmmsgID."'";
	$query = $query.",'".$McmmembID."'";
	$query = $query.",'".$MseqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Melmagseq."";
	$query = $query.",'".$AdkbnID."'";
	$query = $query.",'".$Melmagx."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}







////////////////////////////////////////////////////////////////////////////////////
//  オーダー明細テーブルから削除  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_ADP6123_STRYMDMCMMEMBIDMSEQIDDMMSGIDMEMBIDADKBNID() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_ADP6123;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_ADP6123.".STRYMD = '".$PistrSTRYMD."'";
	$query = $query." and ".$PCTABLE_ADP6123.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6123.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6123.".DMMSGID = '".$PistrDMMSGID."'";
	$query = $query." and ".$PCTABLE_ADP6123.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6123.".ADKBNID = '".$PistrADKBNID."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


?>
