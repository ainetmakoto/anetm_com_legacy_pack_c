<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ユーザーＩＤのＭＡＸ値  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_MAXADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_ADP6190.".ADCONTID) AS MAXADCONTID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_ADP6190.".DATAFLG <>'30'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
/////MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6190.".ADCONTID desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6190.".TRKYMD desc ";

	if (length($PistrLIMIT) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." limit ".$PistrLIMIT."";
	return $result; 
}

	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADJANRUIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".ADJANRUID = '".$PistrADJANRUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID ";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータスＩＤのチェック  2000.01.20
//
//	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDADJANRUIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".ADJANRUID = '".$PistrADJANRUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADJANRUID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDMEMBIDDESC() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID desc";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPYKKYMD >= '$Trkymd'";
	$ls_sql1 = $ls_sql1." and (( ".$PCTABLE_ADP6190.".DSPMAXCNT > 0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPCNT < DSPMAXCNT )";
	$ls_sql1 = $ls_sql1." or (".$PCTABLE_ADP6190.".DSPMAXCNT = 0 ))";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDTUUTI() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ((".$PCTABLE_ADP6190.".DSPYKKYMD = $PistrDSPYKKYMD";
	$ls_sql1 = $ls_sql1." or ( ".$PCTABLE_ADP6190.".DSPMAXCNT > 0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPCNT / DSPMAXCNT > 0.9 ))";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPMAXCNTM = 0";
	$ls_sql1 = $ls_sql1." )";



	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6190.".ADCONTID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLADP() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190.",".$PCTABLE_ADP6010.",".$PCTABLE_ADP6019;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".SPDKUJI in (".$PistrSPDKUJI_IN.")";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPYKKYMD >= '$Trkymd'";
	$ls_sql1 = $ls_sql1." and (( ".$PCTABLE_ADP6190.".DSPMAXCNT > 0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPCNT < DSPMAXCNT )";
	$ls_sql1 = $ls_sql1." or (".$PCTABLE_ADP6190.".DSPMAXCNT = 0 ))";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = ".$PCTABLE_ADP6010.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";

////スピードくじの利用日数は、あるか？
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".MEMBID = ".$PCTABLE_ADP6010.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".ENDYMD = '00000000'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".MONNUMGEN >'0'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLMUSEIGEN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190.",".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".SPDKUJI in (".$PistrSPDKUJI_IN.")";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPYKKYMD >= '$Trkymd'";
	$ls_sql1 = $ls_sql1." and (( ".$PCTABLE_ADP6190.".DSPMAXCNT > 0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPCNT < DSPMAXCNT )";
	$ls_sql1 = $ls_sql1." or (".$PCTABLE_ADP6190.".DSPMAXCNT = 0 ))";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = ".$PCTABLE_ADP6010.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";



	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ADCONTID ";
	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLMUSEIGENATDSPTYPE() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190.",".$PCTABLE_ADP6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".SPDKUJI in (".$PistrSPDKUJI_IN.")";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPYKKYMD >= '$Trkymd'";
	$ls_sql1 = $ls_sql1." and (( ".$PCTABLE_ADP6190.".DSPMAXCNT > 0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DSPCNT < DSPMAXCNT )";
	$ls_sql1 = $ls_sql1." or (".$PCTABLE_ADP6190.".DSPMAXCNT = 0 ))";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = ".$PCTABLE_ADP6010.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6010.".DATAFLG <>'30'";



	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".ATDSPTYPE = '".$PistrATDSPTYPE."'";

	if (length($PistrKENSAK) eq 0 ) {
	//すべて
	return $result; }else
{
/検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	return $result; 
}
$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6190.".ATDSPCNT  ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6190.".ADCONTID ";

	$ls_sql1 = $ls_sql1." limit 20";

	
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
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_INS_ADP6190_ADCONTIDMEMBID() {

//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_ADP6190."(";
	$query = $query."MEMBID";
	$query = $query.",ADCONTID";
	$query = $query.",ADJANRUID";
	$query = $query.",URL";
	$query = $query.",SPDKUJI";
	$query = $query.",DMSUBJECT";
	$query = $query.",DSPP ";
	$query = $query.",DSPMAXCNT ";
	$query = $query.",DSPYKKYMD ";
	$query = $query.",INPTYPE ";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$AdcontID."'";
	$query = $query.",'".$AdjanruID."'";
	$query = $query.",'".$Url."'";
	$query = $query.",'".$Spdkuji."'";
	$query = $query.",'".$Dmsubject."'";
	$query = $query.",'".$Dspp."'";
	$query = $query.",'".$Dspmaxcnt."'";
	$query = $query.",'".$Dspykkymd."'";
	$query = $query.",'".$Inptype."'";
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
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."ADJANRUID = '".$AdjanruID."'";
	$query = $query.",URL = '".$Url."'";
	$query = $query.",SPDKUJI = '".$Spdkuji."'";
	$query = $query.",DMSUBJECT = '".$Dmsubject."'";
	$query = $query.",DSPP = '".$Dspp."'";
	$query = $query.",DSPMAXCNT = '".$Dspmaxcnt."'";
	$query = $query.",DSPMAXCNTM = '0'";
	$query = $query.",DSPYKKYMD = '".$Dspykkymd."'";
	$query = $query.",INPTYPE = '".$Inptype."'";

////自動広告の掲載は常に初期化される
	$query = $query.",ATDSPTYPE = '0'";

	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPHCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DSPHCNT = DSPHCNT + '".$Dsphcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPFCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DSPFCNT = DSPFCNT + '".$Dspfcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPKCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DSPKCNT = DSPKCNT + '".$Dspkcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPSCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DSPSCNT = DSPSCNT + '".$Dspscnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPDCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",DSPDCNT = DSPDCNT + '".$Dspdcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPSTCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPSTCNT = DSPSTCNT + '".$Dspstcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPSMCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPSMCNT = DSPSMCNT + '".$Dspsmcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDATDSPCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPCNT = DSPCNT + '".$Dspcnt."'";
	$query = $query.",ATDSPCNT = ATDSPCNT + '".$Atdspcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDATDSPTYPE() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."ATDSPTYPE = '".$Atdsptype."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}





////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPMAXCNTM() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."DSPMAXCNTM = '".$Dspmaxcntm."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス更新  2000.01.20
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_ADP6190_ADCONTIDMEMBIDADDATDSPCNT() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6190." set ";
	$query = $query."ATDSPCNT = ATDSPCNT + 1";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  オーダーステータス削除  2000.01.24
//
//	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
//	引数 OUT  $intRet
//	
//	備考  
//  			アイネットマコト
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_DEL_ADP6190_ADCONTIDMEMBID() {

//初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_ADP6190;
	$query = $query." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";
	$query = $query." and ".$PCTABLE_ADP6190.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";
	$result = mysql_query($query);



$intRet = 0;

return $result; 
}


?>
