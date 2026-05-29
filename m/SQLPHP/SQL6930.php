<?php
//makoto
////////////////////////////////////////////////////////////////////////////////////
//  ＵＲＬマスタＩＤのＭＡＸ値  2000.01.23
//
//	引数 IN   なし
//	引数 OUT  $intRet	戻り値
//	
//	備考  レコード件数を返します。なければ０を返します。
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_CHK_6930_MAXMGZSEQ() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_6930.".MGZSEQ) AS MAXMGZSEQ ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6930;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6930.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6930.".MGZID = '".$PistrMGZID."'";
	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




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
function SQL_CHK_6930_ALL() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6930.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MFROM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MAILTYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6930;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6930.".DATAFLG <>30";

	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6930.".STRTIM ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}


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
function SQL_CHK_6930_MGZID() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6930.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MFROM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MAILTYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6930;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6930.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6930.".DATAFLG <>30";

	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6930.".STRTIM ";

	
	$result = mysql_query($ls_sql1);

	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

return $result; 
}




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
function SQL_CHK_6930_MGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6930.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MGZCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".STRTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ENDTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MFROM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".MAILTYPEID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6930.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6930;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6930.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6930.".MGZSEQ = '".$PistrMGZSEQ."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6930.".DATAFLG <>30";

	if (strlen($PistrKENSAK) == 0 ) {
	//すべて
	}else{
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6930.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6930.".STRTIM ";

	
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
function SQL_INS_6930_MGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6930."(";
	$query = $query."MGZID ";
	$query = $query.",MGZSEQ ";
	$query = $query.",MGZCNT ";
	$query = $query.",STRYMD ";
	$query = $query.",STRTIM ";
	$query = $query.",ENDYMD ";
	$query = $query.",ENDTIM ";
	$query = $query.",MSUBJECT ";
	$query = $query.",MFROM ";
	$query = $query.",MAILTYPEID ";
	$query = $query.",ODERSTS ";
	$query = $query.",DATAFLG ";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MgzID."'";
	$query = $query.",'".$Mgzseq."'";
	$query = $query.",'".$Mgzcnt."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'".$Strtim."'";
	$query = $query.",'".$Endymd."'";
	$query = $query.",'".$Endtim."'";
	$query = $query.",'".$Msubject."'";
	$query = $query.",'".$Mfrom."'";
	$query = $query.",'".$MailtypeID."'";
	$query = $query.",'".$Odersts."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}




////////////////////////////////////////////////////////////////////////////////////
//  メールを配信しながら配信日時を更新します  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6930_MGZIDODERSTS() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6930." set ";
	$query = $query."ODERSTS = '".$Odersts."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6930.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6930.".MGZSEQ = '".$Mgzseq."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}



////////////////////////////////////////////////////////////////////////////////////
//  メールを配信しながら配信日時を更新します  2000.01.21
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function SQL_UPD_6930_MGZIDENDDATA() {

//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6930." set ";
	$query = $query."MGZCNT = '".$Mgzcnt."'";
	$query = $query.",ENDYMD = '".$Trkymd."'";
	$query = $query.",ENDTIM = '".$Trktim."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6930.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6930.".MGZSEQ = '".$Mgzseq."'";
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
function SQL_DEL_6930_MGZID() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6930;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6930.".MGZID = '".$MgzID."'";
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
function SQL_DEL_6930_MGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6930;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6930.".MGZID = '".$MgzID."'";
	$query = $query." and ".$PCTABLE_6930.".MGZSEQ = '".$Mgzseq."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


?>
