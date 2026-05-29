#!/usr/local/bin/perl
##########################################
#  問題集のチェック  1999.11.22
#
#	引数 IN   $PistrMONSYUID     問題集ＩＤ
#	引数 IN   $PistrMAKMEMBID    作成したメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_8080_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8080.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8090.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".QUESTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".KBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".QUESKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8090.".SELID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8090.".SELTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8090.".SELTEXTKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8080.",".$PCTABLE_8090;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_8080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8090.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MAKMEMBID = ".$PCTABLE_8090.".MAKMEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MONSYUID = ".$PCTABLE_8090.".MONSYUID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".QUESID = ".$PCTABLE_8090.".QUESID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MAKMEMBID = '".$PistrMAKMEMBID."'";



	$ls_sql1 = $ls_sql1." order by  ";
	$ls_sql1 = $ls_sql1."   ".$PCTABLE_8090.".QUESID ";
	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_8090.".SELID ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  問題集のチェック  1999.11.22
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
sub SQL_CHK_8080_MONSYUIDMAKMEMBIDQUESID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_8080.".MONSYUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".MAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".QUESID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".QUESTEXT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".KBNID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".QUESKST ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_8080.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_8080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_8080.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MONSYUID = '".$PistrMONSYUID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".MAKMEMBID = '".$PistrMAKMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_8080.".QUESID = '".$PistrQUESID."'";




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
sub SQL_INS_8080_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_8080."(";
	$query = $query."MONSYUID";
	$query = $query.",MAKMEMBID";
	$query = $query.",QUESID";
	$query = $query.",QUESTEXT";
	$query = $query.",KBNID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MonsyuID."'";
	$query = $query.",'".$MakmembID."'";
	$query = $query.",'".$QuesID."'";
	$query = $query.",'".$Questext."'";
	$query = $query.",'".$KbnID."'";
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
sub SQL_DEL_8080_MONSYUIDMAKMEMBID {

#初期化
$intRet = 1;

	$query = " delete from  ".$PCTABLE_8080;
	$query = $query." where ";
	$query = $query."MONSYUID = '".$MonsyuID."'";
	$query = $query." and MAKMEMBID = '".$MakmembID."'";
	$query = $query." and ".$PCTABLE_8080.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


