#!/usr/local/bin/perl

#				print "Content-type: text/html\n\n";
#				print "<HTML>\n";
#				print "<HEAD>\n";
#				print "<TITLE>緊急メンテナンス中</TITLE>\n";
#				print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#				print "</HEAD>\n";
#				print "<body>\n";
#				print "緊急メンテナンス中<br>\n";
#				print "誠に申\し訳ありません。<br>\n";
#				print "2019/05/25 14:00頃まで本日はメンテナンス中です。<br>\n";
#				print "        <a href=\"index.htm\">Topへ戻る</a> <br>\n";
#
#				print "<hr>\n";
#				print "</body>\n";
#				print "</HTML>\n";
#
#				exit;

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

$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';

##共通設定
require "/home/homepage/public_html/rb/rdbt.cgi";

##################テストと本番で切り替えるここから##############


##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/r';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/r';	#通常
#$PCSSL_S850 = 'http://anetm.com/test/br';	#ＳＳＬ
#$PCSSL_S860 = 'http://anetm.com/test/br';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'https://www.anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://www.anetm.com/r';	#通常
$PCSSL_S850 = 'https://www.anetm.com/br';	#ＳＳＬ
$PCSSL_S860 = 'http://www.anetm.com/br';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://www.anetm.com/r/images';

$PCIMAGFILE = './images';



#ホームテスト環境
#$PCHOME_10 = 'http://www.anetm.com/test/r';


#ホーム本番環境
$PCHOME_10 = 'http://www.anetm.com/r';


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

		if (sub_p16strlength($z) eq 0){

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
$PCCGINAME_00='r.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='p.cgi';
$PCCGINAME_03='s2.cgi';


require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();



#STCALL
RGM_SELECT();


exit;





sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
