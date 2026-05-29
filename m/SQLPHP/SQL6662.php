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
function SQL_CHK_6662_CLKMGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6662;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6662.".CLKMGZID = '".$PistrCLKMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".MGZSEQ = '".$PistrMGZSEQ."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6662.".MELMAGSEQ ";

	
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
function SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMD() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6662;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6662.".CLKMGZID = '".$PistrCLKMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".MGZSEQ = '".$PistrMGZSEQ."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".STRYMD = '".$PistrSTRYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6662.".MELMAGSEQ ";

	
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
function SQL_CHK_6662_CLKMGZIDMGZSEQSTRYMDENDYMD() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6662;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6662.".CLKMGZID = '".$PistrCLKMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".MGZSEQ = '".$PistrMGZSEQ."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".STRYMD <= '".$PistrSTRYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".ENDYMD >= '".$PistrENDYMD."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".STRYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".ENDYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".MELMAGSEQ ";

	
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
function SQL_CHK_6662_CLKMGZIDMGZSEQDESC() {

//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MGZSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".STRYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".ENDYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6662.".MELMAGX ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6662;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6662.".CLKMGZID = '".$PistrCLKMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6662.".MGZSEQ = '".$PistrMGZSEQ."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6662.".CLKMGZID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".STRYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".ENDYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6662.".MELMAGSEQ ";

	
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
function SQL_INS_6662_CLKMGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6662."(";
	$query = $query."CLKMGZID";
	$query = $query.",MGZSEQ";
	$query = $query.",STRYMD";
	$query = $query.",ENDYMD";
	$query = $query.",MELMAGSEQ";
	$query = $query.",MELMAGX";
	$query = $query.") VALUES (";
	$query = $query."'".$ClkmgzID."'";
	$query = $query.",'".$Mgzseq."'";
	$query = $query.",'".$Strymd."'";
	$query = $query.",'".$Endymd."'";
	$query = $query.",'".$Melmagseq."'";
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
function SQL_DEL_6662_CLKMGZIDMGZSEQ() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6662;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6662.".CLKMGZID = '".$ClkmgzID."'";
	$query = $query." and ".$PCTABLE_6662.".MGZSEQ = '".$Mgzseq."'";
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
function SQL_DEL_6662_CLKMGZIDMGZSEQSTRYMD() {

//初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6662;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6662.".CLKMGZID = '".$ClkmgzID."'";
	$query = $query." and ".$PCTABLE_6662.".MGZSEQ = '".$Mgzseq."'";
	$query = $query." and ".$PCTABLE_6662.".STRYMD = '".$Strymd."'";
	$result = mysql_query($query);

$intRet = 0;

return $result; 
}


?>
