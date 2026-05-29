#!/usr/local/bin/perl
##########################################
#  Ｒｅｑｕｅｓｔｅｍ メイン　ＣＧＩ  2000.03.25
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################

###メールマガジン配信予約分を、購読希望者に配信します。
###root での crontab チェックは、５分ごとに行われ、配信開始を日付、時刻を超えていれば（イコール含む）
###配信を実行います。

##プログラムのながれ
##1.配信が可能なメールマガジンを１誌取得し、掲載中にします。（ステータスは、掲載準備中のものだけ）
##※同じ時期に配信開始をしていれば、５分後のチェックより開始します。

##2.該当するメンバーに対して、配信を実行します。

##3.配信が完了すると、完了ステータスとなり、配信した件数と配信終了時刻を更新します。

##モジュールのパス
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

#$PCMOJPATH='/home/homepage/public_html/l/a';
#$PCMOJPATH='/home/requestem/www/a';
#$PCMOJPATH='/home/sites/home/users/homepage/public_html/a';
$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

require "$PCMOJPATH/SUB/SUB.CGI";


#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';
#$PCCGINAME_02='m.cgi';
$PCCGINAME_03='mmz.cgi';

$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6013 = 'ANM_MEMB_ADP';	  ##ユーザー基本
$PCTABLE_6017 = 'ANM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_6020 = 'ANM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'ANM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ

$PCTABLE_6071 = 'ANM_ODERID_MST';	  ##ポイント変換オーダーテーブル（オーダーID採番用１レコード）

##メールフレンド系
$PCTABLE_6080 = 'ANM_MFMEMB_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_6081 = 'ANM_MFMEMB_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）
$PCTABLE_6082 = 'ANM_MFMEMB_TOS';	  ##メールフレンドオーダーテーブル（相手メンバー明細）
#$PCTABLE_6083 = 'ANM_MFMEMB_KEN';	  ##メールフレンドオーダーテーブル（自分の情報公開限定）
$PCTABLE_6085 = 'ANM_MFODERID_MST';	  ##メールフレンドオーダーテーブル（オーダーID採番用１レコード）

##デベロッパーツール系
$PCTABLE_6180 = 'ANM_DTMEMB_KHN';	  ##デベロッパーツールオーダーテーブル（自分の情報基本）
$PCTABLE_6181 = 'ANM_DTMEMB_MSI';	  ##デベロッパーツールオーダーテーブル（自分の情報基本メッセージ明細）
#$PCTABLE_6182 = 'ANM_DTMEMB_TOS';	  ##デベロッパーツールオーダーテーブル（相手メンバー明細）
#$PCTABLE_6183 = 'ANM_DTMEMB_KEN';	  ##デベロッパーツールオーダーテーブル（自分の情報公開限定）
$PCTABLE_6185 = 'ANM_DTODERID_MST';	  ##デベロッパーツールオーダーテーブル（オーダーID採番用１レコード）


##育てゲーム（６０００番台）
$PCTABLE_6100 = 'SOG_SOG_KHN';	  ##キャラクター基本
$PCTABLE_6120 = 'SOG_SOG_EVN';	  ##イベントログ
#########$PCTABLE_6130 = 'SOG_EVENT_MST';  ##イベントマスタ
$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ
$PCTABLE_6150 = 'SOG_MEMB_MSG';	  ##最新メッセージマスタ（メンバーごと）

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

###マスタ関連　１０００、６２００～６６００
$PCTABLE_6250 = 'ANM_NENDAI_MST';  ##年代マスタ
$PCTABLE_6260 = 'ANM_KOSEI_MST';  ##個性マスタ
$PCTABLE_6310 = 'ANM_SEX_MST';  ##性別マスタ
$PCTABLE_6320 = 'ANM_BRD_MST';  ##血液型マスタ
$PCTABLE_6330 = 'ANM_ADRKEN_MST';  ##都道府県マスタ
$PCTABLE_6340 = 'ANM_AR_MST';  ##エリアマスタ
$PCTABLE_6350 = 'ANM_JYUSYO_MST';  ##市町村郡マスタ
$PCTABLE_6360 = 'ANM_ARADRKENJYUSYO_MST';  ##エリア・都道府県・市町村郡マスタ

$PCTABLE_6380 = 'ANM_MONTH_MST';  ##月マスタ
$PCTABLE_6390 = 'ANM_DAY_MST';  ##日マスタ
$PCTABLE_6400 = 'ANM_SYOKU_MST';  ##職業マスタ
$PCTABLE_6410 = 'ANM_JANRU_MST';  ##ジャンルマスタ
$PCTABLE_6411 = 'ANM_DTJANRU_MST';  ##ジャンルマスタ（デベロッパーツール）
$PCTABLE_6470 = 'ANM_RANK_MST';  ##ＲＡＮＫマスタ
$PCTABLE_6480 = 'ANM_MAILTYPE_MST';  ##Ｅメールタイプマスタ

$PCTABLE_6540 = 'ANM_YEAR_MST';  ##西暦年マスタ

$PCTABLE_6662 = 'ANM_CLKMGZ_MST';	  ##マガジンメッセージマスタ




##メールマガジン
$PCTABLE_6910 = 'ANM_MGZ_KHN';	  ##メールマガジン基本
$PCTABLE_6914 = 'ANM_MGZ_IMG';  ###メールマガジンイメージ
$PCTABLE_6915 = 'ANM_MGZ_SET';  ###メールマガジン説明
$PCTABLE_6920 = 'ANM_MGZID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）
$PCTABLE_6930 = 'ANM_MGZ_DMD';  ###メールマガジン配信記録（予約情報と実績情報）
$PCTABLE_6931 = 'ANM_MGZ_DMS';  ###メールマガジン内容（この情報は、毎回初期化されます）

##ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'ANM_SPDMEMB_MST';	  ##スピードくじオーダーＩＤ値発行ログ

##リクエステムＧＰランキング交換テーブル
$PCTABLE_6970 = 'ANM_GPODERID_MSI';	  ##リクエステムＧＰランキング交換テーブル情報明細

##ユーザー向けメール記録
$PCTABLE_UEM6080 = 'ANM_USERMAIL_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_UEM6081 = 'ANM_USERMAIL_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）


#スーパードメイン共通
#アクセスログ
$PCTABLE_S700 = 'PUB_ACS_LOG';	

###スピードプロモーションから
$PCTABLE_ADP6010 = 'ADP_MEMB_KHN';  ##スピードプロモーションメンバー基本
$PCTABLE_ADP6019 = 'ADP_MEMB_SVS';  ###サービス利用マスタ
#広告とメッセージマスタ
$PCTABLE_ADP6190 = 'ADP_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_ADP6191 = 'ADP_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

$PCTABLE_ADP6120 = 'ADP_DMMEMB_KHN';	  ##広告オーダーテーブル（自分の情報基本）
$PCTABLE_ADP6122 = 'ADP_DMMGZ_MST';	  ##広告オーダーテーブル（相手メンバー明細）
$PCTABLE_ADP6123 = 'ADP_DMMEMB_MSI';	  ##広告オーダーテーブル（自分の情報基本メッセージ明細）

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

require "$PCMOJPATH/SQL/SQL1000.CGI";

require "$PCMOJPATH/SQL/SQL2010.CGI";
require "$PCMOJPATH/SQL/SQL2020.CGI";
require "$PCMOJPATH/SQL/SQL2030.CGI";
require "$PCMOJPATH/SQL/SQL2040.CGI";
require "$PCMOJPATH/SQL/SQL2080.CGI";
require "$PCMOJPATH/SQL/SQL2090.CGI";
require "$PCMOJPATH/SQL/SQL2100.CGI";
require "$PCMOJPATH/SQL/SQL2105.CGI";

