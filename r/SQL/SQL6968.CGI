#!/usr/local/bin/perl
##########################################
#  リクエステムポイントオーダーＩＤのすべて  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  リクエステムポイントオーダーＩＤのＭＡＸ値  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_MAXODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_6968.".ODERID) AS MAXODERID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムポイントオーダー登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_MEMBIDYMDTIM {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6968.".TRKTIM desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  リクエステムポイントオーダー登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_MEMBIDYMDTIMMADA {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and (".$PCTABLE_6968.".MOSTS = ".$PCMOFLG_01;
	$ls_sql1 = $ls_sql1." or ".$PCTABLE_6968.".MOSTS = ".$PCMOFLG_02;
	$ls_sql1 = $ls_sql1." ) ";


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6968.".TRKTIM desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;



##########################################
#  リクエステムポイントオーダー登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_MEMBIDYMDTIMMIHARAI {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6968.".MOSTS = ".$PCMOFLG_01;


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".TRKYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6968.".TRKTIM desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  請求中を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_MEMBIDYMDTIMSEIKYUTYU {

#初期化
$intRet = 1;


	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".MOSTS = ".$PCMOFLG_02;


	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".SQYMD desc";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_6968.".SQYMD desc";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムポイントオーダー登録情報を返します  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_6968_ODERID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".ODERID ";

	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;




##########################################
#  リクエステムポイントオーダーテーブルに追加  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_INS_6968_ODERID {

#初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_6968."(";
	$query = $query."ODERID";
	$query = $query.",MEMBID";
	$query = $query.",GP";
	$query = $query.",MOSTS";
	$query = $query.",ATARIFLG";
	$query = $query.",ATARIKITAI";
	$query = $query.",ADCONTID";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.",ADPMEMBID";
	$query = $query.") VALUES (";
	$query = $query."'".$OderID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",".$Gp."";
	$query = $query.",".$Mosts."";
	$query = $query.",".$Atariflg."";
	$query = $query.",".$Atarikitai."";
	$query = $query.",".$AdcontID."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.",'".$AdpmembID."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

}
1;








##########################################
#  クリック分配更新  2000.06.11
#
#	引数 IN   $PistrODERID	更新するリクエステムポイントオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6968_ODERIDNYUKINSET  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6968." set ";
	$query = $query." GPKBN = ".$Gpkbn."";
	$query = $query.",GPTANYEN = '".$Gptanyen."'";
	$query = $query." where ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";
	$objDbh->do($query);



$intRet = 0;

}
1;



##########################################
#  支払い更新  2000.06.11
#
#	引数 IN   $PistrODERID	更新するリクエステムポイントオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6968_ODERIDSIHARAI  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6968." set ";
	$query = $query." MOSTS = ".$Mosts."";
	$query = $query." ,SQYMD = '".$Sqymd."'";
	$query = $query." ,SQTIM = '".$Sqtim."'";
	$query = $query." where ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";
	$query = $query." and ".$PCTABLE_6968.".MOSTS = ".$PistrMOSTS."";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  支払い更新  2000.06.11
#
#	引数 IN   $PistrODERID	更新するオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  支払済みにする
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6968_SIHARAIZUMI  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6968." set ";
	$query = $query." MOSTS = ".$Mosts."";
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6968.".MOSTS = ".$PistrMOSTS."";
	$query = $query." and ".$PCTABLE_6968.".SQYMD = '".$PistrSQYMD."'";
	$query = $query." and ".$PCTABLE_6968.".SQTIM = '".$PistrSQTIM."'";
	$query = $query." and ".$PCTABLE_6968.".MEMBID = '".$PistrMEMBID."'";
	$objDbh->do($query);



$intRet = 0;

}
1;



##########################################
#  支払い更新  2000.06.11
#
#	引数 IN   $PistrODERID	更新するオーダーＩＤ
#	引数 OUT  $intRet
#	
#	備考  支払済みにする
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_6968_HASSOUZUMI  {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_6968." set ";
	$query = $query." MOSTS = ".$Mosts."";
	$query = $query." ,ATARIFLG = ".$Atariflg."";
	$query = $query." ,ATARIKITAI = ".$Atarikitai."";
	$query = $query." ,GP = ".$Gp."";
	$query = $query." where ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";
	$query = $query." and ".$PCTABLE_6968.".MOSTS = ".$PistrMOSTS."";
	$objDbh->do($query);



$intRet = 0;

}
1;


##########################################
#  リクエステムポイントオーダーテーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6968_ODERID {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6968;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";
	$objDbh->do($query);

$intRet = 0;

}
1;



##########################################
#  リクエステムポイントオーダーテーブルから削除  2000.01.21
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_DEL_6968_TRKYMD {

#初期化
$intRet = 1;

	$query = " delete ";
	$query = $query." from ".$PCTABLE_6968;
	$query = $query." where ";
	$query = $query."  ".$PCTABLE_6968.".TRKYMD <= '".$PistrTRKYMD."'";
	$objDbh->do($query);

$intRet = 0;

}
1;
