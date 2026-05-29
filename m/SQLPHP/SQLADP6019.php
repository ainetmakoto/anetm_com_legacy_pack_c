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
function SQL_CHK_ADP6019_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6019.".SVSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMOLD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSTYPE ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6019.".TRKTIM ";
	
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
function SQL_CHK_ADP6019_SVSIDCOUNT() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_ADP6019.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MONNUMGEN >0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6019_SVSIDEMAILHNAME() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6019.".SVSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_ADP6019.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MONNUMGEN >0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6019_SVSIDEMAILHNAMEHSNYMD() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6019.".SVSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSTYPE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_ADP6019.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MONNUMGEN >0";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".STRYMD < '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".ENDYMD > '".$PistrENDYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6019_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6019.".SVSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMOLD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSTYPE ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	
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
function SQL_CHK_ADP6019_MEMBIDSVSID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6019.".SVSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".MONNUMOLD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSVAL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSYKKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSMAXCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6019.".SVSTYPE ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6019;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6019.".DATAFLG <>'30'";
	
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
function SQL_INS_ADP6019_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_ADP6019."(";
	$query = $query."MEMBID";
	$query = $query.",SVSID";
	$query = $query.",STRYMD";
	$query = $query.",ENDYMD";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",MONNUMGEN";
	$query = $query.",MONNUMOLD";
	$query = $query.",SVSNAM";
	$query = $query.",SVSVP";
	$query = $query.",SVSMONNUMGEN";
	$query = $query.",SVSVAL";
	$query = $query.",SVSYKKYMD";
	$query = $query.",SVSMAXCNT";
	$query = $query.",SVSTYPE";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$SvsID."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'".$Endymd."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$Monnumgen."'";
	$query = $query.",'".$Monnumold."'";
	$query = $query.",'".$Svsnam."'";
	$query = $query.",'".$Svsvp."'";
	$query = $query.",'".$Svsmonnumgen."'";
	$query = $query.",'".$Svsval."'";
	$query = $query.",'".$Svsykkymd."'";
	$query = $query.",'".$Svsmaxcnt."'";
	$query = $query.",'".$Svstype."'";
	$query = $query.",'10'";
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
function SQL_UPD_ADP6019_MEMBIDSVSID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query."SVSNAM = '".$Svsnam."'";
	$query = $query.",SVSVP = '".$Svsvp."'";
	$query = $query.",SVSMONNUMGEN = '".$Svsmonnumgen."'";
	$query = $query.",SVSVAL = '".$Svsval."'";
	$query = $query.",SVSYKKYMD = '".$Svsykkymd."'";
	$query = $query.",SVSMAXCNT = '".$Svsmaxcnt."'";
	$query = $query.",SVSTYPE = '".$Svstype."'";
	$query = $query.",STRYMD = '".$Strymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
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
function SQL_UPD_ADP6019_SVSIDMEMBIDSTRYMD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query."STRYMD = '".$Strymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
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
function SQL_UPD_ADP6019_SVSIDMEMBIDENDYMD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query."ENDYMD = '".$Endymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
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
function SQL_UPD_ADP6019_SVSIDMEMBIDMONNUMGENMINUS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query."MONNUMGEN = MONNUMGEN - 1";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6019.".MONNUMGEN >0";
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
function SQL_UPD_ADP6019_SVSIDMEMBIDMONNUMOLD() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query."MONNUMOLD = MONNUMGEN ";
	$query = $query.",MONNUMGEN = MONNUMGEN + '".$PistrMONNUMGEN."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_ADP6019.".MONNUMGEN >0";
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
function SQL_DEL_ADP6019_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query." DATAFLG='30' ";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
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
function SQL_DEL_ADP6019_MEMBIDSVSID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6019." set ";
	$query = $query." DATAFLG='30' ";
	$query = $query." where ".$PCTABLE_ADP6019.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".SVSID = '".$PistrSVSID."'";
	$query = $query." and ".$PCTABLE_ADP6019.".DATAFLG <>30";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}

?>
