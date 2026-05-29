#!/usr/local/bin/perl
##########################################
#  問題集情報を返します  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2040_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2040.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".TRYSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".SELID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2040.".POINT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2040.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2040.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2040.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2040.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2040.".TRYSU desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;





##########################################
#  ＷＥＢテストユーザー回答ログ  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_2040_USRANSLOG {

#初期化
$intRet = 1;


	#データチェック
	$query = " insert into ".$PCTABLE_2040."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",MEMBID";
	$query = $query.",TRYSU";
	$query = $query.",QUESID";
	$query = $query.",SELID";
	$query = $query.",POINT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Trysu."";
	$query = $query.",'".$QuesID."'";
	$query = $query.",'".$SelID."'";
	$query = $query.",".$Point."";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);

$intRet = 0;

}
1;

