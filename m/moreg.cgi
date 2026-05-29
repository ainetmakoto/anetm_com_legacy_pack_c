#!/usr/local/bin/perl
##########################################
#   メイン　ＣＧＩ  2000.03.25
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################

$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

require "$PCMOJPATH/SUB/SUB.CGI";


#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='m.cgi';
$PCCGINAME_03='mbg.cgi';


$PCTABLE_MR6037 = 'CMP_EMAIL_LOG';	  ##ユーザー基本


$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ
$PCTABLE_6150 = 'SOG_MEMB_MSG';	  ##最新メッセージマスタ（メンバーごと）

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）


#スーパードメイン共通
#アクセスログ
$PCTABLE_S700 = 'PUB_ACS_LOG';	

##ドロップダウン入力項目
$PCASBTYPE_100 = '100';		#未設定

##性別入力項目
$PCSEXID_110 = '110';		#男性
$PCSEXID_120 = '120';		#女性



#紹介ＩＤ
$PCSYID_10 = '10';	#あそびユーザー;
$PCSYID_20 = '20';	#;
$PCSYID_99 = '99';	#紹介者なし;


#媒体ＩＤ
$PCNETID_01 = '1';	#サイト
$PCNETID_02 = '2';	#めるまが


#ＤＭ許諾ＩＤ
$PCDMNOTID_00 = '0';	#しない
$PCDMNOTID_01 = '1';	#する


##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();



#環境(IMODE)
$PCKANKYO_00 = '0';	#ＰＣ環境(HTML)
$PCKANKYO_10 = '10';	#i-mode(HTML)
$PCKANKYO_20 = '20';	#J-skyweb(MML)
$PCKANKYO_40 = '40';	#Ezweb→au,kddi,(HDML)

$PCKANKYONAM_00 = 'ＰＣ';	#ＰＣ環境(HTML)
$PCKANKYONAM_10 = 'i-mode';	#i-mode(HTML)
$PCKANKYONAM_20 = 'J-sky';	#J-skyweb(MML)
$PCKANKYONAM_40 = 'Ezweb';	#Ezweb→au,kddi,(HDML)

#ポイント減算(マスタに情報を持つようになりました）
#####$PCOVP_10 = '10';	#掲示板への書き込み減算
#####$PCOVP_20 = '1';	#メッセージを読む減算
#####$PCOVP_30 = '5';	#メッセージへの減算

#ランキングソートＩＤ  
$PCRANKID_00 = '0';	#ＴＯＰ（トップ）
$PCRANKID_01 = '1';	#ＷＲＳ（ワースト）


#ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	#有効
$PCMEMBSTS_30 = '30';	#解約
$PCMEMBSTS_40 = '40';	#停止

#ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	#有効
$PCUSERSTS_30 = '30';	#解約
$PCUSERSTS_40 = '40';	#停止


#オーダーステータス
$PCODERSTS_10 = '10';	#問い合わせ
$PCODERSTS_31 = '31';	#入金確認待ち
$PCODERSTS_32 = '32';	#入金確認完了
$PCODERSTS_50 = '50';	#掲載準備中
$PCODERSTS_52 = '52';	#限定掲載準備中
$PCODERSTS_60 = '60';	#掲載中
$PCODERSTS_62 = '62';	#限定掲載中
$PCODERSTS_80 = '80';	#完了
$PCODERSTS_91 = '91';	#キャンセル

#Ｅメール形式区分ＩＤ
$PCEMAILTYPEID_110 = '110';	#テキスト形式
$PCEMAILTYPEID_120 = '120';	#ＨＴＭＬ形式

##実績テーブル専用（MOSTS)・・・テーブルは CMS_CLK_MST , MCL_ODER_KHN
#請求フラグ
$PCMOFLG_01 = '1';	#未払い分、未払い金額
$PCMOFLG_02 = '2';	#請求中
################$PCMOFLG_03 = '3';	#請求手続き
$PCMOFLG_04 = '4';	#支払い済み
$PCMOFLG_05 = '5';	#キャンセル


#管理者ユーザーＩＤ
$PCSYSTEMUSER_10 = '0000000S';  #サンプル
#$PCSYSTEMUSER_20 = '0000000J';  #ジーン
#$PCSYSTEMUSER_30 = '0000000L';  #メールログ
$PCSYSTEMUSER_99 = 'ZZZZZZZZZZ';  #新規登録（ゲスト）


#乗せ変えＵＲＬ
$PCNOSEKAEURL = 'http://anetm.com/a/a.cgi/SC=R&U=URL&M=MLM';
$PCNOSEKAEURL2 = 'http://anetm.com/a/a.cgi/SC=K&u=URL&n=l&m=MLM';

#載せ変え宝くじID
$PCNOSEKAEURL3 = 'RSMK-MKMS-K-SKS-MSMSS';

##################テストと本番で切り替えるここから##############




##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/m';	#通常
#$PCSSL_50 = 'http://anetm.com/test/s';	#ＳＳＬ
#$PCSSL_60 = 'http://anetm.com/test/s';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/m';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/m';	#通常
$PCSSL_50 = 'http://anetm.com/s';	#ＳＳＬ
$PCSSL_60 = 'http://anetm.com/s';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://asobomail.co.jp/a/images';

$PCIMAGFILE = './images';



#ホームテスト環境
#$PCHOME_10 = 'http://anetm.com/test/m';


#ホーム本番環境
$PCHOME_10 = 'http://anetm.com/m';


##################テストと本番で切り替えるここまで##############


###########重要なキーワード############
###########暗号化と複合化##############

##ここでは、数字を暗号化します。

