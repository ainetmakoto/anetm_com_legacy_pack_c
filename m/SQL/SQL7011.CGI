#!/usr/local/bin/perl
##########################################
#  オーダー明細登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_7011_DVTKNTYPEDVTKN {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_7011.".DVTKN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DVTKNMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".HSNFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_7011;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_7011.".DVTKNTYPE = '".$PistrDVTKNTYPE."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_7011.".DVTKN = '".$PistrDVTKN."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_7011.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_7011.".DVTKN ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  オーダー明細登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_7011_HSNFLG {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_7011.".DVTKN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DVTKNMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".HSNFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_7011.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_7011;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_7011.".HSNFLG = '".$PistrHSNFLG."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_7011.".DVTKNTYPE ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_7011.".DVTKN ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  オーダー明細テーブルに追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_7011_DVTKNTYPEDVTKN {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_7011."(";
	$query = $query."DVTKN";
	$query = $query.",DVTKNTYPE";
	$query = $query.",DVTKNMSG";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",HSNFLG";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$Dvtkn."'";
	$query = $query.",'".$Dvtkntype."'";
	$query = $query.",'".$Dvtknmsg."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$Hsnflg."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;




##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_7011_DVTKNTYPEDVTKNHSNFLG {

#初期化
$intRet = 1;

	$query = " update ";
	$query = $query.$PCTABLE_7011." set ";
	$query = $query."  ".$PCTABLE_7011.".HSNFLG = '".$Hsnflg."'";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_7011.".DVTKNTYPE = '".$PistrDVTKNTYPE."'";
	$query = $query." and ".$PCTABLE_7011.".DVTKN = '".$PistrDVTKN."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_7011_DVTKNTYPEDVTKN {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_7011;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_7011.".DVTKNTYPE = '".$PistrDVTKNTYPE."'";
	$query = $query." and ".$PCTABLE_7011.".DVTKN = '".$PistrDVTKN."'";
	$objDbh->do($query);

$intRet = 0;

}
1;


##########################################
#  オーダー明細テーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_7011_HSNFLG {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_7011;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_7011.".HSNFLG = '".$PistrHSNFLG."'";
	$objDbh->do($query);

$intRet = 0;

}
1;

