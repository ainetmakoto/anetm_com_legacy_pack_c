#!/usr/local/bin/perl
##バックアップ
$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

$Mysqlbinpath='/usr/local/mysql/bin/';
$bakuppath='/home/homepage/BAKDBS/';
$Databasename='rdb';

#メール設定
#$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';
$nkfpath = '/usr/bin/nkf';

#日本語
require "jcode.pl";
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';

use DBI;
require "$PCMOJPATH/SUB/CON_ANMDB.CGI";
require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

require "$PCMOJPATH/SUB/SUB.CGI";


##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();



	#エンコード（シフトＪＩＳ）
	$Encoding = 'sjis';
	#キャラクタ（シフトＪＩＳ）
	$CharSet = 'Shift_JIS';
	#さらに、エンコードも行う
	#ここで、コールして処理
	parseInput($Encoding);
	#ここで処理の振り分けを行う

	#時刻を取得する
	($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) = gmtime(time + 9*60*60);
	#($sec, $min, $hour, $mday, $mon, $year,$wday,$yday,$isdst) = localtime(time);

	$year += 1900;
	$year = substr($year+10000,1,4);
	$mon = substr($mon+100+1,1,2);
	$mday = substr($mday+100,1,2);
	$hour = substr($hour+100,1,2);
	$min = substr($min+100,1,2);
	$sec = substr($sec+100,1,2);
    	$Trkymd = $year.$mon.$mday;
    	$Trktim = $hour.':'.$min.':'.$sec;

	$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";
	$week = ($y0,$y1,$y2,$y3,$y4,$y5,$y6) [$wday];
	$now = "$year/$mon/$mday($week)$hour:$min";

	#ＤＢ接続する
	CON_ANMDB();

	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";

	#データベースバックアップの作成
	$file = $bakuppath."mysqlbackuplog.txt";
	#書きこむ
	#if (!open(OUT,">>$file")) { &error('システムエラー','ファイルを書きこみオープンできません.'); }
	open(OUT,">$file") || die "Busy! : $!\n";

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<title>データベースバックアップ処理</title>\n";
	print "</HEAD>\n";
	print "<body>\n";

$logs='';

	##テーブルの構造をバックアップ
	$cmdnam = $Mysqlbinpath."mysqldump -uhomepage -pmako --add-drop-table -d ".$Databasename." > ".$bakuppath."ANMTableDropCreate.txt";
	$logs = $cmdnam." 実行しました\n";
	print OUT "$logs \n";
	system($cmdnam);

	##テーブルの一覧を取得して、テーブルごとにバックアップします
	SQL_CHK_ADMIN_TABLESALL();
	if ($intRet eq 0){
	}else{

		$r=0;

		while($ref = $sth->fetchrow_hashref()) {

			$r++;
			#if ($r>2){
			#	last;
			#}

			$TablenamMysql=$ref->{"Tables_in_".$Databasename};
			##$cmdnam = $Mysqlbinpath."mysqldump -uhomepage -pmako --add-drop-table -c ".$Databasename." ".$TablenamMysql." > ".$bakuppath.$TablenamMysql.".txt";
			$cmdnam = $Mysqlbinpath."mysqldump -uhomepage -pmako --add-drop-table  ".$Databasename." ".$TablenamMysql." > ".$bakuppath.$TablenamMysql.".txt";
			$logs = $cmdnam." 実行しました\n";
			print OUT "$logs \n";
			system($cmdnam);
		}
	}


	close(OUT);


	$Mailtitle = "【anetmbk】 $now 現在のanetm.com";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";
	&jcode'convert(*Head, "jis");
	open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
	print MAIL "Subject: $Head\n";
	print MAIL "From: $PCEMAIL_S200\n";
	print MAIL "To: $PCEMAIL_L100\n";
	#print MAIL "Cc: $PCEMAIL_X100,$PCEMAIL_X200\n";
	#print MAIL "Bcc: $PCEMAIL_V100,$PCEMAIL_V200\n";


	print MAIL "Return-Path:$PCEMAIL_S300\n";
	print MAIL "Errors-To:$PCEMAIL_S300\n";


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";
	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。


	$Mailbody = "\n";
	$Mailbody .= "$now 現在のanetm.comサービスの状況。\n";
	$Mailbody .= "$Databasename\n";
	$Mailbody .= "バックアップ処理を実施して完了しました。\n";
	$Mailbody .= "$r テーブル\n";


	&jcode'convert(*Mailbody, "jis");


	print MAIL "$Mailbody\n";

	close(MAIL);



	print "バックアップ処理　$now <br>\n";
	print "完了しました。<br> \n";
	print "</body>\n";
	print "</HTML>\n";


exit;
