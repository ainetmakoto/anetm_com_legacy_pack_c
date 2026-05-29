<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ログイン統計  1999.12.02
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6100_SUMLOGIN() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6100.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6100.".DATAFLG <>'30'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


////////////////////////////////////////////////////////////////////////////////////
//  ユーザーＩＤのＭＡＸ値  2000.01.20
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6100_MAXSOGID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_6100.".SOGID) AS MAXSOGID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6100.".DATAFLG <>30";
	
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
function SQL_CHK_6100_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6100.".TRKTIM ";
	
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
function SQL_CHK_6100_ALLANDDEL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6100.".TRKTIM ";
	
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
function SQL_CHK_6100_ALLKENSAK() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6100.".DATAFLG <>'30'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6100.".TRKTIM ";
	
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
function SQL_CHK_6100_MEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6100.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	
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
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6100_SOGID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6100.".SOGID = '".$PistrSOGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	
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
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6100_SOGIDSEQIDMEMBID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6100.".SOGID = '".$PistrSOGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".SEQID = '".$PistrSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	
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
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6100_FSID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HNAME AS THNAME";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6100.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME AS UHNAME";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6100.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6100.".FSID = '".$PistrFSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS = 10";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".MEMBID = ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	//$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".NKYYMD ";
	//$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6100.".MEMBID ";

	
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
function SQL_INS_6100_MEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6100."(";
	$query = $query."SOGID";
	$query = $query.",SEQID";
	$query = $query.",MEMBID";
	$query = $query.",HNAME";
	$query = $query.",HP";
	$query = $query.",SP";
	$query = $query.",HPMAX";
	$query = $query.",SPMAX";
	$query = $query.",EXP";
	$query = $query.",ACP";
	$query = $query.",DFP";
	$query = $query.",FSID";
	$query = $query.",SOGSTS";
	$query = $query.",LOGIN";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$SogID."'";
	$query = $query.",'".$SeqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Hp."'";
	$query = $query.",'".$Sp."'";
	$query = $query.",'".$Hpmax."'";
	$query = $query.",'".$Spmax."'";
	$query = $query.",'".$Exp."'";
	$query = $query.",'".$Acp."'";
	$query = $query.",'".$Dfp."'";
	$query = $query.",'".$FsID."'";
	$query = $query.",".$Sogsts."";
	$query = $query.",".$Login."";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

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
function SQL_INS_6100_ROCKMEMBID() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6100."(";
	$query = $query."SOGID";
	$query = $query.",SEQID";
	$query = $query.",MEMBID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$SogID."'";
	$query = $query.",'".$SeqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.","."10"."";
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
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6100_MEMBID() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6100." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6100.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  ログインの更新  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6100_MEMBIDLOGIN() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6100." set ";
	$query = $query."LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6100.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6100.".SOGID = '".$SogID."'";
	$query = $query." and ".$PCTABLE_6100.".SEQID = '".$SeqID."'";
	$query = $query." and ".$PCTABLE_6100.".DATAFLG <>'30'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  能力値の更新  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6100_MEMBIDNORYOKU() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6100." set ";
	$query = $query."HNAME = '".$Hname."'";
	$query = $query.",HP = ".$Hp."";
	$query = $query.",SP = ".$Sp."";
	$query = $query.",HPMAX = ".$Hpmax."";
	$query = $query.",SPMAX = ".$Spmax."";
	$query = $query.",EXP = ".$Exp."";
	$query = $query.",ACP = ".$Acp."";
	$query = $query.",DFP = ".$Dfp."";
	$query = $query.",FSID = ".$FsID."";
	$query = $query.",SOGSTS = ".$Sogsts."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6100.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6100.".SOGID = '".$SogID."'";
	$query = $query." and ".$PCTABLE_6100.".SEQID = '".$SeqID."'";
	$query = $query." and ".$PCTABLE_6100.".DATAFLG <>'30'";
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
function SQL_DEL_6100_MEMBID() {

//初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6100."  ";
	$query = $query." where ".$PCTABLE_6100.".MEMBID = '".$MembID."'";
	$result = mysql_query($query);


$intRet = 0;

return $result; 
}

?>
