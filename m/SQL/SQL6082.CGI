#!/usr/local/bin/perl
##########################################
#  ログイン統計  1999.12.02
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_SUMLOGIN {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_6082.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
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
sub SQL_CHK_6082_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYTIM ";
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
sub SQL_CHK_6082_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6082.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}

###MYCHOISでは、重なりが発生するため、ODERIDに切り替える


	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYYMD ";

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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";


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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_ODERIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = '".$PistrODERID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";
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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_ODERIDMEMBIDLINKFROM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";

##返信者
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID AS TOSMEMBID ";
##依頼人
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".MEMBID AS KHNMEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082.",".$PCTABLE_6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = ".$PCTABLE_6080.".ODERID";

#	#本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
#	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
#
#	#$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
#	#$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
#	#$ls_sql1 = $ls_sql1." ) ";


	#本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." ) ";


	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";

#	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".MEMBID ";
#
###オーダーＩＤを追加
#	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".ODERID ";
#

	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".ODERID ";

##オーダーＩＤを追加
	$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".MEMBID ";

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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_ODERIDMEMBIDLINKFROMODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";

##返信者
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID AS TOSMEMBID ";
##依頼人
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6080.".MEMBID AS KHNMEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082.",".$PCTABLE_6080;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".ODERID = ".$PCTABLE_6080.".ODERID";

#	#本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
#	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
#
#	#$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
#	#$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
#	#$ls_sql1 = $ls_sql1." ) ";


	#本人のメンバーIDで検索して、相手のメンバー一覧を取得します。
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_6080.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." ) ";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6080.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";

	if (length($PistrKTOMEMBID) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".MEMBID = '".$PistrKTOMEMBID."'";
	}

	#$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".MEMBID ";
#	$ls_sql1 = $ls_sql1." group by  ".$PCTABLE_6082.".ODERID ";

##オーダーＩＤを追加
	#$ls_sql1 = $ls_sql1." ,  ".$PCTABLE_6082.".ODERID ";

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
#	引数 IN   $PistrODERID  検索するメンバーＩＤ
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6082_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ODERSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DMCOUNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".SEXID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".JANRUID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".NENDAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".BRDID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6082.".KOSEIID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6082;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6082.".ODERID ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6082.".NKYYMD ";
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
sub SQL_INS_6082_ODERIDMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_6082."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",ODERSTS";
	$query = $query.",DMCOUNT";
	$query = $query.",NKYYMD";
	$query = $query.",NKYTIM";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.",SEXID ";
	$query = $query.",ADRKENID ";
	$query = $query.",JANRUID ";
	$query = $query.",NENDAIID ";
	$query = $query.",BRDID ";
	$query = $query.",KOSEIID ";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Odersts."'";
	$query = $query.",'".$Dmcount."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'10'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$SexID."'";
	$query = $query.",'".$AdrkenID."'";
	$query = $query.",'".$JanruID."'";
	$query = $query.",'".$NendaiID."'";
	$query = $query.",'".$BrdID."'";
	$query = $query.",'".$KoseiID."'";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6082_ODERIDMEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6082." set ";
	$query = $query."ODERSTS = '".$Odersts."'";
	$query = $query.",DMCOUNT = '".$Dmcount."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";

	#$query = $query.",ADRKENID = '".$AdrkenID."'";
	#$query = $query.",NENDAIID = '".$NendaiID."'";
	#$query = $query.",BRDID = '".$BrdID."'";
	#$query = $query.",KOSEIID = '".$KoseiID."'";

	$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6082.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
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
sub SQL_DEL_6082_ODERIDODERSTS30 {

#初期化
$intRet = 1;


	#$query = " update ".$PCTABLE_6082." set ";
	#$query = $query."DATAFLG = '"."30"."'";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	#$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	#$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	#$objDbh->do($query);

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6082;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$query = $query." and ".$PCTABLE_6082.".ODERSTS = '".$PCMEMBSTS_30."'";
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
sub SQL_DEL_6082_ODERID {

#初期化
$intRet = 1;


	#$query = " update ".$PCTABLE_6082." set ";
	#$query = $query."DATAFLG = '"."30"."'";
	#$query = $query.",TRKYMD = '".$Trkymd."'";
	#$query = $query.",TRKTIM = '".$Trktim."'";
	#$query = $query." where ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	#$query = $query." and ".$PCTABLE_6082.".DATAFLG <>'30'";
	#$objDbh->do($query);

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6082;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6082.".ODERID = '".$OderID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;



