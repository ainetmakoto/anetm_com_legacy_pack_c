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
sub SQL_CHK_R6037_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6037.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_R6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_R6037.".TRKTIM ";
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
sub SQL_CHK_R6037_MGZIDCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6037.".MGZID = '".$PistrMGZID."'";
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
sub SQL_CHK_R6037_MGZIDEMAILHNAME {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6037.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6037.".MGZID = '".$PistrMGZID."'";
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
sub SQL_CHK_R6037_MGZIDEMAILHNAMEHSNYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6037.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6037.".MGZID = '".$PistrMGZID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6037.".HSNYMD <> '".$PistrHSNYMD."'";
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
sub SQL_CHK_R6037_EMAIL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6037.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6037.".EMAIL = '".$PistrEMAIL."'";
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
sub SQL_CHK_R6037_EMAILMGZID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_R6037.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_R6037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_R6037;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_R6037.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_R6037.".MGZID = '".$PistrMGZID."'";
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
sub SQL_INS_R6037_EMAIL {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_R6037."(";
	$query = $query."EMAIL";
	$query = $query.",MGZID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$Email."'";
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
sub SQL_UPD_R6037_MGZIDEMAILHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6037." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6037.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_R6037.".MGZID = '".$MgzID."'";
	#$query = $query." and ".$PCTABLE_R6037.".DATAFLG <>30";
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
sub SQL_UPD_R6037_MGZIDHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_R6037." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_R6037.".MGZID = '".$MgzID."'";
	#$query = $query." and ".$PCTABLE_R6037.".DATAFLG <>30";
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
sub SQL_DEL_R6037_EMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6037."  ";
	$query = $query." where ".$PCTABLE_R6037.".EMAIL = '".$Email."'";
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
sub SQL_DEL_R6037_THENEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6037."  ";
	$query = $query." where ".$PCTABLE_R6037.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_R6037.".MGZID = '".$PCMGZID_01."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_02."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_03."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_09."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_10."'";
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
sub SQL_DEL_R6037_DUPEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6037."  ";
	$query = $query." where ".$PCTABLE_R6037.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_R6037.".MGZID = '".$PCMGZID_04."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_05."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_06."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_07."'";
	$query = $query." or ".$PCTABLE_R6037.".MGZID = '".$PCMGZID_08."'";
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
sub SQL_DEL_R6037_MGZIDEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_R6037."  ";
	$query = $query." where ".$PCTABLE_R6037.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_R6037.".MGZID = '".$MgzID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
