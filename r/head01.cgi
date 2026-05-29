#!/usr/local/bin/perl
##########################################
#  メニュー表\示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub CAL_HEAD01 {


#ＣＧＩの名称
$PCCGINAME_00='r.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='p.cgi';
$PCCGINAME_03='s2.cgi';
$PCCGINAME_09='br.cgi';


###マスタ関連　１０００、６２００～６６００
$PCTABLE_1000 = 'ANM_OSTS_MST';  ##オーダーステータスマスタ	

#ツクル君のメールでビンゴ（３４００番台）
$PCTABLE_3410 = 'RGM_BINGO_KHN';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3412 = 'RGM_BINGO_NXT';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3420 = 'RGM_BINGOID_MST';  ##ツクル君のメールでビンゴ次のレースIDＩＤ値情報（１レコードのみ）
$PCTABLE_3430 = 'RGM_BINGO_MKH';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3440 = 'RGM_BINGO_MOZ';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細

#システム系

#システムマスタ
$PCTABLE_5010 = 'RGM_VC_SYS';	
$PCTABLE_5020 = 'ANI_EMAIL_LOG';	

$PCTABLE_6000 = 'RGM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'RGM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6012 = 'RGM_MEMB_LOC';	  ##ユーザー基本
$PCTABLE_6013 = 'RGM_MEMB_ADP';	  ##ユーザー基本
$PCTABLE_6017 = 'RGM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_6020 = 'RGM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'RGM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

#$PCTABLE_6040 = 'RGM_MEMB_ADR';	  ##住所
$PCTABLE_6050 = 'RGM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6052 = 'RGM_MEMB_CIN';	  ##ＧＰログ
$PCTABLE_6060 = 'RGM_MEMB_VPL';	  ##最新メッセージマスタ

$PCTABLE_6066 = 'RGM_MEMBEMAIL_NGS';	  ##宛名不明ログ
$PCTABLE_6067 = 'RGM_EMAIL_NGS';	  ##宛名不明ログ（フリー）

$PCTABLE_6071 = 'RGM_ODERID_MST';	  ##ポイント変換オーダーテーブル（オーダーID採番用１レコード）

$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

###マスタ関連　１０００、６２００～６６００
$PCTABLE_6330 = 'ANM_ADRKEN_MST';  ##都道府県マスタ
$PCTABLE_6380 = 'ANM_MONTH_MST';  ##月マスタ
$PCTABLE_6390 = 'ANM_DAY_MST';  ##日マスタ


$PCTABLE_6470 = 'ANM_RANK_MST';  ##ＲＡＮＫマスタ
$PCTABLE_6480 = 'ANM_MAILTYPE_MST';  ##Ｅメールタイプマスタ

$PCTABLE_6540 = 'ANM_YEAR_MST';  ##西暦年マスタ

$PCTABLE_6662 = 'ANM_CLKMGZ_MST';	  ##マガジンメッセージマスタ

##メールマガジン
$PCTABLE_6910 = 'RGM_MGZ_KHN';	  ##メールマガジン基本
$PCTABLE_6914 = 'RGM_MGZ_IMG';  ###メールマガジンイメージ
$PCTABLE_6915 = 'RGM_MGZ_SET';  ###メールマガジン説明
$PCTABLE_6920 = 'RGM_MGZID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）
$PCTABLE_6930 = 'RGM_MGZ_DMD';  ###メールマガジン配信記録（予約情報と実績情報）
$PCTABLE_6931 = 'RGM_MGZ_DMS';  ###メールマガジン内容（この情報は、毎回初期化されます）

##ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'RGM_SPDMEMB_MST';	  ##スピードくじオーダーＩＤ値発行ログ

##ＧＰランキング交換テーブル
$PCTABLE_6970 = 'RGM_GPODERID_MSI';	  ##ＧＰランキング交換テーブル情報明細
$PCTABLE_6972 = 'RGM_GPODERID_DMS';	  ##ＧＰランキング交換テーブル情報明細


###スピードプロモーションから
$PCTABLE_ADP6010 = 'ADP_MEMB_KHN';  ##スピードプロモーションメンバー基本
$PCTABLE_ADP6019 = 'ADP_MEMB_SVS';  ###サービス利用マスタ
#広告とメッセージマスタ
$PCTABLE_ADP6190 = 'ADP_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_ADP6191 = 'ADP_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

$PCTABLE_IM6019 = 'RGM_EMUMEMB_MST';	  ##ユーザー基本



