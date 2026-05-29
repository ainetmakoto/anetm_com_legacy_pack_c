#!/usr/local/bin/perl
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
sub SQL_CHK_6040_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6040;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6040.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6040.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6040.".TRKTIM ";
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
sub SQL_CHK_6040_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6040;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6040.".DATAFLG <>'30'";
	if (sub_p16strlength($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6040.".TRKYMD ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_6040.".TRKTIM ";

##重複を避けます。
	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEI ";

	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6040.".MEMBID ";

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
sub SQL_CHK_6040_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6040.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6040.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6040;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6040.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6040.".DATAFLG <>'30'";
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
sub SQL_INS_6040_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6040."(";
	$query = $query."MEMBID";

	$query = $query.",CMPNAME";
	$query = $query.",CMPNAMEF";

	$query = $query.",SIMEI";
	$query = $query.",SIMEIF";
	$query = $query.",YBNNO";
	$query = $query.",ADRKENID";
	$query = $query.",ADRSI";
	$query = $query.",JTELNO";
	$query = $query.",FAXNO";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$Cmpname."'";
	$query = $query.",'".$Cmpnamef."'";

	$query = $query.",'".$Simei."'";
	$query = $query.",'".$Simeif."'";
	$query = $query.",'".$Ybnno."'";
	$query = $query.",'".$AdrkenID."'";
	$query = $query.",'".$Adrsi."'";
	$query = $query.",'".$Jtelno."'";
	$query = $query.",'".$Faxno."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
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
sub SQL_UPD_6040_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6040." set ";

	$query = $query."CMPNAME = '".$Cmpname."'";
	$query = $query.",CMPNAMEF = '".$Cmpnamef."'";

	$query = $query.",SIMEI = '".$Simei."'";
	$query = $query.",SIMEIF = '".$Simeif."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",ADRKENID = '".$AdrkenID."'";
	$query = $query.",ADRSI = '".$Adrsi."'";
	$query = $query.",JTELNO = '".$Jtelno."'";
	$query = $query.",FAXNO = '".$Faxno."'";

	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6040.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6040.".DATAFLG <>'30'";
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
sub SQL_DEL_6040_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6040." set ";
	$query = $query."DATAFLG = '"."30"."'";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_6040.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6040.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



