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
sub SQL_CHK_7037_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_7037.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_7037;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_7037.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_7037.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_7037.".NKYTIM ";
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
sub SQL_CHK_7037_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_7037.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_7037;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_7037.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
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
sub SQL_CHK_7037_DVTKNDVTKNTYPE {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_7037.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".SV3 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7037.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_7037;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_7037.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_7037.".DVTKN = '".$PistrDVTKN."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_7037.".DVTKNTYPE = '".$PistrDVTKNTYPE."'";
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
sub SQL_INS_7037_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_7037."(";
	$query = $query."MEMBID";
	$query = $query.",DVTKN";
	$query = $query.",DVTKNTYPE";
	$query = $query.",SV1";
	$query = $query.",SV2";
	$query = $query.",SV3";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Dvtkn."'";
	$query = $query.",'".$Dvtkntype."'";
	$query = $query.",'".$Sv1."'";
	$query = $query.",'".$Sv2."'";
	$query = $query.",'".$Sv3."'";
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
sub SQL_UPD_7037_MEMBIDDVTKN {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_7037." set ";
	$query = $query."DVTKN = '".$Dvtkn."'";
	$query = $query.",DVTKNTYPE = '".$Dvtkntype."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_7037.".DATAFLG <>30";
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
sub SQL_UPD_7037_MEMBIDSV1 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_7037." set ";
	$query = $query."SV1 = '".$Sv1."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_7037.".DATAFLG <>30";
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
sub SQL_UPD_7037_MEMBIDSV2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_7037." set ";
	$query = $query."SV2 = '".$Sv2."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_7037.".DATAFLG <>30";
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
sub SQL_UPD_7037_MEMBIDSV3 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_7037." set ";
	$query = $query."SV3 = '".$Sv3."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_7037.".DATAFLG <>30";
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
sub SQL_DEL_7037_MEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_7037."  ";
	$query = $query." where ".$PCTABLE_7037.".MEMBID = '".$PistrMEMBID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;


