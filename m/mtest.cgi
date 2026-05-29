#!/usr/local/bin/perl
##########################################
#  メインルーチン  2001.06.01
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################

##モジュールのパス

$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

##共通設定
require "/home/homepage/public_html/rb/rdbt.cgi";

##################テストと本番で切り替えるここから##############




##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/m';	#通常
#$PCSSL_50 = 'http://anetm.com/test/s';	#ＳＳＬ
#$PCSSL_60 = 'http://anetm.com/test/s';	#通常
#$PCSSL_250 = 'http://anetm.com/test/p';	#ＳＳＬ
#$PCSSL_260 = 'http://anetm.com/test/p';	#通常
#$PCSSL_S60 = 'http://anetm.com/test/s2';	#ＳＳＬ
#$PCSSL_S60 = 'http://anetm.com/test/s2';	#通常
#$PCSSL_S250 = 'http://anetm.com/test/p2';	#ＳＳＬ
#$PCSSL_S260 = 'http://anetm.com/test/p2';	#通常
#$PCSSL_S350 = 'http://anetm.com/test/z2';	#ＳＳＬ
#$PCSSL_S360 = 'http://anetm.com/test/z2';	#通常
#$PCSSL_S650 = 'http://anetm.com/test/j';	#ＳＳＬ
#$PCSSL_S660 = 'http://anetm.com/test/j';	#通常
#$PCSSL_S750 = 'http://anetm.com/test/y';	#ＳＳＬ
#$PCSSL_S760 = 'http://anetm.com/test/y';	#通常
#$PCSSL_S850 = 'http://anetm.com/test/bb';	#ＳＳＬ
#$PCSSL_S860 = 'http://anetm.com/test/bb';	#通常


#本番環境ＣＧＩルート
$PCSSL_10   = 'https://www.anetm.com/m';	#ＳＳＬ
$PCSSL_20   = 'http://www.anetm.com/m';	#通常
$PCSSL_50   = 'https://www.anetm.com/s';	#ＳＳＬ
$PCSSL_60   = 'http://www.anetm.com/s';	#通常
$PCSSL_250  = 'https://www.anetm.com/p';	#ＳＳＬ
$PCSSL_260  = 'http://www.anetm.com/p';	#通常
$PCSSL_S50  = 'https://www.anetm.com/s2';	#ＳＳＬ
$PCSSL_S60  = 'http://www.anetm.com/s2';	#通常
$PCSSL_S250 = 'https://www.anetm.com/p2';	#ＳＳＬ
$PCSSL_S260 = 'http://www.anetm.com/p2';	#通常
$PCSSL_S350 = 'https://www.anetm.com/z2';	#ＳＳＬ
$PCSSL_S360 = 'http://www.anetm.com/z2';	#通常
$PCSSL_S450 = 'https://www.anetm.com/p3';	#ＳＳＬ
$PCSSL_S460 = 'http://www.anetm.com/p3';	#通常
$PCSSL_S550 = 'https://www.anetm.com/s3';	#ＳＳＬ
$PCSSL_S560 = 'http://www.anetm.com/s3';	#通常
$PCSSL_S650 = 'https://www.anetm.com/j';	#ＳＳＬ
$PCSSL_S660 = 'http://www.anetm.com/j';	#通常
$PCSSL_S750 = 'https://www.anetm.com/y';	#ＳＳＬ
$PCSSL_S760 = 'http://www.anetm.com/y';	#通常
$PCSSL_S850 = 'https://www.anetm.com/bb';	#ＳＳＬ
$PCSSL_S860 = 'http://www.anetm.com/bb';	#通常
$PCSSL_S950 = 'https://www.anetm.com/s4';	#ＳＳＬ
$PCSSL_S960 = 'http://www.anetm.com/s4';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://www.anetm.com/m/images';

$PCIMAGFILE = './images';



#ホームテスト環境
#$PCHOME_10 = 'http://www.anetm.com/test/m';


#ホーム本番環境
$PCHOME_10 = 'http://www.anetm.com/m';


##################テストと本番で切り替えるここまで##############

#日本語
require 'jcode.pl';
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';
#use Fcntl;









###セキュリティによるURL期限ここから



