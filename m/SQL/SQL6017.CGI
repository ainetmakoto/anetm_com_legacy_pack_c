#!/usr/local/bin/perl
##########################################
#  メンバー一覧  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6017.".TRKTIM ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_MGZIDCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_MGZIDEMAILHNAME {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_MGZIDEMAILHNAMEHSNYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6017.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6017.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6017.".HSNYMD <> '".$PistrHSNYMD."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6017.".MEMBID = '".$PistrMEMBID."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6017_MEMBIDMGZID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6017.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6017.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6017;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6017.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6017.".MGZID = '".$PistrMGZID."'";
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
sub SQL_INS_6017_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6017."(";
	$query = $query."MEMBID";
	$query = $query.",MGZID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$MgzID."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;







##########################################
#  メンバーまいぷれぜんとメール配信日付の更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6017_MGZIDMEMBIDHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6017." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6017.".MGZID = '".$MgzID."'";
	#$query = $query." and ".$PCTABLE_6017.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  メンバーまいぷれぜんとメール配信日付の更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6017_MGZIDHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6017." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6017.".MGZID = '".$MgzID."'";
	#$query = $query." and ".$PCTABLE_6017.".DATAFLG <>30";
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
sub SQL_DEL_6017_MEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6017."  ";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$MembID."'";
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
sub SQL_DEL_6017_THENMEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6017."  ";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_6017.".MGZID = '".$PCMGZID_01."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_02."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_03."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_09."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_10."'";
	$query = $query." ) ";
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
sub SQL_DEL_6017_DUPMEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6017."  ";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_6017.".MGZID = '".$PCMGZID_04."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_05."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_06."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_07."'";
	$query = $query." or ".$PCTABLE_6017.".MGZID = '".$PCMGZID_08."'";
	$query = $query." ) ";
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
sub SQL_DEL_6017_FANMEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6017."  ";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$MembID."'";
	$query = $query." and (".$PCTABLE_6017.".MGZID = '".$PCMGZID_11."'";
	$query = $query." ) ";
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
sub SQL_DEL_6017_MEMBIDMGZID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6017."  ";
	$query = $query." where ".$PCTABLE_6017.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6017.".MGZID = '".$PistrMGZID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
