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
sub SQL_CHK_6052_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6052.".GETCOINID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANNOW ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GPKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052;
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6052.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6052.".TRKTIM ";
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
sub SQL_CHK_6052_GETCOINIDCOUNT {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."COUNT(*) AS HCOUNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6052.".MEMBID";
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
sub SQL_CHK_6052_GETCOINIDEMAILHNAME {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6052.".GETCOINID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANNOW ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GPKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6052.".MEMBID";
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
sub SQL_CHK_6052_GETCOINIDEMAILHNAMEHSNYMD {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6052.".GETCOINID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANNOW ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GPKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6052.".MEMBID";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6052.".HSNYMD <> '".$PistrHSNYMD."'";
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
sub SQL_CHK_6052_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6052.".GETCOINID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANNOW ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GPKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6052.".GETCOINID ";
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
sub SQL_CHK_6052_MEMBIDGETCOINID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6052.".GETCOINID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GETCOINZANNOW ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".GPKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6052.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6052;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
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
sub SQL_INS_6052_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6052."(";
	$query = $query."MEMBID";
	$query = $query.",GETCOINID";
	$query = $query.",GETCOINZANMAX";
	$query = $query.",GETCOINZANNOW";
	$query = $query.",GPKBN";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$GetcoinID."'";
	$query = $query.",'".$Getcoinzanmax."'";
	$query = $query.",'".$Getcoinzannow."'";
	$query = $query.",'".$Gpkbn."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'"."10"."'";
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
sub SQL_UPD_6052_GETCOINIDMEMBIDADDGETCOINZANNOW {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6052." set ";
	$query = $query."GETCOINZANNOW = GETCOINZANNOW + $Addcoinzannow";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	#$query = $query." and ".$PCTABLE_6052.".DATAFLG <>30";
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
sub SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6052." set ";
	$query = $query."GETCOINZANNOW = GETCOINZANNOW-1";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	#$query = $query." and ".$PCTABLE_6052.".DATAFLG <>30";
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
sub SQL_DEL_6052_MEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6052."  ";
	$query = $query." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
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
sub SQL_DEL_6052_MEMBIDGETCOINID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_6052."  ";
	$query = $query." where ".$PCTABLE_6052.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6052.".GETCOINID = '".$PistrGETCOINID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
