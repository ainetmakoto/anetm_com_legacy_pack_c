#!/usr/local/bin/perl
##########################################
#  セクションＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrSECID  検索するセクションＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2105_SECID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2105.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".TRYMONSYUIDMAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMENG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMJPN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2105.".SECID = '".$PistrSECID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  セクション情報を返します  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2105_SECALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2105.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".TRYMONSYUIDMAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMENG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMJPN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2105.".SECNAM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  セクション情報を返します  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_2105_SECALLORDERSECID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_2105.".SECID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".MGMGNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".TRYMONSYUIDMAKMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMENG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_2105.".SECNAMJPN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_2105;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_2105.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_2105.".SECID ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  セクションマスタ追加  1999.12.08
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_2105_SECNAM {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_2105."(";
	$query = $query."SECID";
	$query = $query.",SECNAM";
	$query = $query.",MGMGID";
	$query = $query.",MGMGNAME";
	$query = $query.",TRYMONSYUIDMAKMEMBID";
	$query = $query.",SECNAMENG";
	$query = $query.",SECNAMJPN";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$SecID."'";
	$query = $query.",'".$Secnam."'";
	$query = $query.",'".$MgmgID."'";
	$query = $query.",'".$Mgmgname."'";
	$query = $query.",'".$Trymonsyuidmakmembid."'";
	$query = $query.",'".$Secnameng."'";
	$query = $query.",'".$Secnamjpn."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  セクション更新  1999.12.08
#
#	引数 IN   $PistrSECID	更新するセクションＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_2105_SECNAM  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_2105." set ";
	$query = $query."SECNAM = '".$Secnam."'";
	$query = $query.",MGMGID = '".$MgmgID."'";
	$query = $query.",MGMGNAME = '".$Mgmgname."'";
	$query = $query.",TRYMONSYUIDMAKMEMBID = '".$Trymonsyuidmakmembid."'";
	$query = $query.",SECNAMENG = '".$Secnameng."'";
	$query = $query.",SECNAMJPN = '".$Secnamjpn."'";
	$query = $query.",DATAFLG = '"."10"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_2105.".SECID = '".$PistrSECID."'";
	$query = $query." and ".$PCTABLE_2105.".DATAFLG <>'30'";
	$objDbh->do($query);



$intRet = 0;

}
1;

