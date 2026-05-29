#!/usr/local/bin/perl
##########################################
#  ログイン統計  1999.12.02
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_SUMLOGIN {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6010.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";


	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".TRKTIM ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLANDDEL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".TRKTIM ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".TRKYMD ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".TRKTIM ";

##重複を避けます。
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".MEMBID ";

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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLKENSAK2 {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	###########$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

##重複を避けます。
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".NKYTIM ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLKENSAK3 {


#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010.",".$PCTABLE_6011;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6011.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6011.".MEMBID = ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
##重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".MEMBID ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".MEMBID ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLKENSAK4 {


#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
##重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".MEMBID ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".MEMBID ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLKENSAK7 {


#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".ODERID ";
	#######$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".DMSUBJECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".KOSEIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";


	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010.",".$PCTABLE_6080;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID = ".$PCTABLE_6080.".MEMBID ";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
##重複を避けます。

	###$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6080.".ODERID ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6080.".ODERID desc";

	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6080.".NKYYMD desc";
	#$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6080.".NKYTIM desc";

	if (length($PistrLIMIT) eq 0 ) {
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
#  メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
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
#		ｽﾃｰﾀｽに依存しません。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDALLSTS {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤとパスワードのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 IN   $PistrPASS    検索するパスワード
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDPASS {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".PASS = '".$PistrPASS."'";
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
#  メンバーＩＤとパスワードのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 IN   $PistrPASS    検索するパスワード
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDNKYYMDNKYTIM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD = '".$PistrNKYYMD."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYTIM = '".$PistrNKYTIM."'";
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
#  メンバーＩＤとパスワードのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 IN   $PistrPASS    検索するパスワード
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#		ｽﾃｰﾀｽに依存しません。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDPASSALLSTS {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  メンバーＩＤとパスワードのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 IN   $PistrPASS    検索するパスワード
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDYBNNO {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".YBNNO = '".$PistrYBNNO."'";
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
#  メンバーＩＤとパスワードのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 IN   $PistrPASS    検索するパスワード
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#		ｽﾃｰﾀｽに依存しません。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_EMAILPASSALLSTS {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".PASS = '".$PistrPASS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_EMAIL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".EMAIL = '".$PistrEMAIL."'";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_EMAILNOTMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".EMAIL = '".$PistrEMAIL."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBID <> '".$PistrMEMBID."'";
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
#  リクエステムユーザーＩＤでの紹介メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDREQMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".SYID ='".$PCSYID_10."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  めるＣＯＭメンバー紹介メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDMCMMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".SYID ='".$PCSYID_20."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##############ここからは、リクエステムに依存します#################################


##########################################
#  めるＣＯＭメンバー紹介メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDMCMMEMBIDNKYYMDSNKYYMDE {

#初期化
$intRet = 1;

	$ls_sql1 = " select COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".SYID ='".$PCSYID_20."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD <='".$PistrNKYYMDE."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  リクエステムユーザー紹介メンバーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDREQMEMBIDNKYYMDSNKYYMDE {

#初期化
$intRet = 1;

	$ls_sql1 = " select COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".OYAMEMBID = '".$PistrOYAMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".SYID ='".$PCSYID_10."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD <='".$PistrNKYYMDE."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムユーザーＩＤのチェック  1999.10.16
#
#	引数 IN   $PistrMEMBID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_MEMBIDRNKREQMEMBIDNKYYMDSNKYYMDE {

#初期化
$intRet = 1;


#めるCOMIDの募集は除外します。


	$ls_sql1 = " select  ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.", COUNT(*) AS UCNT ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";

	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".SYID ='".$PCSYID_10."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD >='".$PistrNKYYMDS."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".NKYYMD <='".$PistrNKYYMDE."'";

##重複を避けます。

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6010.".OYAMEMBID ";

	#$ls_sql1 = $ls_sql1." order by  UCNT desc limit 30 ";

	$ls_sql1 = $ls_sql1." order by  UCNT desc limit 200 ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##############ここまでは、リクエステムに依存します#################################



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
sub SQL_CHK_6010_ALLGPTOPODER {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".GP desc";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLGPWRSODER {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".GP ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLVPTOPODER {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".VP desc";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLVPWRSODER {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".VP ";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6010_ALLODERNOWRANK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".REGKBN ";


	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLD_YBNNO ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS ='10'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".NOWRANK ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".TRKYMD ";

	$ls_sql1 = $ls_sql1." limit 1 ";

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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_6010_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6010."(";
	$query = $query."MEMBID";
	$query = $query.",EMAIL";
	$query = $query.",HNAME";
	$query = $query.",PASS";
#	$query = $query.",YBNNO";
	$query = $query.",ADRKENID";
	$query = $query.",SYOKUID";
	$query = $query.",GP";
	$query = $query.",VP";
	$query = $query.",BIRTHDAYNEN";
	$query = $query.",MONTHID";
	$query = $query.",DAYID";
	$query = $query.",SEXID";
	$query = $query.",OYAMEMBID";
	$query = $query.",SYID";
	$query = $query.",IMODE";
	$query = $query.",LOGIN";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",MEMBSTS";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Email."'";
	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Pass."'";
#	$query = $query.",'".$Ybnno."'";
	$query = $query.",".$AdrkenID."";
	$query = $query.",".$SyokuID."";
	$query = $query.",".$Gp."";
	$query = $query.",".$Vp."";
	$query = $query.",'".$Birthdaynen."'";
	$query = $query.",".$MonthID."";
	$query = $query.",".$DayID."";
	$query = $query.",".$SexID."";
	$query = $query.",'".$OyamembID."'";
	$query = $query.",".$SyID."";
	$query = $query.",".$Imode."";
	$query = $query.",".$Login."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",".$Membsts."";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;











##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",SYOKUID = '".$SyokuID."'";
	$query = $query.",BIRTHDAYNEN = '".$Birthdaynen."'";
	$query = $query.",MONTHID = '".$MonthID."'";
	$query = $query.",DAYID = '".$DayID."'";
	$query = $query.",SEXID = '".$SexID."'";
	#$query = $query.",IMODE = ".$Imode."";
	#$query = $query.",LOGIN = ".$Login."";


	$query = $query.",CMPNAME = '".$Cmpname."'";
	$query = $query.",CMPNAMEF = '".$Cmpnamef."'";
	$query = $query.",SIMEI = '".$Simei."'";
	$query = $query.",SIMEIF = '".$Simeif."'";
	$query = $query.",ADRSI = '".$Adrsi."'";
	$query = $query.",JTELNO = '".$Jtelno."'";
	$query = $query.",FAXNO = '".$Faxno."'";


	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBIDISD {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	#$query = $query.",YBNNO = '".$Ybnno."'";
	#$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",SYOKUID = '".$SyokuID."'";
	$query = $query.",BIRTHDAYNEN = '".$Birthdaynen."'";
	$query = $query.",MONTHID = '".$MonthID."'";
	$query = $query.",DAYID = '".$DayID."'";
	$query = $query.",SEXID = '".$SexID."'";
	#$query = $query.",IMODE = ".$Imode."";
	#$query = $query.",LOGIN = ".$Login."";




	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;









##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBIDADR {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."YBNNO = '".$Ybnno."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",CMPNAME = '".$Cmpname."'";
	$query = $query.",CMPNAMEF = '".$Cmpnamef."'";
	$query = $query.",SIMEI = '".$Simei."'";
	$query = $query.",SIMEIF = '".$Simeif."'";
	$query = $query.",ADRSI = '".$Adrsi."'";
	$query = $query.",JTELNO = '".$Jtelno."'";
	$query = $query.",FAXNO = '".$Faxno."'";


	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;

##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."GP = ".$Gp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBADDGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."GP = GP + ".$Addgp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBVP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."VP = ".$Vp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBHEMAIL {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."HEMAIL = '".$Hemail."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBHNAME {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."HNAME = '".$Hname."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBADRKENID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."ADRKENID = ".$AdrkenID."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBJYUSYOID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."JYUSYOID = ".$JyusyoID."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBSYOKUID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."SYOKUID = ".$SyokuID."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  メンバーログインの更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBLOGIN {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";

##ログイン日付と時刻の追加
	$query = $query.",LINYMD = '".$Trkymd."'";
	$query = $query.",LINTIM = '".$Trktim."'";

	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  メンバーログインの更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBSTS {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."MEMBSTS = ".$PCMEMBSTS_30."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;





##########################################
#  メンバーＩモードのみの更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_IMODE {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."IMODE = '".$Imode."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBZENGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."ZENGP = '".$Zengp."'";
	$query = $query.",ZENRANK = '".$Zenrank."'";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBOLDGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."OLDGP = '".$Oldgp."'";
	$query = $query.",OLDRANK = '".$Oldrank."'";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBNOWGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."NOWGP = '".$Nowgp."'";
	$query = $query.",NOWRANK = '".$Nowrank."'";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBZENGPCOV {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."ZENGP = NOWGP";
	$query = $query.",ZENRANK = NOWRANK";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;





##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBOLDGPCOV {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."OLDGP = NOWGP";
	$query = $query.",OLDRANK = NOWRANK";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBNOWGPCOV {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."NOWGP = GP";
	$query = $query.",NOWRANK = -1";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$query = $query." and ".$PCTABLE_6010.".NOWRANK = -2";
	$objDbh->do($query);


$intRet = 0;

}
1;





##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBZENGPCOV {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."ZENGP = GP";
	$query = $query.",ZENRANK = -1";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$query = $query." and ".$PCTABLE_6010.".ZENRANK = -2";
	$objDbh->do($query);


$intRet = 0;

}
1;











##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBNOWGPCOV2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."NOWGP = GP";
	$query = $query.",NOWRANK = -2";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;





##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBZENGPCOV2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."ZENGP = GP";
	$query = $query.",ZENRANK = -2";
	$query = $query.",DATAFLG = "."10"."";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ";
	$query = $query." ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  メンバーＩモードのみの更新  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_REGKBN {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."REGKBN = '".$Regkbn."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>30";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  登録区分の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6010_MEMBEMAIL {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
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
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6010_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6010." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$MembID."'";
	$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