$Ipnam = $ENV{"REMOTE_ADDR"};
$Fromurlnam = $ENV{"HTTP_REFERER"};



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
	$now = "$year/$mon/$mday($week)$hour:$min:$sec";


	#$Z=$sec.$hour.$mon.$min.$mday.$year.$Ipnam;
	$Z=$sec.$hour.$mon.$min.$mday.$year;
	$z = $in{'z'};

	##メニュー表示は許す
	$SCNAM = $in{'SC'};

	if ($SCNAM eq 'GN' or $SCNAM eq 'TED' or $SCNAM eq 'TET' or $SCNAM eq 'RX' or $SCNAM eq 'R' or $SCNAM eq 'DTDTL'){
	}else{

		if (length($z) eq 0){

			$Browservir = $ENV{"HTTP_USER_AGENT"};

			if ( $Browservir =~ /Mozilla/ ) {

				print "Content-type: text/html\n\n";
				print "<HTML>\n";
				print "<HEAD>\n";
				print "<TITLE>再度ログインしてください1</TITLE>\n";
				print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
				print "</HEAD>\n";
				print "<body>\n";
				print "セキュリティのためログアウトしました。<br>\n";
				print "再度ログインしてください。<br>\n";
				print "        <a href=\"index.htm\">Topへ戻る</a> <br>\n";

				print "<hr>\n";
				#print "Z $Z<br>\n";
				#print "z $z<br>\n";
				#print "<b><font size=\"3\"><a href=$Fromurlnam >再接続する</font><br></a></font></b><br>\n";
				print "</body>\n";
				print "</HTML>\n";

				exit;
			}

		}
	}

	$z = substr($z,0,14);
	require "$PCMOJPATH/SUB/SUB.CGI";

	#一時間だけ有効
	$PistrADDTIME = -1;
	COV_TIME();


	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;


	$ODRtrk=$Kymd.$Ktim;

    	$NKymd = substr($z,10,4).substr($z,4,2).substr($z,8,2);
    	$NKtim = substr($z,2,2).':'.substr($z,6,2).':'.substr($z,0,2);

	$NOWtrk=$NKymd.$NKtim;

	if ( $ODRtrk gt $NOWtrk ){

		$Browservir = $ENV{"HTTP_USER_AGENT"};

		if ( $Browservir =~ /Mozilla/ ) {

			if ($SCNAM eq 'P' or $SCNAM eq 'DSP_MEMBTRKKAKU' or $SCNAM eq 'DSP_MEMBLOGINCHK' or $SCNAM eq 'DSP_RETPASS'
			 or $SCNAM eq 'ET' or $SCNAM eq 'ED' or $SCNAM eq 'DSP_TOIAWASEOK'  or $SCNAM eq 'DSP_SPDATARI' or $SCNAM eq 'DSP_MFMEMBKENSAKALL'
			  or $SCNAM eq 'DSP_MGZEMAIL' or $SCNAM eq 'DSP_DTMEMBKENSAKALL' or $SCNAM  eq 'DSP_ISDYUDOOK'
	                 ){
			}else{
				print "Content-type: text/html\n\n";
				print "<HTML>\n";
				print "<HEAD>\n";
				print "<TITLE>再度ログインしてください</TITLE>\n";
				print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
				print "</HEAD>\n";
				print "<body>\n";
				print "セキュリティのためログアウトしました。<br>\n";
				print "再度ログインしてください。<br>\n";
				print "        <a href=\"index.htm\">Topへ戻る</a> <br>\n";

				print "<hr>\n";
				print "</body>\n";
				print "</HTML>\n";

				exit;
			}
	
		}

	}



###セキュリティによるURL期限ここまで





	#ロードアベレージを取得します
	GET_LOADAVE();

	if ($ld_ave > 25){

		DSP_CONNECT();
		exit;
	}



#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='p.cgi';
$PCCGINAME_03='s2.cgi';
$PCCGINAME_04='p2.cgi';
$PCCGINAME_05='z2.cgi';
$PCCGINAME_06='s3.cgi';

#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
#use DBI;

	$strDatabase = 'rdb';                #データーベース名
	$strUser = 'homepage';                        #ユーザー名
	$strPassword = 'mako';                    #パスワード
	$hostname = '';

#	$strDatabase = 'testrdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = 'mako';                    #パスワード
#	$hostname = '';

#	$objDbh = DBI->connect("DBI:mysql:$strDatabase", $strUser, $strPassword);

#require "$PCMOJPATH/head01.cgi";
#CAL_HEAD01();


#STCALL
##ANM_SELECT();

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メインメニュー</TITLE>\n";
	print "<body>\n";
	print "ここまで$ls_sql1<br>\n";
	print "ここまで$intRet<br>\n";
	print "</body>\n";
	print "</HTML>\n";


exit;

