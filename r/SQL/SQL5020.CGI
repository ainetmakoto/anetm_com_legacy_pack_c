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
sub SQL_CHK_5020_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5020.".ANIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_5020.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_5020.".TRKTIM ";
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
sub SQL_CHK_5020_ANIIDCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_5020.".ANIID = '".$PistrANIID."'";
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
sub SQL_CHK_5020_ANIIDEMAILHNAME {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5020.".ANIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_5020.".ANIID = '".$PistrANIID."'";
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
sub SQL_CHK_5020_ANIIDEMAILHNAMEHSNYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5020.".ANIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HSNYMD ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_5020.".ANIID = '".$PistrANIID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_5020.".HSNYMD <> '".$PistrHSNYMD."'";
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
sub SQL_CHK_5020_EMAIL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5020.".ANIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_5020.".EMAIL = '".$PistrEMAIL."'";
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
sub SQL_CHK_5020_EMAILANIID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_5020.".ANIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TKRCHK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".HSNYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_5020.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_5020;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_5020.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_5020.".ANIID = '".$PistrANIID."'";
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
sub SQL_INS_5020_EMAIL {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_5020."(";
	$query = $query."EMAIL";

	$query = $query.",HNAME";
	$query = $query.",TKRCHK";

	$query = $query.",ANIID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$Email."'";

	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Tkrchk."'";

	$query = $query.",'".$AniID."'";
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
sub SQL_UPD_5020_ANIIDEMAILHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_5020." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_5020.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_5020.".ANIID = '".$AniID."'";
	#$query = $query." and ".$PCTABLE_5020.".DATAFLG <>30";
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
sub SQL_UPD_5020_ANIIDHSNYMD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_5020." set ";
	$query = $query."HSNYMD = '".$Hsnymd."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_5020.".ANIID = '".$AniID."'";
	#$query = $query." and ".$PCTABLE_5020.".DATAFLG <>30";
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
sub SQL_DEL_5020_EMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_5020."  ";
	$query = $query." where ".$PCTABLE_5020.".EMAIL = '".$Email."'";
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
sub SQL_DEL_5020_THENEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_5020."  ";
	$query = $query." where ".$PCTABLE_5020.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_5020.".ANIID = '".$PCANIID_01."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_02."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_03."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_09."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_10."'";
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
sub SQL_DEL_5020_DUPEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_5020."  ";
	$query = $query." where ".$PCTABLE_5020.".EMAIL = '".$Email."'";
	$query = $query." and (".$PCTABLE_5020.".ANIID = '".$PCANIID_04."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_05."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_06."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_07."'";
	$query = $query." or ".$PCTABLE_5020.".ANIID = '".$PCANIID_08."'";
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
sub SQL_DEL_5020_ANIIDEMAIL {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_5020."  ";
	$query = $query." where ".$PCTABLE_5020.".EMAIL = '".$Email."'";
	$query = $query." and ".$PCTABLE_5020.".ANIID = '".$AniID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
