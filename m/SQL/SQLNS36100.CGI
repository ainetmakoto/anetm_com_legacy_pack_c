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
sub SQL_CHK_NS36100_SUMLOGIN {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."SUM(".$PCTABLE_NS36100.".LOGIN) AS SUMLOGIN ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;

##########################################
#  ユーザーＩＤのＭＡＸ値  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_MAXSOGID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_NS36100.".SOGID) AS MAXSOGID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_NS36100.".DATAFLG <>30";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount = $sth->rows;

$intRet = $reccount;

}
1;


##########################################
#  ユーザーＩＤのＭＡＸ値  2000.01.20
#
#	引数 IN   なし
#	引数 OUT  $intRet	戻り値
#	
#	備考  レコード件数を返します。なければ０を返します。
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_MAXSEQIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1."MAX(".$PCTABLE_NS36100.".SEQID) AS MAXSEQID ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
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
sub SQL_CHK_NS36100_ALL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_NS36100.".TRKTIM ";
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
sub SQL_CHK_NS36100_ALLANDDEL {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_NS36100.".TRKTIM ";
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
sub SQL_CHK_NS36100_ALLKENSAK {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1." , ".$PCTABLE_NS36100.".TRKTIM ";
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
sub SQL_CHK_NS36100_MEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_SOGID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_SOGIDSEQIDMEMBID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_FSID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME AS THNAME";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";


	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME AS UHNAME";


	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_NS36100.".FSID = '".$PistrFSID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".MEMBSTS = 10";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".MEMBID = ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".NKYYMD ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_NS36100.".MEMBID ";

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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_CHK_NS36100_ALLFSID {

#初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_NS36100.".SOGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HNAME AS THNAME";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".HPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SPMAX ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".EXP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DFP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".FSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SOGSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TRKTIM ";


	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".TAMAGOKAISU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEENNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ESA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".CMDSELECT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEIQUIZ ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SEISITI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".SAISTA ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".RANDVAL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".ACTIONP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DAYLYGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".DP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCLOR ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BCOS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BGOBI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_NS36100.".BSEIKAKU ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME AS UHNAME";


	$ls_sql1 = $ls_sql1." from ".$PCTABLE_NS36100.",".$PCTABLE_6010;
	$ls_sql1 = $ls_sql1." where ";
	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6010.".MEMBSTS = 10";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".MEMBID = ".$PCTABLE_6010.".MEMBID ";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";
	if (length($PistrKENSAK) eq 0 ) {
	#すべて
	}else{
	#検索条件をさらに
		$ls_sql1 = $ls_sql1." and ".$PistrKENSAK;
	}
	#$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_6010.".NKYYMD ";
	#$ls_sql1 = $ls_sql1." , ".$PCTABLE_6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1." order by  ".$PCTABLE_NS36100.".MEMBID ";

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
sub SQL_INS_NS36100_MEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_NS36100."(";
	$query = $query."SOGID";
	$query = $query.",SEQID";
	$query = $query.",MEMBID";
	$query = $query.",HNAME";
	$query = $query.",HP";
	$query = $query.",SP";
	$query = $query.",HPMAX";
	$query = $query.",SPMAX";
	$query = $query.",EXP";
	$query = $query.",ACP";
	$query = $query.",DFP";
	$query = $query.",FSID";

	$query = $query.",TAMAGO";
	$query = $query.",CMD";
	$query = $query.",TAMAGOKAISU";
	$query = $query.",SEENNO";
	$query = $query.",ESA";
	$query = $query.",CMDSELECT";
	$query = $query.",SEIMON";
	$query = $query.",SEIQUIZ";
	$query = $query.",SEISITI";
	$query = $query.",SAISTA";
	$query = $query.",RANDVAL";

	$query = $query.",ACTIONP";


	$query = $query.",DP";
	$query = $query.",BCLOR";
	$query = $query.",BCOS";
	$query = $query.",BGOBI";
	$query = $query.",BSEIKAKU";


	$query = $query.",SOGSTS";
	$query = $query.",LOGIN";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$SogID."'";
	$query = $query.",'".$SeqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.",'".$Hname."'";
	$query = $query.",'".$Hp."'";
	$query = $query.",'".$Sp."'";
	$query = $query.",'".$Hpmax."'";
	$query = $query.",'".$Spmax."'";
	$query = $query.",'".$Exp."'";
	$query = $query.",'".$Acp."'";
	$query = $query.",'".$Dfp."'";
	$query = $query.",'".$FsID."'";

	$query = $query.",'".$Tamago."'";
	$query = $query.",'".$Cmd."'";
	$query = $query.",'".$Tamagokaisu."'";
	$query = $query.",'".$Seenno."'";
	$query = $query.",'".$Esa."'";
	$query = $query.",'".$Cmdselect."'";
	$query = $query.",'".$Seimon."'";
	$query = $query.",'".$Seiquiz."'";
	$query = $query.",'".$Seisiti."'";
	$query = $query.",'".$Saista."'";
	$query = $query.",'".$Randval."'";

	$query = $query.",'".$Actionp."'";

	$query = $query.",'".$Dp."'";
	$query = $query.",'".$Bclor."'";
	$query = $query.",'".$Bcos."'";
	$query = $query.",'".$Bgobi."'";
	$query = $query.",'".$Bseikaku."'";

	$query = $query.",'".$Sogsts."'";
	$query = $query.",'".$Login."'";
	$query = $query.",'"."10"."'";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query." )";
	$objDbh->do($query);

$intRet = 0;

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
sub SQL_INS_NS36100_ROCKMEMBID {

#初期化
$intRet = 1;

	$query = " insert into ".$PCTABLE_NS36100."(";
	$query = $query."SOGID";
	$query = $query.",SEQID";
	$query = $query.",MEMBID";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM";
	$query = $query.") VALUES (";
	$query = $query."'".$SogID."'";
	$query = $query.",'".$SeqID."'";
	$query = $query.",'".$MembID."'";
	$query = $query.","."10"."";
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
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBID {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."EMAIL = '".$Email."'";
	$query = $query.",HNAME = '".$Hname."'";
	$query = $query.",PASS = '".$Pass."'";
	$query = $query.",YBNNO = '".$Ybnno."'";
	$query = $query.",LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDLOGIN {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."LOGIN = ".$Login."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  能力値の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDNORYOKU {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."HNAME = '".$Hname."'";
	$query = $query.",HP = ".$Hp."";
	$query = $query.",SP = ".$Sp."";
	$query = $query.",HPMAX = ".$Hpmax."";
	$query = $query.",SPMAX = ".$Spmax."";
	$query = $query.",EXP = ".$Exp."";
	$query = $query.",ACP = ".$Acp."";
	$query = $query.",DFP = ".$Dfp."";


	$query = $query.",DP = '".$Dp."'";
	$query = $query.",BCLOR = '".$Bclor."'";
	$query = $query.",BCOS = '".$Bcos."'";
	$query = $query.",BGOBI = '".$Bgobi."'";
	$query = $query.",BSEIKAKU = '".$Bseikaku."'";

	$query = $query.",FSID = ".$FsID."";
	$query = $query.",SOGSTS = ".$Sogsts."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  能力値の更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDNORYOKU2 {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."TAMAGO = '".$Tamago."'";
	$query = $query.",CMD = ".$Cmd."";
	$query = $query.",TAMAGOKAISU = ".$Tamagokaisu."";
	$query = $query.",SEENNO = ".$Seenno."";
	$query = $query.",ESA = ".$Esa."";
	$query = $query.",CMDSELECT = ".$Cmdselect."";
	$query = $query.",SEIMON = ".$Seimon."";
	$query = $query.",SEIQUIZ = ".$Seiquiz."";
	$query = $query.",SEISITI = ".$Seisiti."";
	$query = $query.",SAISTA = ".$Saista."";
	$query = $query.",RANDVAL = ".$Randval."";
	$query = $query.",ACTIONP = '".$Actionp."'";
	#$query = $query.",DAYLYGP = '".$Daylygp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDRANDVAL {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."RANDVAL = '".$Randval."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDACTIONP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."ACTIONP = '".$Actionp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;


##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDDAYLYGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."DAYLYGP = '".$Daylygp."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;




##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDADDDAYLYGP {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."DAYLYGP = DAYLYGP + ".$ADDDaylygp."";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
	$objDbh->do($query);


$intRet = 0;

}
1;



##########################################
#  ログインの更新  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub SQL_UPD_NS36100_MEMBIDRUNCOM {

#初期化
$intRet = 1;

	$query = " update ".$PCTABLE_NS36100." set ";
	$query = $query."RUNCOM1 = '".$Runcom1."'";
	$query = $query.",RUNCOM2 = '".$Runcom2."'";
	$query = $query.",RUNCOM3 = '".$Runcom3."'";
	$query = $query.",RUNCOM4 = '".$Runcom4."'";
	$query = $query.",RUNCOM5 = '".$Runcom5."'";
	$query = $query.",RUNCOM6 = '".$Runcom6."'";
	$query = $query.",RUNCOM7 = '".$Runcom7."'";
	$query = $query.",RUNCOM8 = '".$Runcom8."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SOGID = '".$PistrSOGID."'";
	$query = $query." and ".$PCTABLE_NS36100.".SEQID = '".$PistrSEQID."'";
	$query = $query." and ".$PCTABLE_NS36100.".DATAFLG <>'30'";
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
sub SQL_DEL_NS36100_MEMBID {

#初期化
$intRet = 1;

	$query = " delete  from ".$PCTABLE_NS36100."  ";
	$query = $query." where ".$PCTABLE_NS36100.".MEMBID = '".$PistrMEMBID."'";
	$objDbh->do($query);


$intRet = 0;

}
1;