##ユーザー向けメール記録
$PCTABLE_UEM6080 = 'RGM_USERMAIL_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_UEM6081 = 'RGM_USERMAIL_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）


#マガジンＩＤ
$PCMGZID_01 = '1';	#会報誌
$PCMGZID_02 = '2';	#予\告通知

$PCMGZID_03 = '3';	#まだみかん

$PCMGZID_04 = '4';	#会報誌i-mode（必須）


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

#登録区分ID
$PCREGKBNID_00 = '0';	#デフォルト
$PCREGKBNID_01 = '1';	#メールアドレスのみ
$PCREGKBNID_02 = '2';	#有料


#メールアドレス設定
#$PCEMAIL_10 = 'info@requestem.com';
#$PCEMAIL_20 = 'tech@requestem.com';


##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();

##Bodyカラー
$Formbgcolor=' bgcolor="#009900" ';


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
#require 'jcode.pl';
#require "mimew.pl";
#ユーティリティ
#require 'UTIL.PL';
#use Fcntl;
#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
use DBI;




require "$PCMOJPATH/SUB/CON_RGMDB.CGI";

require "$PCMOJPATH/SQL/SQL1000.CGI";


require "$PCMOJPATH/SQL/SQL3410.CGI";
require "$PCMOJPATH/SQL/SQL3412.CGI";
require "$PCMOJPATH/SQL/SQL3420.CGI";
require "$PCMOJPATH/SQL/SQL3430.CGI";
require "$PCMOJPATH/SQL/SQL3440.CGI";

require "$PCMOJPATH/SQL/SQL5010.CGI";
require "$PCMOJPATH/SQL/SQL5020.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6012.CGI";
require "$PCMOJPATH/SQL/SQL6013.CGI";
require "$PCMOJPATH/SQL/SQL6017.CGI";
require "$PCMOJPATH/SQL/SQL6020.CGI";

require "$PCMOJPATH/SQL/SQL6037.CGI";

#require "$PCMOJPATH/SQL/SQL6040.CGI";
require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6052.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6066.CGI";
require "$PCMOJPATH/SQL/SQL6067.CGI";

require "$PCMOJPATH/SQL/SQL6071.CGI";

require "$PCMOJPATH/SQL/SQL6140.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";

require "$PCMOJPATH/SQL/SQL6330.CGI";
require "$PCMOJPATH/SQL/SQL6380.CGI";
require "$PCMOJPATH/SQL/SQL6390.CGI";

require "$PCMOJPATH/SQL/SQL6412.CGI";

require "$PCMOJPATH/SQL/SQL6470.CGI";
require "$PCMOJPATH/SQL/SQL6480.CGI";

require "$PCMOJPATH/SQL/SQL6540.CGI";

require "$PCMOJPATH/SQL/SQL6662.CGI";

require "$PCMOJPATH/SQL/SQL6910.CGI";
require "$PCMOJPATH/SQL/SQL6914.CGI";
require "$PCMOJPATH/SQL/SQL6915.CGI";
require "$PCMOJPATH/SQL/SQL6920.CGI";
require "$PCMOJPATH/SQL/SQL6930.CGI";
require "$PCMOJPATH/SQL/SQL6931.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";

require "$PCMOJPATH/SQL/SQL6970.CGI";
require "$PCMOJPATH/SQL/SQL6972.CGI";

require "$PCMOJPATH/RGM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_RGMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

require "$PCMOJPATH/DSP/DSP_HEAD.CGI";
require "$PCMOJPATH/DSP/DSP_FUTTA.CGI";

require "$PCMOJPATH/SQL/SQLADP6010.CGI";
require "$PCMOJPATH/SQL/SQLADP6019.CGI";

require "$PCMOJPATH/SQL/SQLADP6190.CGI";
require "$PCMOJPATH/SQL/SQLADP6191.CGI";

require "$PCMOJPATH/SQL/SQLIM6019.CGI";


require "$PCMOJPATH/SQL/SQLUEM6080.CGI";
require "$PCMOJPATH/SQL/SQLUEM6081.CGI";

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
	GET_RGMFORM();

	#ＤＢ接続する
	CON_RGMDB();

#スーパードメインアクセスログ
#	$Acscgi=$PCCGINAME_00;
#	$Acsnam=$in{'SC'};
#	$Ipnam = $ENV{"REMOTE_ADDR"};
#	$Fromurlnam = $ENV{"HTTP_REFERER"};
#	SQL_INS_S700_ACS();
#スーパードメインアクセスログ



}
1;
