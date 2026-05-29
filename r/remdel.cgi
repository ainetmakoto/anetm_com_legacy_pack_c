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

$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';


	 
require "$PCMOJPATH/SUB/SUB.CGI";



#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='rg.cgi';

$PCTABLE_6010 = 'RGM_MEMB_KHN';	  ##ユーザー基本

$PCTABLE_6050 = 'RGM_MEMB_GPL';	  ##ＧＰログ
######$PCTABLE_6050 = 'RGM_MEMB_GPL2';	  ##最新メッセージマスタ
$PCTABLE_6060 = 'RGM_MEMB_VPL';	  ##最新メッセージマスタ

##バーチャルコネクションＧＰランキング交換テーブル
$PCTABLE_6970 = 'RGM_GPODERID_MSI';	  ##バーチャルコネクションＧＰランキング交換テーブル情報明細

##ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'RGM_SPDMEMB_MST';	  ##スピードくじオーダーＩＤ値発行ログ

##ユーザー向けメール記録
$PCTABLE_UEM6080 = 'RGM_USERMAIL_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_UEM6081 = 'RGM_USERMAIL_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）

#紹介ＩＤ
$PCSYID_10 = '10';	#Ｏｐｔｉｎユーザー;
$PCSYID_20 = '20';	#めるＣＯＭユーザー;
$PCSYID_99 = '99';	#紹介者なし;



#Ｒｅｑ交換ログ区分
$PCLOGVPKBN_00 = '0';	#受信、オーナー
$PCLOGVPKBN_10 = '10';	#クリック
$PCLOGVPKBN_20 = '20';	#バーチャルコネクション宝くじ交換
$PCLOGVPKBN_90 = '90';	#管理者による付与、減算

##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();


#ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	#有効
$PCMEMBSTS_30 = '30';	#解約
$PCMEMBSTS_40 = '40';	#停止

#ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	#有効
$PCUSERSTS_30 = '30';	#解約
$PCUSERSTS_40 = '40';	#停止


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/r/images';

$PCIMAGFILE = './images';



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

require "$PCMOJPATH/SUB/CON_RGMDB.CGI";

require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6970.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";

require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

require "$PCMOJPATH/SQL/SQLUEM6080.CGI";
require "$PCMOJPATH/SQL/SQLUEM6081.CGI";

use Fcntl;
#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
use DBI;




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
	CON_RGMDB();



##開始位置
$Maxseq='0000000010';


##開始日付（配信ログは、この日付で更新していきます）
$Maxseq3=$Trkymd;




#$Msgnam="┌─────────────────────────────┐\n│いつもご愛読頂きまして誠に有難うございます。\n│この度名称が\n│\n│「My Present Bank」から「メールマガジン」\n│\n│へと変更となりました。リニューアルに伴いまして今まで以上に\n│貴方好みの情報をお送りできるようになりました。\n│ご期待ください。\n└─────────────────────────────┘\n";

$Msgnam="";

	 $| = 1;


	###########require "$PCMOJPATH/MAIL/MAIL_SUB_CHOICECLICK.CGI";
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	#require "$PCMOJPATH/MAIL/MAIL_HTMLBATMAIL.CGI";



#	#テーブルフルのエラーが発生しているので、ディスクに書き込みます。
#	SQL_ADMIN_SQL_BIG_TABLES_D();

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メインメニュー</TITLE>\n";
	print "<body>\n";


##メールの受信サイズ機能
	$Delymd=$Trkymd;

	$PistrNKYYMD=$Delymd;
	SQL_DEL_UEM6080_NKYYMD();

	print "ここまで$query<br>\n";

	SQL_DEL_UEM6081_NKYYMD();


	print "ここまで$query<br>\n";
	print "</body>\n";
	print "</HTML>\n";

exit;


sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
