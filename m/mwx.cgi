#!/usr/local/bin/perl
##########################################
#  めるＣＯＭ メイン　ＣＧＩ  2000.03.25
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################


##モジュールのパス
$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

#require "$PCMOJPATH/ip.cgi";
#CAL_IP01();

##新型トライアル版
#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/m';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/m';	#通常

#$PCSSL_10 = 'http://anetm.com/test/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/m';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/m/images';

$PCIMAGFILE = './images';


#ホームテスト環境
#$PCHOME_10 = 'http://anetm.com/test/m';

#ホーム本番環境
$PCHOME_10 = 'http://anetm.com/m';


##時刻を取得する
#($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) = gmtime(time + 9*60*60);
#($sec, $min, $hour, $mday, $mon, $year,$wday,$yday,$isdst) = localtime(time);

#$year += 1900;
#$year = substr($year+10000,1,4);
#$mon = substr($mon+100+1,1,2);
#$mday = substr($mday+100,1,2);
#$hour = substr($hour+100,1,2);
#$min = substr($min+100,1,2);
#$sec = substr($sec+100,1,2);

$Ipnam = $ENV{"REMOTE_ADDR"};
$Fromurlnam = $ENV{"HTTP_REFERER"};

#日本語
require 'jcode.pl';
#require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';
#use Fcntl;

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

require "$PCMOJPATH/SUB/SUB.CGI";

	#ロードアベレージを取得します
	GET_LOADAVE();

	if ($ld_ave > 20){

		DSP_CONNECT();
		exit;
	}



require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();

require "$PCMOJPATH/DSP/W.CGI";
W();


exit;
