#!/usr/local/bin/perl
##########################################
#  メインルーチン  2001.06.01
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################

##モジュールのパス
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

$PCMOJPATH='/home/homepage/public_html/r';

#push(@INC, "/home/homepage/public_html/l/o");

use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	#ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=sub_p16strlength($load_average);

#print $TLength;
#
#exit;

	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=sub_p16strlength($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 eq 'load average:' ){

			$Spoint=$Spoint+11;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				if ($SStr eq ',' ){
					last;
				}
				$Spoint=$Spoint+$SLength;
				$SStr=substr($load_average,$Spoint,1);
				
				$ld_ave1.= $SStr

			}

		}
	
	}	

	$ld_ave = $ld_ave1;
	$ld_ave = $ld_ave + 0;
	 



#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='ru.cgi';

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

require "$PCMOJPATH/SUB/CON_RGMDB.CGI";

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




##Vcnin仮登録会員数
	$ls_sql1 = "select count(*) AS CNT from RGM_KMEMB_KHN  where  DATAFLG<>30 ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Vcnk=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Vcnk = $ref->{'CNT'};
	}

##Vcnin正式会員数

	$ls_sql1 = "select count(*) AS CNT  from RGM_MEMB_KHN where MEMBSTS=10 and DATAFLG<>30 ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Vcns=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Vcns = $ref->{'CNT'};
	}

##Vcnin本日のログイン

	$ls_sql1 = "select count(*) AS CNT  from RGM_MEMB_KHN where  LINYMD>='".$Trkymd."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Vcnl=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Vcnl = $ref->{'CNT'};
	}


##本日の入会者
	$ls_sql1 = "select count(*) AS CNT  from RGM_MEMB_KHN where MEMBSTS=10 and DATAFLG<>30  and NKYYMD>='".$Trkymd."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Vcnnky=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Vcnnky = $ref->{'CNT'};
	}


##本日の脱会者
	$ls_sql1 = "select count(*) AS CNT  from RGM_MEMB_KHN where MEMBSTS=30 and TRKYMD>='".$Trkymd."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Vcndel=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Vcndel = $ref->{'CNT'};
	}




##ツクル君ビンゴゲーム稼動数

	$ls_sql1 = "select BINGOID AS CNT  from RGM_BINGO_KHN order by BINGOID desc limit 1 ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$BingoID=0;
	while($ref = $sth->fetchrow_hashref()) {
		$BingoID = $ref->{'CNT'};
	}

	$ls_sql1 = "select count(*) AS CNT  from RGM_BINGO_MKH where DATAFLG<>30 and BINGOID='".$BingoID."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Sgk4=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Sgk4 = $ref->{'CNT'};
	}


##ツクル君ビンゴバトラーゲーム稼動数

	$ls_sql1 = "select count(*) AS CNT  from BRM_PGM_MKH where DATAFLG<>30 and TRKYMD>='".$Trkymd."'";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$Sga1=0;
	while($ref = $sth->fetchrow_hashref()) {
		$Sga1 = $ref->{'CNT'};
	}


	$Mailtitle = "【$Vcns 件突破】 $now 現在のanetm.com";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";
	&jcode'convert(*Head, "jis");
	open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
	print MAIL "Subject:$Head\n";
	print MAIL "From:$PCEMAIL_S200\n";
	print MAIL "To:$PCEMAIL_L100\n";

	#if ($hour eq '06' or $hour eq '09' or $hour eq '12' or $hour eq '15' or $hour eq '18' or $hour eq '21' or ($hour eq '23' and $min eq '59')) {
	if ($hour eq '12' or ($hour eq '23' and $min eq '59')) {
	#システムマネージャ以外は、３時間おき


#		print MAIL "Cc:$PCEMAIL_V100\n";

	}else{
	#システムマネージャは現状どおり


#		print MAIL "Cc:$PCEMAIL_V100\n";

	}

	print MAIL "Return-Path:$PCEMAIL_S200\n";
	print MAIL "Errors-To:$PCEMAIL_S200\n";


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";

	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。


	$Mailbody = "\n";
	#$Mailbody .= "お疲れ様です。RGMアイネットマコトスタッフ一同様。\n";
	$Mailbody .= "$now 現在のanetm.com\n";
	$Mailbody .= "\n";
	$Mailbody .= "ロードアベレージ: $ld_ave \n";
	$Mailbody .= "■RGM仮数 \n $Vcnk名\n";
	$Mailbody .= "■RGM正数 \n $Vcns名\n";
	$Mailbody .= "■RGM本日ログイン \n $Vcnl件\n";
	$Mailbody .= "■RGM本日入会 \n $Vcnnky名\n";
	$Mailbody .= "■RGM本日脱会 \n $Vcndel名\n";
	$Mailbody .= "■RGMビン稼 \n $Sgk4名\n";
	$Mailbody .= "■RGMビバ稼 \n $Sga1名\n";
	$Mailbody .= "\n";
	$Mailbody .= "以上、簡易的に調査。\n";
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