require "$PCMOJPATH/SQL/SQL5010.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6013.CGI";
require "$PCMOJPATH/SQL/SQL6017.CGI";
require "$PCMOJPATH/SQL/SQL6020.CGI";

require "$PCMOJPATH/SQL/SQL6037.CGI";

require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6071.CGI";

require "$PCMOJPATH/SQL/SQL6080.CGI";
require "$PCMOJPATH/SQL/SQL6081.CGI";
require "$PCMOJPATH/SQL/SQL6082.CGI";
#require "$PCMOJPATH/SQL/SQL6083.CGI";

require "$PCMOJPATH/SQL/SQL6085.CGI";

require "$PCMOJPATH/SQL/SQL6180.CGI";
require "$PCMOJPATH/SQL/SQL6181.CGI";
#require "$PCMOJPATH/SQL/SQL6182.CGI";
#require "$PCMOJPATH/SQL/SQL6183.CGI";

require "$PCMOJPATH/SQL/SQL6100.CGI";
require "$PCMOJPATH/SQL/SQL6120.CGI";
###require "$PCMOJPATH/SQL/SQL6130.CGI";
require "$PCMOJPATH/SQL/SQL6140.CGI";
require "$PCMOJPATH/SQL/SQL6150.CGI";

require "$PCMOJPATH/SQL/SQL6185.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";


require "$PCMOJPATH/SQL/SQL6250.CGI";
require "$PCMOJPATH/SQL/SQL6260.CGI";

require "$PCMOJPATH/SQL/SQL6310.CGI";
require "$PCMOJPATH/SQL/SQL6320.CGI";
require "$PCMOJPATH/SQL/SQL6330.CGI";
require "$PCMOJPATH/SQL/SQL6340.CGI";
require "$PCMOJPATH/SQL/SQL6350.CGI";
require "$PCMOJPATH/SQL/SQL6360.CGI";
require "$PCMOJPATH/SQL/SQL6380.CGI";
require "$PCMOJPATH/SQL/SQL6390.CGI";
require "$PCMOJPATH/SQL/SQL6400.CGI";
require "$PCMOJPATH/SQL/SQL6410.CGI";
require "$PCMOJPATH/SQL/SQL6411.CGI";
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

require "$PCMOJPATH/ANM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";


require "$PCMOJPATH/SQL/SQLADP6010.CGI";
require "$PCMOJPATH/SQL/SQLADP6019.CGI";

require "$PCMOJPATH/SQL/SQLADP6190.CGI";
require "$PCMOJPATH/SQL/SQLADP6191.CGI";

require "$PCMOJPATH/SQL/SQLADP6120.CGI";
require "$PCMOJPATH/SQL/SQLADP6122.CGI";
require "$PCMOJPATH/SQL/SQLADP6123.CGI";

require "$PCMOJPATH/SQL/SQLUEM6080.CGI";
require "$PCMOJPATH/SQL/SQLUEM6081.CGI";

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

	#ＤＢ接続する
	CON_ANMDB();



##開始位置
$Maxseq='0000000010';


##開始日付（配信ログは、この日付で更新していきます）
$Maxseq3=$Trkymd;




#$Msgnam="┌─────────────────────────────┐\n│いつもご愛読頂きまして誠に有難うございます。\n│この度名称が\n│\n│「My Present Bank」から「メールマガジン」\n│\n│へと変更となりました。リニューアルに伴いまして今まで以上に\n│貴方好みの情報をお送りできるようになりました。\n│ご期待ください。\n└─────────────────────────────┘\n";

$Msgnam="";

	 $| = 1;


	###########require "$PCMOJPATH/MAIL/MAIL_SUB_CHOICECLICK.CGI";
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	require "$PCMOJPATH/MAIL/MAIL_HTMLBATMAIL.CGI";

###独り言取得ここから

	#ツクル君の独り言
	#配列全体を空のリストにする
	#@HITOROGOTOOderrnd = (); 
	splice (@HITOROGOTOOderrnd,0);

	$HITOROGOTOsthkeisairr=0;

	SQL_CHK_6140_MSGIDALL();
	$sthkeisai = $sth;


	while($ref = $sthkeisai->fetchrow_hashref()) {

	       	$VMsgnam = $ref->{'MSGNAM'};

		$HITOROGOTOsthkeisairr++;
		splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);


	}

#		#メッセージの一覧を取得
#		$PistrMEMBID=$MembID;
#		SQL_CHK_6150_MSGIDALL();
#
#		while($ref = $sthkeisai->fetchrow_hashref()) {
#
#		       	$VMsgnam = $ref->{'MSGNAM'};
#
#			$HITOROGOTOsthkeisairr++;
#			splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);
#
#
#		}
#
	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