#$PC_ANGO_00='~7E';
$PC_ANGO_00='~';
$PC_ANGO_00='3';
$PC_ANGO_01='/';
$PC_ANGO_02='O';
$PC_ANGO_03='l';

#$PC_ANGO_04='%25';
#$PC_ANGO_04='%';

$PC_ANGO_04='7';
$PC_ANGO_05='e';
$PC_ANGO_06='m';
$PC_ANGO_07='u';
$PC_ANGO_08='V';
$PC_ANGO_09='w';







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
require 'jcode.pl';
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';
use Fcntl;
#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
use DBI;




require "$PCMOJPATH/SUB/CON_ANMDB.CGI";


require "$PCMOJPATH/SQL/SQLMR6037.CGI";

require "$PCMOJPATH/SQL/SQL6140.CGI";
require "$PCMOJPATH/SQL/SQL6150.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";



require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";



	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
#	require "$PCMOJPATH/DSP/DSP_REQCLKCMRNDOM.CGI";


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

	#フォームから値を取得する
	GET_ANMFORM();


	if (length($Email) eq 0 ) {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}

#	if (length($Hname) eq 0 ) {
#		$InputErrMsg1 = "あなたのハンドル名を入力してください。";
#		DSP_INPUTERRMSG();
#	}



	#ＤＢ接続する
	CON_ANMDB();

	$CmpID=$in{'CMPID'};
	$Tkrchk=$in{'TKRCHK'};

	if ($Tkrchk eq '1'){
		$Tkrchk=1;
		$Melmagnames="ツクル君のメールでビンゴを今回一ゲームする";
	}elsif ($Tkrchk eq '2'){
		$Tkrchk=2;
		$Melmagnames="ツクル君のメールでビンゴをすでに遊戯中";
	}elsif ($Tkrchk eq '3'){
		$Tkrchk=3;
		$Melmagnames="必要ない";
	}else{
		$Tkrchk=0;
		$Melmagnames="今回は何もしない";
	}


	$PistrCMPID=$CmpID;
	$PistrEMAIL=$Email;
	SQL_CHK_MR6037_EMAILCMPID();

	if ($intRet eq 0){

		$PistrSINGQSTR = $Hname;
		COV_SINGQSTR();
		$Hname=$PistrSINGQSTR;


		$Sinkiflg=1;
		#ＧＰログ
		SQL_INS_MR6037_EMAIL();

		$PistrCMPID=$CmpID;
		$PistrEMAIL=$Email;
		SQL_CHK_MR6037_EMAILCMPID();
		if ($intRet eq 0){
		}else{

			$ref = $sth->fetchrow_hashref();
	
        		$Email = $ref->{'EMAIL'};
        		$Hname = $ref->{'HNAME'};

			require "$PCMOJPATH/MAIL/MAIL_MEMBTRKCMP.CGI";
			MAIL_MEMBTRKCMP();
 
		}

	}else{
		$Sinkiflg=0;
	}


	#メッセージの一覧を取得
#	$PistrMEMBID=$MembID;
#	SQL_CHK_6150_MSGIDALL();
	SQL_CHK_6140_MSGIDALL();

	#レコード件数の乱数で、ループして決定する
	if ($intRet eq 0){
		#print "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$VMsgnam = "最近・・・";
		$Reccount=0;
		$rr=$intRet;
		#乱数
		$RndmsgID = int(rand $rr);

		while($ref = $sth->fetchrow_hashref()) {
			if ($RndmsgID eq $Reccount ){
		        	$VMsgnam = $ref->{'MSGNAM'};
			}
			$Reccount++;
		}

		$PistrTAGSTR = $VMsgnam;
		COV_TAGSTR();
		$TVMsgnam=$PistrTAGSTR;
	}


##JavaScript用
$THname=~ s/\'/\\\'/ig;



$Jumpurl="http://anetm.com/r/reg.htm";

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>バーチャルコネクション</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doSaveCookie(strobjName,obj)\n";
	print "{\n";
	print "   objName = strobjName;\n";
	print "   objDay = 7;\n";
	print "\n";
	print "   objPATHName = \"/m/\";\n";
	#print "   objPATHName = \"/test/m/\";\n";
	print "   objDOMAINName = \"anetm.com\";\n";
	print "\n";
	print "   setDay = new Date();\n";
	print "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	print "   strDay = setDay.toGMTString();\n";
	print "\n";
	print " \n";
	print "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
	print "\n";
	print "\n";
	print "}\n";
	print "\n";
	print "doSaveCookie('ud','1');\n";
	print "doSaveCookie('mp','');\n";
	print "doSaveCookie('ad','$Jumpurl');\n";
	print "doSaveCookie('gy','$GyomembID');\n";
	print "doSaveCookie('oy','$AMcmmembID');\n";
	print "doSaveCookie('sy','$SyozaiID');\n";
	print "doSaveCookie('at','$Atarinam');\n";
	print "doSaveCookie('pc','$Atarikitai');\n";
	print "doSaveCookie('cn','$Sinkiflg');\n";
	print "doSaveCookie('ke','$WWAUID');\n";
	print "doSaveCookie('nn','$AMseqID');\n";
	print "doSaveCookie('ki','$Cimg2');\n";
	print "doSaveCookie('pr','0');\n";
	print "doSaveCookie('em','$Email');\n";

	print "doSaveCookie('hn','$THname');\n";
	print "doSaveCookie('ms','$TVMsgnam');\n";

	print "\n";
	print "\n";


##フレームを呼び出します。

	print "document.location.href = 'http://anetm.com/m/mcmpf.htm';\n";
	print "//-->\n";
	print "</script>\n";




	#print "</body>\n";
	print "</HTML>\n";



exit;





