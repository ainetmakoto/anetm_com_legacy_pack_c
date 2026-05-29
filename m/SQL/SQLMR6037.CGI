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
sub SQL_CHK_MR6037_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MR6037.".CMPID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_MR6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_MR6037.".TRKTIM ";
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
#	引数 IN   $PistrEMAIL  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_MR6037_CMPIDCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MR6037.".CMPID = '".$PistrCMPID."'";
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
#	引数 IN   $PistrEMAIL  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_MR6037_CMPIDEMAILHNAME {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MR6037.".CMPID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MR6037.".CMPID = '".$PistrCMPID."'";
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
#	引数 IN   $PistrEMAIL  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_MR6037_CMPIDEMAILHNAMEHSNYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MR6037.".CMPID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MR6037.".CMPID = '".$PistrCMPID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MR6037.".HSNYMD <> '".$PistrHSNYMD."'";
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
#	引数 IN   $PistrEMAIL  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_MR6037_EMAIL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MR6037.".CMPID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MR6037.".EMAIL = '".$PistrEMAIL."'";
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
#	引数 IN   $PistrEMAIL  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_MR6037_EMAILCMPID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MR6037.".CMPID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MR6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MR6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MR6037.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MR6037.".CMPID = '".$PistrCMPID."'";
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
sub SQL_INS_MR6037_EMAIL {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_MR6037."(";
	$query = $query."EMAIL";

	$query = $query.",HNAME";
	$query = $query.",TKRCHK";

	$query = $query.",CMPID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$Email."'";

	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Tkrchk."'";

	$query = $query.",'".$CmpID."'";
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
sub SQL_UPD_MR6037_CMPIDEMAILHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_MR6037." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_MR6037.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_MR6037.".CMPID = '".$CmpID."'";
	#$query = $query." and ".$PCTABLE_MR6037.".DATAFLG <>30";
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
sub SQL_UPD_MR6037_CMPIDHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_MR6037." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_MR6037.".CMPID = '".$CmpID."'";
	#$query = $query." and ".$PCTABLE_MR6037.".DATAFLG <>30";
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
sub SQL_DEL_MR6037_EMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_MR6037."  ";
	$query = $query." where ".$PCTABLE_MR6037.".EMAIL = '".$Email."'";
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
sub SQL_DEL_MR6037_THENEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_MR6037."  ";
	$query = $query." where ".$PCTABLE_MR6037.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_01."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_02."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_03."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_09."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_10."'";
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
sub SQL_DEL_MR6037_DUPEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_MR6037."  ";
	$query = $query." where ".$PCTABLE_MR6037.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_04."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_05."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_06."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_07."'";
	$query = $query." or ".$PCTABLE_MR6037.".CMPID = '".$PCCMPID_08."'";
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
sub SQL_DEL_MR6037_CMPIDEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_MR6037."  ";
	$query = $query." where ".$PCTABLE_MR6037.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_MR6037.".CMPID = '".$CmpID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