###独り言取得ここまで



	require "$PCMOJPATH/DSP/DSP_CMRNDOMCLK.CGI";
	DSP_CMRNDOMCLK();




	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";


	#テーブルフルのエラーが発生しているので、ディスクに書き込みます。
	SQL_ADMIN_SQL_BIG_TABLES_D();



	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メールマガジンメール配信中です</TITLE>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</HEAD>\n";
	print "<body>\n";

	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_03\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"000000000M\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	#print "<br><textarea wrap = hard  rows =10 cols = 64  NAME = MSGNAM  >\n";
	#print "$Msgnam";
	#print "</textarea ><br>\n";





	print "<b><font size=7>メールマガジンメール配信中！</font></b><br>\n";
	print "<b><font size=2 color=#0000FF>※タイムアウトにならないようにリトライしながら配信しています。</font></b><br>\n";



	#配信中のメールマガジンを取得します。


	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	if (length($Maxseq) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "  ".$PCTABLE_6930.".ODERSTS = '".$PCODERSTS_60."'";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "  ".$PCTABLE_6930.".ODERSTS = '".$PCODERSTS_60."'";
		}
	}

	$PistrKENSAK=$Kensak;
	SQL_CHK_6930_ALL();
	if ($intRet eq 0){

	}else{
	#配信中あり！
	#２重配信を防ぐため、やめる
		exit;

	}



	$Sjyoken1=$Trkymd;
	$Sjyoken2=$Trktim;


	#配信待ちのメールマガジンを取得します。

	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	if (length($Maxseq) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "  ".$PCTABLE_6930.".ODERSTS = '".$PCODERSTS_50."'";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "  ".$PCTABLE_6930.".ODERSTS = '".$PCODERSTS_50."'";
		}
	}


	#最後の開始時刻以下をみます。
	if (length($Sjyoken1) eq 0 or length($Sjyoken2) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak = "  (CONCAT(".$PCTABLE_6930.".STRYMD ";
			$Kensak .= " , ".$PCTABLE_6930.".STRTIM )";
			$Kensak .= " <= '".$Sjyoken1.$Sjyoken2."' )";

		}else{
			$Kensak .= " AND (CONCAT(".$PCTABLE_6930.".STRYMD ";
			$Kensak .= " , ".$PCTABLE_6930.".STRTIM )";
			$Kensak .= " <= '".$Sjyoken1.$Sjyoken2."' )";
		}
	}


	$PistrKENSAK=$Kensak;
	SQL_CHK_6930_ALL();
	$sthw = $sth;


	if ($intRet eq 0){

		print "<hr>\n";
		print "実行SQL:$ls_sql1<br>\n";
		print "$intRet<br>\n";
		print "<hr>\n";

		exit;

	}
	else {

		print "配信予\約登録メールマガジン情報<br>";
		print "$reccount 件 <br>\n";

		print "<hr>\n";
		print "実行SQL:$ls_sql1<br>\n";
		print "<hr>\n";

		#該当する最初の１件だけを実行します。
		$ref = $sthw->fetchrow_hashref();


	       	$MgzID = $ref->{'MGZID'};
	       	$Mgzseq = $ref->{'MGZSEQ'};

	       	$Strymd = $ref->{'STRYMD'};
	       	$Strtim = $ref->{'STRTIM'};

	       	$Endymd = $ref->{'ENDYMD'};
	       	$Endtim = $ref->{'ENDTIM'};

		$MailtypeID = $ref->{'MAILTYPEID'};

		$Msubject = $ref->{'MSUBJECT'};
		$Mfrom = $ref->{'MFROM'};

		$Odersts = $ref->{'ODERSTS'};


		#このメールマガジンを掲載中にします。
		$Odersts=$PCODERSTS_60;
		SQL_UPD_6930_MGZIDODERSTS();
		

$MgzDataBody='';
		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6931_MGZIDMGZSEQ();
		while($ref = $sth->fetchrow_hashref()) {

		       	$Melmagx = $ref->{'MELMAGX'};
			$MgzDataBody .= "$Melmagx\n";

		}








#####ヘッダ自動掲載スピードプロモーションから
        	$SPDEmailHead = "";
        	$SPDSimeiHead = "";
        	$SPDEmailFutta = "";
        	$SPDSimeiFutta = "";

$MgzDataBodySpdHead='';

		$PistrSTRYMD=$Strymd;
		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=0;
		$PistrKEIBASYO=1;
		SQL_CHK_ADP6120_STRYMDMGZIDMGZSEQKEIBASYO();
		if ($intRet eq 0){
		}else {

			#該当する最初の１件だけを実行します。
			$ref = $sth->fetchrow_hashref();

	        	$SPDMcmmembID = $ref->{'MCMMEMBID'};
	        	$SPDMseqID = $ref->{'MSEQID'};
	        	$SPDDmmsg = $ref->{'DMMSG'};
	        	$SPDDmmsgID = $ref->{'DMMSGID'};
	        	$SPDAdkbnID = $ref->{'ADKBNID'};
	        	$SPDMembID = $ref->{'MEMBID'};
	        	$SPDStrymd = $ref->{'STRYMD'};

	        	$SPDOdersts = $ref->{'ODERSTS'};

			if ($SPDOdersts eq $PCODERSTS_80){
			##完了分のみ

				$MgzDataBodySpdHead .= "〓〓ＰＲ〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓\n";

				$PistrSTRYMD=$SPDStrymd;
				$PistrMCMMEMBID=$SPDMcmmembID;
				$PistrMSEQID=$SPDMseqID;
				$PistrDMMSGID=$SPDDmmsgID;
				$PistrADKBNID=$SPDAdkbnID;
				$PistrMEMBID=$SPDMembID;

				SQL_CHK_ADP6123_STRYMDMCMMEMBIDMSEQIDDMMSGIDMEMBIDADKBNID();
				while($ref = $sth->fetchrow_hashref()) {

				       	$Melmagx = $ref->{'MELMAGX'};
					$MgzDataBodySpdHead .= "$Melmagx\n";

				}

				##$MgzDataBodySpdHead .= $MgzDataBodySpdHead;
				$MgzDataBodySpdHead .= "〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓ＰＲ〓〓\n";


				SQL_UPD_ADP6120_STRYMDMGZIDKEIBASYO();

				$PistrMEMBID = $SPDMembID;
				SQL_CHK_ADP6010_MEMBIDALLSTS();
				if ($intRet eq 0){
			        	$SPDEmailHead = "";
			        	$SPDSimeiHead = "";
				}else {
					$ref = $sth->fetchrow_hashref();

			        	$SPDEmailHead = $ref->{'EMAIL'};
			        	$SPDSimeiHead = $ref->{'SIMEI'};
				}

			}


		}


#####フッタ自動掲載スピードプロモーションから


$MgzDataBodySpdFutta='';

		$PistrSTRYMD=$Strymd;
		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=0;
		$PistrKEIBASYO=2;
		SQL_CHK_ADP6120_STRYMDMGZIDMGZSEQKEIBASYO();
		if ($intRet eq 0){
		}else {

			#該当する最初の１件だけを実行します。
			$ref = $sth->fetchrow_hashref();

	        	$SPDMcmmembID = $ref->{'MCMMEMBID'};
	        	$SPDMseqID = $ref->{'MSEQID'};
	        	$SPDDmmsg = $ref->{'DMMSG'};
	        	$SPDDmmsgID = $ref->{'DMMSGID'};
	        	$SPDAdkbnID = $ref->{'ADKBNID'};
	        	$SPDMembID = $ref->{'MEMBID'};
	        	$SPDStrymd = $ref->{'STRYMD'};

	        	$SPDOdersts = $ref->{'ODERSTS'};

			if ($SPDOdersts eq $PCODERSTS_80){
			##完了分のみ

				$MgzDataBodySpdFutta .= "〓〓ＰＲ〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓\n";

				$PistrSTRYMD=$SPDStrymd;
				$PistrMCMMEMBID=$SPDMcmmembID;
				$PistrMSEQID=$SPDMseqID;
				$PistrDMMSGID=$SPDDmmsgID;
				$PistrADKBNID=$SPDAdkbnID;
				$PistrMEMBID=$SPDMembID;

				SQL_CHK_ADP6123_STRYMDMCMMEMBIDMSEQIDDMMSGIDMEMBIDADKBNID();
				while($ref = $sth->fetchrow_hashref()) {

				       	$Melmagx = $ref->{'MELMAGX'};
					$MgzDataBodySpdFutta .= "$Melmagx\n";

				}

				##$MgzDataBodySpdFutta .= $MgzDataBodySpdHead;
				$MgzDataBodySpdFutta .= "〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓ＰＲ〓〓\n";

				SQL_UPD_ADP6120_STRYMDMGZIDKEIBASYO();

				$PistrMEMBID = $SPDMembID;
				SQL_CHK_ADP6010_MEMBIDALLSTS();
				if ($intRet eq 0){
			        	$SPDEmailFutta = "";
			        	$SPDSimeiFutta = "";
				}else {
					$ref = $sth->fetchrow_hashref();

			        	$SPDEmailFutta = $ref->{'EMAIL'};
			        	$SPDSimeiFutta = $ref->{'SIMEI'};
				}

			}


		}




##スピードプロモーション
$MgzDataBody = $MgzDataBodySpdHead."\n".$MgzDataBody;
$MgzDataBody .= $MgzDataBodySpdFutta;

##クリック広告
$MgzDataBody = $Melmagx1."\n".$MgzDataBody;
$MgzDataBody .= $Melmagx2."\n".$Melmagx3;






$Hname="ゲスト";

	#めーるの生成
	$Mailbody = "\n";

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];

	$Mailbody .= " $Hname 様 いつもありがとうございます！\n";
	$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
	$Mailbody .= "\n";

	$Mailbody .= $MgzDataBody;
		
##スピードくじの挿入ここから
	$Mailbody =~ s/$PCNOSEKAEURL2/ $Vtextcm1 /ig;
