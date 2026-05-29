#!/usr/local/bin/perl
##########################################
#  ユーザーＩＤのＭＡＸ値  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_MAXADCONTID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_6190.".ADCONTID) AS MAXADCONTID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6190.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  メンバー一覧  1999.10.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6190.".DATAFLG <>'30'";
	if (sub_p16strlength($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

###MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6190.".ADCONTID desc ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6190.".TRKYMD desc ";

	if (sub_p16strlength($PistrLIMIT) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." limit ".$PistrLIMIT."";
	}

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADCONTID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".ADCONTID = ".$PistrADCONTID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADJANRUID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".ADJANRUID = ".$PistrADJANRUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6190.".ADCONTID ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrADCONT  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADCONTIDADJANRUID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".ADCONTID = ".$PistrADCONTID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".ADJANRUID = ".$PistrADJANRUID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADCONTIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6190.".ADJANRUID ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADCONTIDALLORDERADCONTID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6190.".ADCONTID ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  オーダーステータス情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6190_ADCONTIDALLORDERADCONTIDSPDKUJI {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".SPDKUJI = '1'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6190.".ADCONTID ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  オーダーステータスマスタ追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_6190_ADCONTID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_6190."(";
	$query = $query."ADCONTID";
	$query = $query.",ADJANRUID";
	$query = $query.",URL";
	$query = $query.",SPDKUJI";
	$query = $query.",DMSUBJECT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."".$AdcontID."";
	$query = $query.",'".$AdjanruID."'";
	$query = $query.",'".$Url."'";
	$query = $query.",'".$Spdkuji."'";
	$query = $query.",'".$Dmsubject."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6190_ADCONTID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6190." set ";
	$query = $query."ADJANRUID = '".$AdjanruID."'";
	$query = $query.",URL = '".$Url."'";
	$query = $query.",SPDKUJI = '".$Spdkuji."'";
	$query = $query.",DMSUBJECT = '".$Dmsubject."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6190.".ADCONTID = ".$PistrADCONTID."";
	$query = $query." and ".$PCTABLE_6190.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrADCONT	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6190_ADCONTID  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6190." set ";
	$query = $query."DATAFLG = "."30"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6190.".ADCONTID = ".$PistrADCONTID."";
	$query = $query." and ".$PCTABLE_6190.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

