#!/usr/local/bin/perl
##########################################
#  オーダー明細登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6915_MGZID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6915.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6915.".MGZSETSEQ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6915.".MGZSET ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6915;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6915.".MGZID = '".$PistrMGZID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6915.".MGZSETSEQ ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  オーダー明細テーブルに追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_6915_MGZID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6915."(";
	$query = $query."MGZID";
	$query = $query.",MGZSETSEQ";
	$query = $query.",MGZSET";
	$query = $query.") VALUES (";
	$query = $query."'".$MgzID."'";
	$query = $query.",".$Mgzsetseq."";
	$query = $query.",'".$Mgzset."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;






##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6915_MGZID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6915;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6915.".MGZID = '".$MgzID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;