##スピードくじの挿入ここまで

	#$Mailbody .= "$Vtext2\n";
	$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";

	$PistrTAGSTR2 = $Mailbody;
	$PistrTAGSTR2=~ s/&/&amp;/ig;
	$PistrTAGSTR2=~ s/"/&quot;/ig;
	$PistrTAGSTR2=~ s/</&lt;/ig;
	$PistrTAGSTR2=~ s/>/&gt;/ig;
	$PistrTAGSTR2=~ s/ /&nbsp;/ig;
	$PistrTAGSTR2=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
	$PistrTAGSTR2=~ s/\n/<br>\n/ig;
	$TMailbody=$PistrTAGSTR2;







$htmldataHEAD .= "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
$htmldataHEAD .= "<html><!-- InstanceBegin template=\"/Templates/mtmp.dwt\" codeOutsideHTMLIsLocked=\"false\" -->\n";
$htmldataHEAD .= "<head>\n";
$htmldataHEAD .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
$htmldataHEAD .= "<meta name=\"description\" content=\"当たり放題懸賞！厳選サンプルツール集！i-mode対応のゲームツクル君が大人気！フリーウェアツールが満載！専用サーバ！ドメイン取得！フリーウェア満載。\">\n";
$htmldataHEAD .= "<meta name=\"keywords\" content=\"専用サーバ,当たる,懸賞,サンプルツール,ツクル君,競馬,ケイバデン,ギャンブル大帝,ネットコネクション,バーチャルコネクション,アイネットマコト,鶴丸誠,まこりん,プレゼント,コミュニケーション,悩み,デベロッパーツール,厳選サンプルツール集,探し物,コミュニケーション,悩み,病気,人間関係,仕事,開発,インターネット,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "		<style media=\"screen\" type=\"text/css\">\n";
$htmldataHEAD .= "  <!--\n";
$htmldataHEAD .= "body { color: black; font-size: 12px ;}\n";
$htmldataHEAD .= "td { color: black; font-size: 12px ;}\n";
$htmldataHEAD .= "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
$htmldataHEAD .= "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
$htmldataHEAD .= "body {\n";
$htmldataHEAD .= "    scrollbar-arrow-color: #FFFFFF;\n";
$htmldataHEAD .= "    scrollbar-highlight-color: #FFFFFF;\n";
$htmldataHEAD .= "    scrollbar-shadow-color: #FFFFFF;\n";
$htmldataHEAD .= "    scrollbar-base-color: #6633FF;\n";
$htmldataHEAD .= "    scrollbar-face-color: #6633FF;\n";
$htmldataHEAD .= "     }\n";
$htmldataHEAD .= "  -->\n";
$htmldataHEAD .= "</style>\n";
$htmldataHEAD .= "<style type=\"text/css\">\n";
$htmldataHEAD .= "<!--\n";
$htmldataHEAD .= ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #9999FF; background-color: #FFFFFF}\n";
$htmldataHEAD .= "-->\n";
$htmldataHEAD .= "</style>\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "<!-- InstanceBeginEditable name=\"doctitle\" -->\n";
$htmldataHEAD .= "<title>バーチャルコネクション：ツクル君のメールでビンゴ！予\告マガジンサンプル</title>\n";
$htmldataHEAD .= "<!-- InstanceEndEditable --><!-- InstanceBeginEditable name=\"head\" --><!-- InstanceEndEditable -->\n";
$htmldataHEAD .= "</head>\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "<body bgcolor=\"#9966FF\" onLoad=\"prndatetime();\">\n";
$htmldataHEAD .= "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
$htmldataHEAD .= "  <tr bgcolor=\"#6633CC\"> \n";
$htmldataHEAD .= "    <td align=\"left\" valign=\"top\"> \n";
$htmldataHEAD .= "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#6633CC\">\n";
$htmldataHEAD .= "        <tr bgcolor=\"#009900\"> \n";
$htmldataHEAD .= "          <td width=\"100%\" height=\"49\" bgcolor=\"#9966FF\"><img src=\"images/vcon.gif\" width=\"300\" height=\"50\"><img src=\"images/youkoso.gif\" width=\"280\" height=\"37\"><img src=\"images/head2.gif\" width=\"300\" height=\"50\"></td>\n";
$htmldataHEAD .= "        </tr>\n";
$htmldataHEAD .= "      </table>\n";
$htmldataHEAD .= "    </td>\n";
$htmldataHEAD .= "  </tr>\n";
$htmldataHEAD .= "  <tr align=\"center\" valign=\"middle\" bgcolor=\"#009900\"> \n";
$htmldataHEAD .= "    <td height=\"100%\" bgcolor=\"#9966FF\"> \n";
$htmldataHEAD .= "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";
$htmldataHEAD .= "        <tr>\n";
$htmldataHEAD .= "          <td width=\"201\" align=\"left\" valign=\"top\" bgcolor=\"#9966FF\"> \n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <img src=\"images/tomei.gif\" width=\"170\" height=\"1\" border=\"0\"><br>\n";
$htmldataHEAD .= "        <img src=\"images/hajimete.gif\" width=\"156\" height=\"41\" border=\"0\"><br>\n";
$htmldataHEAD .= "        <a href=\"index.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">Top</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"gp.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">GPって何？</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"reg.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">参加登録する（無料）</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"isdreg.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">携帯で遊ぶ</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <img src=\"images/sudeni.gif\" width=\"156\" height=\"41\" border=\"0\"><br>\n";
$htmldataHEAD .= "        <a href=\"login.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ログインする</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <img src=\"images/vcnservice.gif\" width=\"156\" height=\"41\" border=\"0\"><br>\n";
$htmldataHEAD .= "        <a href=\"sodate.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君の育てゲーム</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"sodate3.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君の育てゲーム３</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"kakekko.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のかけっこ！</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"bingo.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のメールでビンゴ！</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"mekuri.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のめくりっこ２！</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"piece.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のピース名鑑</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"panel.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のパネラー</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"yonaosi.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君の世直し旅</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"hitorigoto.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君の独り言</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"quiz.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のカルトクイズ</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"kuji.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のスピードくじ</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"bingonolist.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のメールでビンゴ！<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;抽選番号の発表\！</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"gyanrank.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ツクル君のかけっこ！<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;今回のレース結果速報</font></a><br>\n";
$htmldataHEAD .= "      <p> \n";
$htmldataHEAD .= "        <script language=JavaScript>\n";
$htmldataHEAD .= "<!--\n";
$htmldataHEAD .= "function prndatetime()\n";
$htmldataHEAD .= "{\n";
$htmldataHEAD .= "	youbi = new Array(\"日\",\"月\",\"火\",\"水\",\"木\",\"金\",\"土\");\n";
$htmldataHEAD .= "	myDate = new Date();\n";
$htmldataHEAD .= "	eyDate = new Date();\n";
$htmldataHEAD .= "	jyDate = new Date();\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	\n";
$htmldataHEAD .= "	jisa=myDate.getTimezoneOffset()/60;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	jyDate.setTime(myDate.getTime()+(jisa+9)*60*60*1000);\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theJDate = jyDate.getDate();\n";
$htmldataHEAD .= "	theJDay = youbi[jyDate.getDay()];\n";
$htmldataHEAD .= "	theJFyear = jyDate.getFullYear();\n";
$htmldataHEAD .= "	theJMonth = jyDate.getMonth() +1;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theJUTCH = jyDate.getHours();\n";
$htmldataHEAD .= "	theJUTCM = jyDate.getMinutes();\n";
$htmldataHEAD .= "	theJUTCS = jyDate.getSeconds();\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theJUTCH = theJUTCH + 100;\n";
$htmldataHEAD .= "	theJUTCM = theJUTCM + 100;\n";
$htmldataHEAD .= "	theJUTCS = theJUTCS + 100;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theSTRJUTCH = new String(theJUTCH);\n";
$htmldataHEAD .= "	theSTRJUTCM = new String(theJUTCM);\n";
$htmldataHEAD .= "	theSTRJUTCS = new String(theJUTCS);\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theJUTCH = theSTRJUTCH.substr(1,2);\n";
$htmldataHEAD .= "	theJUTCM = theSTRJUTCM.substr(1,2);\n";
$htmldataHEAD .= "	theJUTCS = theSTRJUTCS.substr(1,2);\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	eyDate.setTime(myDate.getTime()+(jisa+1)*60*60*1000);\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theEDate = eyDate.getDate();\n";
$htmldataHEAD .= "	theEDay = youbi[eyDate.getDay()];\n";
$htmldataHEAD .= "	theEFyear = eyDate.getFullYear();\n";
$htmldataHEAD .= "	theEMonth = eyDate.getMonth() +1;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	theEUTCH = eyDate.getHours();\n";
$htmldataHEAD .= "	theEUTCM = eyDate.getMinutes();\n";
$htmldataHEAD .= "	theEUTCS = eyDate.getSeconds();\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	jtime=\"\"+theJFyear+\"/\"+theJMonth+\"/\"+theJDate+\"\";\n";
$htmldataHEAD .= "	jtime2=\"\"+\"(\"+theJDay+\")\"+theJUTCH+\":\"+theJUTCM+\":\"+theJUTCS;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	etime=\"\"+theEFyear+\"/\"+theEMonth+\"/\"+theEDate+\"\";\n";
$htmldataHEAD .= "	etime2=\"\"+\"(\"+theEDay+\")\"+theEUTCH+\":\"+theEUTCM+\":\"+theEUTCS;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "	document.Form2.JTIME.value=jtime;\n";
$htmldataHEAD .= "	document.Form2.JTIME2.value=jtime2;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "        an=navigator.appName;\n";
$htmldataHEAD .= "        av=navigator.appVersion;\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= " if ((an.indexOf(\"Microsoft\")<0) ){\n";
$htmldataHEAD .= "  document.Form2.JTIME.size=12;\n";
$htmldataHEAD .= "  document.Form2.JTIME.size=12;\n";
$htmldataHEAD .= " }else{\n";
$htmldataHEAD .= "  document.Form2.JTIME.size=15;\n";
$htmldataHEAD .= "  document.Form2.JTIME.size=15;\n";
$htmldataHEAD .= " }\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "  setTimeout(\"prndatetime()\",200);\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "}\n";
$htmldataHEAD .= "//-->\n";
$htmldataHEAD .= "</script>\n";
$htmldataHEAD .= "      </p>\n";
$htmldataHEAD .= "      <form name=Form2>\n";
$htmldataHEAD .= "        <center>\n";
$htmldataHEAD .= "          <input type=text name=JTIME  size=15 \n";
$htmldataHEAD .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #9999FF; background-color:#9966FF;\"\n";
$htmldataHEAD .= " >\n";
$htmldataHEAD .= "          <br>\n";
$htmldataHEAD .= "          <input type=text name=JTIME2  size=15 \n";
$htmldataHEAD .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #9999FF; background-color:#9966FF;\"\n";
$htmldataHEAD .= " >\n";
$htmldataHEAD .= "        </center>\n";
$htmldataHEAD .= "      </form>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"syokai.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">お友達紹介でも賞品が当たる！！</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"role.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">ルール</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"syohinget.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">賞品の獲得の仕方</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"kuji.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">スピードくじ付き</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"gprank.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">今回の当選者の発表\</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"canpean.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">キャンペーン当選者の発表\</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"gprankvw.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">今月のランキング</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"mgz.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">メールマガジンの購読</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"mgz.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">メールマガジンの解除</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        \n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "<script language=\"JavaScript\">\n";
$htmldataHEAD .= "<!--\n";
$htmldataHEAD .= "if( (navigator.appName == 'Microsoft Internet Explorer') && (navigator.appVersion >= \"4.0\" ) ){\n";
$htmldataHEAD .= " document.writeln ('<a href=\"#\" onclick=\"window.external.addFavorite('+\"'http://anetm.com/m/','バーチャルコネクション');\"+'\"><font size=2 color=#FFFFFF>お気に入りに追加するにはここをクリック</font></a>');\n";
$htmldataHEAD .= "}\n";
$htmldataHEAD .= "// -->\n";
$htmldataHEAD .= "</script>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "      <a href=\"monster.htm\"><font size=\"2\" color=\"#FFFFFF\">●もんすたーはうすシュミレーター</font><br>\n";
$htmldataHEAD .= "      </a><br>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "      <a href=\"http://www.prjapan.co.jp/\" target=\"_blank\"><img src=\"http://www.prjapan.co.jp/b.php3?id=1\" border=\"0\"></a> \n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"office.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">会社概要</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"privacy.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">プライベート・ポリシー</font></a> \n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"kiyaku.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">規約</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"info.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">お問い合わせ</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"ren.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">VCONのレンタル</font></a><br>\n";
$htmldataHEAD .= "        <a href=\"ad.htm\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">広告掲載依頼</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/dev/\" target=\"_blank\"><font color=\"#FFFFFF\"><img src=\"images/marupoti.gif\"  border=\"0\">厳選サンプルツール集</font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/r/\" target=\"_blank\"><font color=\"#FFFFFF\"><b>姉妹サイト「七福神のメールでビンゴ！」はこちらです。</b></font></a><br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/r/\" target=\"_blank\"><img src=\"http://anetm.com/r/images/rgmbnr12060.gif\" alt=\"(^^)/ビンゴゲームで賞品が当たる！ここをクリック!\" border=\"0\"></a>\n";
$htmldataHEAD .= "            <br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/z/\" target=\"_blank\"><font color=\"#FFFFFF\"><b>姉妹サイト「ピース名鑑！」はこちらです。</b></font></a><br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/si/\" target=\"_blank\"><font color=\"#FFFFFF\"><b>姉妹サイト「知りたがりぃ！？」はこちらです。<br>\n";
$htmldataHEAD .= "<img src=\"http://anetm.com/si/images/simbnr12060.gif\" alt=\"(^^)/秘密なこと気になりませんか？ここをクリック!\" border=\"0\"></b></font></a><br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/\" target=\"_blank\"><img src=\"images/anetms.gif\"  border=\"0\" alt=\"アイネットマコト\"></a>\n";
$htmldataHEAD .= "      <br>\n";
$htmldataHEAD .= "<center><a href=\"http://www.mincon.org\" target=\"_blank\">\n";
$htmldataHEAD .= "<img src=\"images/mincon-org.jpeg\" border=\"0\"><br>\n";
$htmldataHEAD .= "<font size=\"2\" color=\"#FFFFFF\">「第1回 みんなのホームページコンテスト 優秀サイト」</font>\n";
$htmldataHEAD .= "</a></center>\n";
$htmldataHEAD .= "<br>\n";
$htmldataHEAD .= "<br>\n";
$htmldataHEAD .= "<center><A HREF=\"http://www.mincon.org/\" TARGET=\"_blank\">\n";
$htmldataHEAD .= "<IMG SRC=\"http://www.mincon.org/images/banner/2entry100-60.gif\" ALT=\"みんなでつくるコンテスト\" WIDTH=\"100\" HEIGHT=\"60\" BORDER=\"0\">\n";
$htmldataHEAD .= "</A></center>\n";
$htmldataHEAD .= "<br>\n";
$htmldataHEAD .= "<br>\n";
$htmldataHEAD .= "        <a href=\"http://anetm.com/ATLINK/\" target=\"_blank\"> <font size=\"2\" color=\"#FFFFFF\">●２４時間３６５日の安心をあなたにAT-LINK専用サーバ・サービスお勧めのサーバです。 \n";
$htmldataHEAD .= "        </font></a><br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "</td>\n";
$htmldataHEAD .= "          <td width=\"100%\" align=\"left\" valign=\"top\" background=\"images/backspd.gif\">\n";
$htmldataHEAD .= "            <table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#FFFFFF\" height=\"90%\">\n";
$htmldataHEAD .= "              <tr> \n";
$htmldataHEAD .= "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c1.gif\" width=\"25\" height=\"25\"></td>\n";
$htmldataHEAD .= "                <td>  </td>\n";
$htmldataHEAD .= "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r1_c2.gif\" width=\"25\" height=\"25\"></td>\n";
$htmldataHEAD .= "              </tr>\n";
$htmldataHEAD .= "              <tr> \n";
$htmldataHEAD .= "                <td>  </td>\n";
$htmldataHEAD .= "                <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" -->\n";
$htmldataHEAD .= "\n";
$htmldataHEAD .= "メールマガジンバックナンバー最新<br>\n";
$htmldataHEAD .= "        <br>\n";
$htmldataHEAD .= "        <p><font face=\"ＭＳ ゴシック, Osaka－等幅\">\n";




$htmldataFUTTA .= "</font></p>\n";
$htmldataFUTTA .= "        <br>\n";
$htmldataFUTTA .= "        <br>\n";
$htmldataFUTTA .= "        <a href=\"bingomgz.htm\">メールマガジンの購読・解除はこちらです。</a><br>\n";
$htmldataFUTTA .= "\n";
$htmldataFUTTA .= "\n";
$htmldataFUTTA .= "\n";
$htmldataFUTTA .= "         <!-- #EndEditable --></td>\n";
$htmldataFUTTA .= "                <td>  </td>\n";
$htmldataFUTTA .= "              </tr>\n";
$htmldataFUTTA .= "              <tr> \n";
$htmldataFUTTA .= "                <td width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c1.gif\" width=\"25\" height=\"25\"></td>\n";
$htmldataFUTTA .= "                <td>  </td>\n";
$htmldataFUTTA .= "                <td align=\"right\" width=\"25\" height=\"25\"><img src=\"images/tablemaru2_r2_c2.gif\" width=\"25\" height=\"25\"></td>\n";
$htmldataFUTTA .= "              </tr>\n";
$htmldataFUTTA .= "            </table>\n";
$htmldataFUTTA .= "          </td>\n";
$htmldataFUTTA .= "        </tr>\n";
$htmldataFUTTA .= "      </table>\n";
$htmldataFUTTA .= "    </td>\n";
$htmldataFUTTA .= "  </tr>\n";
$htmldataFUTTA .= "  <tr bgcolor=\"#6633CC\"> \n";
$htmldataFUTTA .= "    <td align=\"left\" valign=\"bottom\"> \n";
$htmldataFUTTA .= "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
$htmldataFUTTA .= "        <tr bgcolor=\"#009900\"> \n";
$htmldataFUTTA .= "          <td width=\"100%\" bgcolor=\"#9966FF\">\n";
$htmldataFUTTA .= "<table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
$htmldataFUTTA .= "  <tr > \n";
$htmldataFUTTA .= "    <td><font color=\"#FFFFFF\" size=\"2\">「バーチャルコネクション」の注意点</font></td>\n";
$htmldataFUTTA .= "  </tr>\n";
$htmldataFUTTA .= "  <tr > \n";
$htmldataFUTTA .= "    <td> <font size=\"2\" color=\"#00FFFF\">●バーチャルコネクションは、エンターテイメントをお楽しみいただきながら、賞品を争奪していただくサービスです。どうぞ、お気軽にお楽しみください。なお、バーチャルコネクションは、アイネットマコトにより広告収益をベースに運営しております。 \n";
$htmldataFUTTA .= "      </font></td>\n";
$htmldataFUTTA .= "  </tr>\n";
$htmldataFUTTA .= "</table>\n";
$htmldataFUTTA .= "        <img src=\"images/futa.gif\" width=\"650\" height=\"50\">        <br>\n";
$htmldataFUTTA .= "</td>\n";
$htmldataFUTTA .= "        </tr>\n";
$htmldataFUTTA .= "      </table>\n";
$htmldataFUTTA .= "    </td>\n";
$htmldataFUTTA .= "  </tr>\n";
$htmldataFUTTA .= "</table>\n";
$htmldataFUTTA .= "</body>\n";
$htmldataFUTTA .= "<!-- InstanceEnd --></html>\n";


	##データページ（データ分ループして作成します。）
	$Fnam= "mgzback$MgzID.htm";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $htmldataHEAD;
	print OUTFILE $TMailbody;
	print OUTFILE $htmldataFUTTA;
	close(OUTFILE);
	# パーミッションを変更 
	##chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 


		
		#配信する購読希望者のメンバーＩＤを取得します。（全件）
		$PistrMGZID=$MgzID;
		$PistrHSNYMD=$Trkymd;
		#SQL_CHK_6017_MGZIDEMAILHNAME();
		SQL_CHK_6017_MGZIDEMAILHNAMEHSNYMD();		

		$rrrr=0;
		

		$sthw = $sth;



		if ($intRet eq 0){


		}elsif ($intRet eq -2){



			$Mailtitle=$Msubject;

			$Mailfrom=$Mfrom;

	
			#実行ＳＱＬエラー
			print " 検索に失敗しました。<br>\n";


			#めーるの生成
			$Mailbody = "\n";


			$Mailbody .= "■メールマガジン：$Msubject\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "ＳＱＬ実行エラー\n";
			$Mailbody .= "$ls_sql1\n";
			$Mailbody .= "\n";


			$Mailbody .= "\n";

			#メールを完成させる


			$MEmail='sysman@anetm.com';
			$Email='sysman@anetm.com';


			MAIL_BATMAIL();

		}else {

			print "正式登録ユーザー情報<br>";
			print "$reccount 件 <br>\n";

			print "<hr>\n";
			print "実行SQL:$ls_sql1<br>\n";
			print "<hr>\n";


			while($ref = $sthw->fetchrow_hashref()) {

				$rrrr++;


				$MembID = $ref->{'MEMBID'};
				$Email = $ref->{'EMAIL'};
				$Hname = $ref->{'HNAME'};


				$Mailtitle=$Msubject;

				$Mailfrom=$Mfrom;

				##戻り先
				$Retmail=$PCEMAIL_S400;
				$Errmail=$PCEMAIL_S400;

				$MEmail=$Email;


				$PistrTAGSTR = $Email;
				COV_TAGSTR();
				$TMEmail=$PistrTAGSTR;

				$PistrTAGSTR = $Hname;
				COV_TAGSTR();
				$TMHname=$PistrTAGSTR;

###テスト
#$MEmail='staff@d-up2000.com';
#$Email='staff@d-up2000.com';
		



			#広告をランダムにゲット
			#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン

				##ヘッダ広告
				#$Vtext='';
				##フッタ広告
				#$Vtext2='';
				#DSP_REQCLKCMRNDOM();

#				#ヘッダ広告
#				$Vtext='';
#				#フッタ広告
#				$Vtext2='';
#				#広告をランダムにゲット
#				DSP_CMRNDOM();
#
#				$Vtextcm1=$Vtext;
#				$Vtextcm2=$Vtext2;


				$DSP_CMRNDOMMZ_AdcontID='';
				$DSP_ADPCMRNDOMMZ_AdcontID='';


				#ヘッダ広告
				$Vtext='';
				#フッタ広告
				$Vtext2='';


				if ($MembID eq '000000000M'){
				}elsif ($Imode eq $PCKANKYO_10){
				#携帯
				}else{
					##スピードくじ
					$Dsp_Cmrondom2_Basyo=4;
					#広告をランダムにゲット
					DSP_CMRNDOM();
				}


				$Vtextcm1=$Vtext;
				$Vtextcm2=$Vtext2;



				#ヘッダ広告
				$Vtext='';
				#フッタ広告
				$Vtext2='';


				if ($MembID eq '000000000M'){
				}elsif ($Imode eq $PCKANKYO_10){
				}else{
					##記事中
					$Dsp_Cmrondom2_Basyo=2;
					#広告をランダムにゲット
					DSP_CMRNDOM2();
				}


				$BBBVtextcm1=$Vtext;
				$BBBVtextcm2=$Vtext2;





				#めーるの生成
				$Mailbody = "\n";

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];

				$Mailbody .= " $Hname 様 いつもありがとうございます！\n";
				$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
				$Mailbody .= "\n";

				#$Mailbody .= "$Vtext\n";
		

#				$PistrMGZID=$MgzID;
#				$PistrMGZSEQ=$Mgzseq;
#				SQL_CHK_6931_MGZIDMGZSEQ();
#				while($ref = $sth->fetchrow_hashref()) {
#
#				       	$Melmagx = $ref->{'MELMAGX'};
#					$Mailbody .= "$Melmagx\n";
#
#				}

				$Mailbody .= $MgzDataBody;
		
##スピードくじの挿入ここから
				$Mailbody =~ s/$PCNOSEKAEURL2/ $Vtextcm1 /ig;
##スピードくじの挿入ここまで

				#$Mailbody .= "$Vtext2\n";

				$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";


				if ($MailtypeID eq $PCEMAILTYPEID_110){
					MAIL_BATMAIL();
				}elsif ($MailtypeID eq $PCEMAILTYPEID_120){
					MAIL_HTMLBATMAIL();
				}else{
					MAIL_BATMAIL();
				}
				
				print "$rrrr y:$MembID: → 今回メールを配信しました。 $TMEmail,$TMHname<br>\n";



				#ここで、メール配信した日付を更新します。
				$Hsnymd=$Maxseq3;
				#SQL_UPD_6010_MPMAILYMD();
				#####SQL_INS_LOG();
				SQL_UPD_6017_MGZIDMEMBIDHSNYMD();



				##メールの記録
				$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
				$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
				$ISN_EMMAILOGEmmelmagseq=0;
				$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
				ISN_EMMAILOG();



##テスト
#if ($rrrr>10){
#	last;
#}
				$Maxseq = $MembID;
			}
		}		


##フリー会員に対する配信

		#配信する購読希望者のメンバーＩＤを取得します。（全件）
		$PistrMGZID=$MgzID;
		$PistrHSNYMD=$Trkymd;
		#SQL_CHK_6017_MGZIDEMAILHNAME();
		SQL_CHK_6037_MGZIDEMAILHNAMEHSNYMD();		

		

		$sthw = $sth;



		if ($intRet eq 0){


		}elsif ($intRet eq -2){



			$Mailtitle=$Msubject;

			$Mailfrom=$Mfrom;

	
			#実行ＳＱＬエラー
			print " 検索に失敗しました。<br>\n";


			#めーるの生成
			$Mailbody = "\n";


			$Mailbody .= "■メールマガジン：$Msubject\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "ＳＱＬ実行エラー\n";
			$Mailbody .= "$ls_sql1\n";
			$Mailbody .= "\n";


			$Mailbody .= "\n";

			#メールを完成させる


			$MEmail='sysman@anetm.com';
			$Email='sysman@anetm.com';


			MAIL_BATMAIL();

		}else {

			print "正式登録ユーザー情報<br>";
			print "$reccount 件 <br>\n";

			print "<hr>\n";
			print "実行SQL:$ls_sql1<br>\n";
			print "<hr>\n";


			while($ref = $sthw->fetchrow_hashref()) {

				$rrrr++;


				$MembID = $ref->{'MEMBID'};
				$Email = $ref->{'EMAIL'};
				###$Hname = $ref->{'HNAME'};

##フリー会員にハンドル名はない。

				$Hname = $Email;

				$Mailtitle=$Msubject;

				$Mailfrom=$Mfrom;

				##戻り先
				$Retmail=$PCEMAIL_S400;
				$Errmail=$PCEMAIL_S400;

				$MEmail=$Email;


				$PistrTAGSTR = $Email;
				COV_TAGSTR();
				$TMEmail=$PistrTAGSTR;

				$PistrTAGSTR = $Hname;
				COV_TAGSTR();
				$TMHname=$PistrTAGSTR;

###テスト
#$MEmail='staff@d-up2000.com';
#$Email='staff@d-up2000.com';
		



			#広告をランダムにゲット
			#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン

				##ヘッダ広告
				#$Vtext='';
				##フッタ広告
				#$Vtext2='';
				#DSP_REQCLKCMRNDOM();

				#めーるの生成
				$Mailbody = "\n";

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];

				$Mailbody .= " $Hname 様 いつもありがとうございます！\n";
				$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
				$Mailbody .= "\n";

				#$Mailbody .= "$Vtext\n";
		

#				$PistrMGZID=$MgzID;
#				$PistrMGZSEQ=$Mgzseq;
#				SQL_CHK_6931_MGZIDMGZSEQ();
#				while($ref = $sth->fetchrow_hashref()) {
#
#				       	$Melmagx = $ref->{'MELMAGX'};
#					$Mailbody .= "$Melmagx\n";
#
#				}

				$Mailbody .= $MgzDataBody;
		

				#$Mailbody .= "$Vtext2\n";

				$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";

				if ($MailtypeID eq $PCEMAILTYPEID_110){
					MAIL_BATMAIL();
				}elsif ($MailtypeID eq $PCEMAILTYPEID_120){
					MAIL_HTMLBATMAIL();
				}else{
					MAIL_BATMAIL();
				}
				
				print "$rrrr y:$MembID: → 今回メールを配信しました。 $TMEmail,$TMHname<br>\n";



				#ここで、メール配信した日付を更新します。
				$Hsnymd=$Maxseq3;
				#SQL_UPD_6010_MPMAILYMD();
				#####SQL_INS_LOG();
				SQL_UPD_6037_MGZIDEMAILHSNYMD();

##テスト
#if ($rrrr>10){
#	last;
#}
				$Maxseq = $MembID;
			}
		}		



	}


	#このメールマガジンを完了にします。
	$Odersts=$PCODERSTS_80;
	SQL_UPD_6930_MGZIDODERSTS();


	#再送を可能とするため
	#配信日付を初期化します
	$Hsnymd='00000000';
	SQL_UPD_6017_MGZIDHSNYMD();
	SQL_UPD_6037_MGZIDHSNYMD();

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
	$endnow = "$year/$mon/$mday($week)$hour:$min";



	#配信完了の件数と、日付、時刻をセットします。
	$Mgzcnt=$rrrr;
	SQL_UPD_6930_MGZIDENDDATA();













