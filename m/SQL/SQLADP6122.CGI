#!/usr/local/bin/perl
##########################################
#  オーダーステータスＩＤのチェック  2000.01.20
#
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_MCMMEMBIDMSEQID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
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
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".DMMSG ";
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
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_ALLDESC {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6122.".MCMMEMBID desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".DMMSG ";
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
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_KEIKBNALLDESC {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".KEIKBN = '".$PistrKEIKBN."'";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6122.".MCMMEMBID desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".DMMSG ";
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
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_MCMMEMBIDALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_ADP6122.".DMMSG ";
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
#	引数 IN   $PistrJANRU  検索するオーダーステータスＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_ADP6122_MCMMEMBIDMSEQIDDMMSGID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_ADP6122.".MCMMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DMMSG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEIBASYO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".KEITAN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".HKBSU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6122.".MGZID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6122;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".MSEQID = '".$PistrMSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".DMMSGID = '".$PistrDMMSGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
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
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_ADP6122_MCMMEMBIDMSEQID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_ADP6122."(";
	$query = $query."MCMMEMBID";
	$query = $query.",DMMSGID";
	$query = $query.",MSEQID";
	$query = $query.",DMMSG";
	$query = $query.",KEIKBN";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query.",HKMON";
	$query = $query.",HKTUE";
	$query = $query.",HKWEB";
	$query = $query.",HKTHU";
	$query = $query.",HKFRI";
	$query = $query.",HKSAT";
	$query = $query.",HKSUN";
	$query = $query." VALUES (";
	$query = $query."'".$McmmembID."'";
	$query = $query.",'".$DmmsgID."'";
	$query = $query.",'".$MseqID."'";
	$query = $query.",'".$Dmmsg."'";
	$query = $query.",'".$Keikbn."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$Hkmon."'";
	$query = $query.",'".$Hktue."'";
	$query = $query.",'".$Hkweb."'";
	$query = $query.",'".$Hkthu."'";
	$query = $query.",'".$Hkfri."'";
	$query = $query.",'".$Hksat."'";
	$query = $query.",'".$Hksun."'";
	$query = $query.")";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_ADP6122_MCMMEMBIDMSEQID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6122." set ";
	$query = $query."DMMSG = '".$Dmmsg."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;





##########################################
#  オーダーステータス更新  2000.01.20
#
#	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_ADP6122_MCMMEMBIDMSEQIDHKBSU {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_ADP6122." set ";
	$query = $query."HKBSU = '".$Hkbsu."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  オーダーステータス削除  2000.01.24
#
#	引数 IN   $PistrJANRU	更新するオーダーステータスＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			MakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_ADP6122_MCMMEMBIDMSEQID  {

#初期化
$intRet = 1;

	$query = " delete from ".$PCTABLE_ADP6122;
	$query = $query." where ".$PCTABLE_ADP6122.".MCMMEMBID = '".$PistrMCMMEMBID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".MSEQID = '".$PistrMSEQID."'";
	$query = $query." and ".$PCTABLE_ADP6122.".DATAFLG <>30";
	$objDbh->do($query);



$intRet = 0;

}
1;

