#!/usr/local/bin/perl
##########################################
#  問題集のチェック  2000.02.11
#
#	引数 IN   $PistrMONSYUID     問題集ＩＤ
#	引数 IN   $PistrMAKMEMBID    作成したメンバーＩＤ
#	引数 IN   $PistrQUESID       問題ＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8100_MONSYUIDMAKMEMBIDQUESID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8100.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8100.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8100.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8100.".QUESKST ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_8100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8100.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8100.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8100.".QUESID = '".$PistrQUESID."'";



	$ls_sql1 = $ls_sql1." order by  ";
	$ls_sql1 = $ls_sql1."   ".$PCTABLE_8100.".QUESID ";
	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_8100.".SEQID ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  メンバー追加  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_8100_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_8100."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",QUESID";
	$query = $query.",SEQID";
	$query = $query.",QUESKST";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$QuesID."'";
	$query = $query.",'".$rrrr."'";
	$query = $query.",'".$Queskst."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  メンバーの削除  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_8100_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " delete from  ".$PCTABLE_8100;
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_8100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