##スピードプロモーション依頼者へ完了メールを配送します
##$rrrrBUSU=$rrrr+1000;
$rrrrBUSU=$rrrr+1234;

	if (length($SPDEmailHead) eq 0){
	}else{
	##メールを送ります

		$Mailtitle = "【スピードプロモ】メールマガジン広告掲載につきまして掲載実績のご案内です";

		$Mailbody = "$SPDSimeiHead  様\n";
		$Mailbody .= "\n";
		$Mailbody .= "こちらは、スピードプロモーション運営事務局です。\n";
		$Mailbody .= "\n";
		$Mailbody .= "このたびは、ご利用いただきまして、ありがとうございました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "今回お申\し込み頂きました掲載情報につきましての\n";
		$Mailbody .= "メールマガジン広告掲載につきまして掲載実績のご案内です\n";
		$Mailbody .= "\n";
		$Mailbody .= "以下は、今回のメールマガジンの配信実績です。\n";
		$Mailbody .= "■$Msubject \n\n";
		$Mailbody .= "今回配信数 \n $rrrrBUSU名に配信完了しました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "$now から配信を開始。\n";
		$Mailbody .= "$endnow に配信を終了。\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "本日 $rrrrBUSU 部への掲載が完了いたしました。\n";
		$Mailbody .= "掲載場所はヘッダへの掲載です。\n";
		$Mailbody .= "掲載させて頂きました広告原稿は、下記のとおりです。\n";
		$Mailbody .= "\n";
		$Mailbody .= "$MgzDataBodySpdHead\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "ご不明な点がございましたら、お気軽にお問い合わせください。\n";
		$Mailbody .= "\n";
		$Mailbody .= "このたびのご利用、誠にありがとうございました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "以上、掲載完了のご報告とさせて頂きます。\n";
		$Mailbody .= "今後とも、よろしくお願い申\し上げます。\n";
		$Mailbody .= "\n";
		$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
		$Mailbody .= "アイネットマコト ：  鶴丸\n";
		$Mailbody .= " AT-LINK専用サーバ・サービス正規代理店\n";
		$Mailbody .= " ITシステム開発・サーバセットアップサービス\n";
		$Mailbody .= " スピードプロモーション  http://anetm.com/ad/\n";
		$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";


		$Mailfrom=$PCEMAIL_R100;

		##戻り先
		$Retmail=$PCEMAIL_S400;
		$Errmail=$PCEMAIL_S400;

		$MEmail=$SPDEmailHead;

		MAIL_BATMAIL();

	}


	if (length($SPDEmailFutta) eq 0){
	}else{
	##メールを送ります

		$Mailtitle = "【スピードプロモ】メールマガジン広告掲載につきまして掲載実績のご案内です";

		$Mailbody = "$SPDSimeiFutta  様\n";
		$Mailbody .= "\n";
		$Mailbody .= "こちらは、スピードプロモーション運営事務局です。\n";
		$Mailbody .= "\n";
		$Mailbody .= "このたびは、ご利用いただきまして、ありがとうございました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "今回お申\し込み頂きました掲載情報につきましての\n";
		$Mailbody .= "メールマガジン広告掲載につきまして掲載実績のご案内です\n";
		$Mailbody .= "\n";
		$Mailbody .= "以下は、今回のメールマガジンの配信実績です。\n";
		$Mailbody .= "■$Msubject \n\n";
		$Mailbody .= "今回配信数 \n $rrrrBUSU名に配信完了しました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "$now から配信を開始。\n";
		$Mailbody .= "$endnow に配信を終了。\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "本日 $rrrrBUSU 部への掲載が完了いたしました。\n";
		$Mailbody .= "掲載場所はフッタへの掲載です。\n";
		$Mailbody .= "掲載させて頂きました広告原稿は、下記のとおりです。\n";
		$Mailbody .= "\n";
		$Mailbody .= "$MgzDataBodySpdFutta\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "ご不明な点がございましたら、お気軽にお問い合わせください。\n";
		$Mailbody .= "\n";
		$Mailbody .= "このたびのご利用、誠にありがとうございました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "\n";
		$Mailbody .= "以上、掲載完了のご報告とさせて頂きます。\n";
		$Mailbody .= "今後とも、よろしくお願い申\し上げます。\n";
		$Mailbody .= "\n";
		$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
		$Mailbody .= "アイネットマコト ：  鶴丸\n";
		$Mailbody .= " AT-LINK専用サーバ・サービス正規代理店\n";
		$Mailbody .= " ITシステム開発・サーバセットアップサービス\n";
		$Mailbody .= " スピードプロモーション  http://anetm.com/ad/\n";
		$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";


		$Mailfrom=$PCEMAIL_R100;

		##戻り先
		$Retmail=$PCEMAIL_S400;
		$Errmail=$PCEMAIL_S400;

		$MEmail=$SPDEmailFutta;

		MAIL_BATMAIL();

	}







