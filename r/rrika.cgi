#!/usr/local/bin/perl
##########################################
#   メイン　ＣＧＩ  2000.03.25
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################

$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';

require "$PCMOJPATH/SUB/SUB.CGI";


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/r';	#通常
$PCSSL_50 = 'http://anetm.com/s';	#ＳＳＬ
$PCSSL_60 = 'http://anetm.com/s';	#通常
$PCSSL_250 = 'http://anetm.com/p';	#ＳＳＬ
$PCSSL_260 = 'http://anetm.com/p';	#通常
$PCSSL_S60 = 'http://anetm.com/s2';	#ＳＳＬ
$PCSSL_S60 = 'http://anetm.com/s2';	#通常
$PCSSL_S250 = 'http://anetm.com/p2';	#ＳＳＬ
$PCSSL_S260 = 'http://anetm.com/p2';	#通常
$PCSSL_S350 = 'http://anetm.com/z2';	#ＳＳＬ
$PCSSL_S360 = 'http://anetm.com/z2';	#通常
$PCSSL_S560 = 'http://anetm.com/s3';	#ＳＳＬ
$PCSSL_S560 = 'http://anetm.com/s3';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/r/images';

$PCIMAGFILE = './images';

#日本語
require "jcode.pl";
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';
#use Fcntl;

#共通定数宣言#############################


require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();


	SQL_CHK_6037_ALL();
	$sthm = $sth;

	if ($intRet eq 0){

	}else{

		while($ref = $sthm->fetchrow_hashref()) {
        		$Email = $ref->{'EMAIL'};
        		$MgzID = $ref->{'MGZID'};

			##会員の中に存在するかどうかをしらべ
			##存在する場合は、購読チェックをつけて
			##フリー版の解除を行います
			##さらに、ユーザー登録されていなければ
			$PistrEMAIL=$Email;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){

			}else{

				$ref = $sth->fetchrow_hashref();
	        		$MembID = $ref->{'MEMBID'};
				SQL_INS_6017_MEMBID();
				SQL_DEL_6037_MGZIDEMAIL();
			}

		}

	}


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メッセージ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "サービスの状況配信　$now <br>\n";
	print "完了しました。<br> \n";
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



