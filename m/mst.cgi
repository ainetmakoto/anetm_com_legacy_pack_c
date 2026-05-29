#!/usr/local/bin/perl
##########################################
#  Ｒｅｑｕｅｓｔｅｍ メイン　ＣＧＩ  2000.03.25
#  
#  			requestem
#  			Makoto.Tsurumaru
##########################################

##モジュールのパス
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

#$PCMOJPATH='/home/homepage/public_html/l/o';
$PCMOJPATH='/home/homepage/public_html/m';

#push(@INC, "/home/homepage/public_html/l/o");




#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='mst.cgi';

#紹介ＩＤ
$PCSYID_10 = '10';	#Ｏｐｔｉｎユーザー;
$PCSYID_20 = '20';	#めるＣＯＭユーザー;
$PCSYID_99 = '99';	#紹介者なし;

#マガジンＩＤ
$PCMGZID_01 = '1';	#ジーン先生の英会話講座
$PCMGZID_02 = '2';	#ＲＯＣＫＮＥＷＳ
$PCMGZID_03 = '3';	#ＭＯＵＳスクール

#別のメールマガジンとして管理します。（Ｄ－ＵＰメールマガジン）
$PCMGZID_04 = '4';	#Ｄ－ＵＰ＠（あっと）驚く！Eメール好きルアップ
$PCMGZID_05 = '5';	#Ｄ－ＵＰ＠（あっと）驚く！インターネット好きルアップ
$PCMGZID_06 = '6';	#Ｄ－ＵＰ＠（あっと）驚く！エクセル好きルアップ
$PCMGZID_07 = '7';	#Ｄ－ＵＰこれ知ってます？Word小ワザ＆便利ワザ
$PCMGZID_08 = '8';	#Ｄ－ＵＰチェックで覚える英文法のコツ

$PCMGZID_09 = '9';	#一石二鳥

$PCMGZID_77 = '77';	#

##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();




##########################################

#共通変数宣言#############################
$strDatabase = '';                #データーベース名
$strUser = '';                    #ユーザー名
$strPassword = '';                #パスワード
$objDbh	='';			  #データベース
$intRet = 0;			  #リターンコード 0=:正常 0<>:異常
$sth = 0;

$MembID = '';		#メンバーＩＤ
$Email = '';		#EMAILアドレス
$Hname = '';		#ハンドル名
$Pass = '';		#パスワード
$year = '';		#西暦
$mon = '';		#月
$mday = '';		#日
$hour = '';		#時
$min = '';		#分
$sec = '';		#秒
$Trkymd = '';		#登録日
$Trktim = '';		#登録時刻


##########################################



##########################################
#  共通処理  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			i2create
#  			Makoto.Tsurumaru
##########################################
#
$Title = 'ＤＵＰＣＧＩ０１';

#メール設定
#$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';
$nkfpath = '/usr/bin/nkf';

#日本語
require "jcode.pl";
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';

use Fcntl;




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

	 $| = 1;


	###########require "$PCMOJPATH/MAIL/MAIL_SUB_CHOICECLICK.CGI";
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";



	$ld_pingret='Ｗｅｂサーバーがリブートされました';

	$Mailtitle = "【MST】 $now 現在のanetm.com";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";
	&jcode'convert(*Head, "jis");
	open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
	print MAIL "Subject: $Head\n";
	print MAIL "From: $PCEMAIL_S300\n";
	print MAIL "To: $PCEMAIL_L100\n";
	print MAIL "Cc: $PCEMAIL_X100\n";
	print MAIL "Bcc: $PCEMAIL_V100\n";



	print MAIL "Return-Path:$PCEMAIL_S300\n";
	print MAIL "Errors-To:$PCEMAIL_S300\n";


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";

	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。


	$Mailbody = "\n";
	$Mailbody .= "$now 現在のwww.anetm.comサービスの状況。\n";
	$Mailbody .= "\n";
	$Mailbody .= "Ｗｅｂサーバーがリブートされました。\n";
	$Mailbody .= "至急！復旧の手続きをお願いします！\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";


	&jcode'convert(*Mailbody, "jis");


	print MAIL "$Mailbody\n";

	close(MAIL);



	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メッセージ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "$now <br>\n";
	print "$ld_ave<br> \n";
	print "$ld_ping<br> \n";
	print "$ShPing<br> \n";
	print "$ld_pingret<br> \n";
	print "$ld_last<br> \n";
	print "$ShLast<br> \n";
	print "</body>\n";
	print "</HTML>\n";


exit;