##メールマガジン購読者

	if ($MgzID eq 1){
	##厳選サンプルツール集の場合は、発行部数を更新します

		$Hkbsu=$rrrr;
		$PistrMCMMEMBID='0000000010';
		$PistrMSEQID='1';
		SQL_UPD_ADP6122_MCMMEMBIDMSEQIDHKBSU();
	}


	$Mailtitle = "【MZ $rrrr 件配信】 $now 現在配信";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";

	use MIME::Base64;
	$mimed = encode_base64($Head);

	&jcode'convert(*Head, "jis");

	chomp $mimed;
	$Head = "=?ISO-2022-JP?B?".$mimed."?=";


	open MAIL , "|$nkfpath -j | $sendmail -t " or die "メール送信処理失敗\n";

	print MAIL "From: $PCEMAIL_S200\n";
	print MAIL "To: $PCEMAIL_L200,$Mfrom\n";

	#print MAIL "Cc: $PCEMAIL_X100,$PCEMAIL_X200,$PCEMAIL_X300\n";
	#print MAIL "Bcc: $PCEMAIL_V100,$PCEMAIL_V200,$PCEMAIL_V300\n";

	#print MAIL "Cc: $PCEMAIL_X100\n";
	#print MAIL "Bcc: $PCEMAIL_V100,$PCEMAIL_V200\n";
	#print MAIL "Bcc: $PCEMAIL_V100\n";

	print MAIL "Subject: $Head\n";

	print MAIL "Return-Path: $PCEMAIL_S200\n";
	print MAIL "Errors-To: $PCEMAIL_S200\n";


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";

	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。




	$Mailbody = "\n";
	$Mailbody .= "お疲れ様です。アイネットマコトスタッフ一同様。\n";
	$Mailbody .= "$now 現在のanetm.comサービスの状況をお知らせします。\n";
	$Mailbody .= "\n";
	$Mailbody .= "以下は、今回のメールマガジンの配信実績です。\n";
	$Mailbody .= "■$Msubject \n\n";
	$Mailbody .= "今回配信数 \n $rrrr名に配信完了しました。\n";
	$Mailbody .= "\n";
	$Mailbody .= "$now から配信を開始。\n";
	$Mailbody .= "$endnow に配信を終了。\n";
	$Mailbody .= "\n";
	$Mailbody .= "以上、取り急ぎご連絡いたします。\n";
	$Mailbody .= "\n";


	#&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";

	close(MAIL);



	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"7\">メールマガジンメール配信対象者が完了</font></b></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "<p align=center>\n";
	print "<INPUT TYPE=button NAME=Add VALUE=戻る onClick=history.go(-1)>\n";
	print "<INPUT TYPE=button NAME=AEnd VALUE=終了 onClick=doIt('DSP_MPMAILOK','end')>\n";
	print "</p>\n";

	print "            <p align=\"center\">　</p>\n";
	print "            <div align=\"center\"></div>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</HTML>\n";

exit;
