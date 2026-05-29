#!/usr/local/bin/perl
##########################################
#   メイン　ＣＧＩ  2000.03.25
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
$PCCGINAME_02='m.cgi';
$PCCGINAME_03='mbg.cgi';

#競馬伝（３０００番台）
$PCTABLE_3000 = 'ANM_UMA_KHN';  ##馬マスタ
$PCTABLE_3010 = 'ANM_KEIBALACE_KHN';  ##競馬伝（ギャンブル大帝）レース基本テーブル（レース結果）
$PCTABLE_3020 = 'ANM_KEIBALACEID_MST';  ##競馬伝（ギャンブル大帝）次のレースIDＩＤ値情報（１レコードのみ）
$PCTABLE_3030 = 'ANM_KEIBALACE_LOG';  ##競馬伝（ギャンブル大帝）レース基本テーブル（レース結果）
$PCTABLE_3040 = 'ANM_KEIBALACE_MOZ';  ##競馬伝（ギャンブル大帝）レース基本テーブル（メンバーのかけた馬）明細
$PCTABLE_3050 = 'ANM_KEIBALACE_MSI';  ##競馬伝（ギャンブル大帝）レース結果テーブル(JavaScriptの記録）
$PCTABLE_3100 = 'ANM_WEZ_MST';  ##お天気マスタ
$PCTABLE_3110 = 'ANM_BAB_MST';  ##馬場マスタ
$PCTABLE_3120 = 'ANM_KYORI_MST';  ##距離マスタ
$PCTABLE_3200 = 'ANM_UMATYPE_MST';  ##馬タイプマスタ
$PCTABLE_3210 = 'ANM_UMALV_MST';  ##馬脚力マスタ
$PCTABLE_3220 = 'ANM_UMACON_MST';  ##馬体調マスタ
$PCTABLE_3300 = 'ANM_UMASOU_MST';  ##馬走力マスタ

#ツクル君のメールでビンゴ（３４００番台）
$PCTABLE_3410 = 'ANM_BINGO_KHN';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3412 = 'ANM_BINGO_NXT';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3420 = 'ANM_BINGOID_MST';  ##ツクル君のメールでビンゴ次のレースIDＩＤ値情報（１レコードのみ）
$PCTABLE_3430 = 'ANM_BINGO_MKH';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3440 = 'ANM_BINGO_MOZ';  ##ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細

$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6013 = 'ANM_MEMB_ADP';	  ##ユーザー基本

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6052 = 'ANM_MEMB_CIN';	  ##ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ

$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ
$PCTABLE_6150 = 'SOG_MEMB_MSG';	  ##最新メッセージマスタ（メンバーごと）

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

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

##20140107
$PCTABLE_7011 = 'ANM_SPOOL_DVS';	  ##デバイストークン

$PCTABLE_7030 = 'ANM_DVTKNMEMB_A01';	  ##デバイストークン
$PCTABLE_7031 = 'ANM_DVTKNMEMB_A02';	  ##デバイストークン
$PCTABLE_7032 = 'ANM_DVTKNMEMB_A03';	  ##デバイストークン
$PCTABLE_7033 = 'ANM_DVTKNMEMB_A04';	  ##デバイストークン
$PCTABLE_7034 = 'ANM_DVTKNMEMB_A05';	  ##デバイストークン
$PCTABLE_7035 = 'ANM_DVTKNMEMB_A061';	  ##デバイストークン
$PCTABLE_7036 = 'ANM_DVTKNMEMB_A07';	  ##デバイストークン
$PCTABLE_7037 = 'ANM_DVTKNMEMB_A08';	  ##デバイストークン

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

#マガジンＩＤ
$PCMGZID_01 = '1';	#厳選サンプルツール集
$PCMGZID_02 = '2';	#ツクル君の独り言

$PCMGZID_03 = '3';	#VCON NEWS バーチャルコネクション会報誌（必須）
$PCMGZID_04 = '4';	#VCON NEWS バーチャルコネクション会報誌i-mode（必須）

$PCMGZID_05 = '5';	#ツクル君のメールでビンゴ！予告！



#ツクル君のコインＩＤ
$PCCOINID_1000 = '1000';	#01ビンゴ抽選番号４こまでチャンス
$PCCOINID_1001 = '1001';	#02ビンゴ抽選番号５こまでチャンス
$PCCOINID_1002 = '1002';	#03ビンゴ抽選番号６こまでチャンス
$PCCOINID_1003 = '1003';	#04ビンゴ抽選番号７こまでチャンス
$PCCOINID_1004 = '1004';	#05ビンゴ配当２倍チャンス
$PCCOINID_1005 = '1005';	#05ビンゴ配当５倍チャンス
$PCCOINID_1006 = '1006';	#05ビンゴ配当１０倍チャンス
$PCCOINID_1007 = '1007';	#05ビンゴ配当５０倍チャンス
$PCCOINID_1008 = '1008';	#04ビンゴ抽選番号１２こまでチャンス（激レア）
$PCCOINID_1009 = '1009';	#04ビンゴ抽選番号１５こまでチャンス（激レア）
$PCCOINID_2000 = '2000';	#06かけっこ配当２倍チャンス
$PCCOINID_2001 = '2001';	#07かけっこ２着でもボーナスチャンス
$PCCOINID_2002 = '2002';	#08かけっこビリでもボーナスチャンス
$PCCOINID_2003 = '2003';	#06かけっこ配当５倍チャンス
$PCCOINID_2004 = '2004';	#06かけっこ配当１０倍チャンス
$PCCOINID_2005 = '2005';	#06かけっこ配当５０倍チャンス
$PCCOINID_2006 = '2006';	#06かけっこ配当１００倍チャンス
$PCCOINID_3000 = '3000';	#09めくりっこ２！配当２倍チャンス（すぅぱぁも含む）
$PCCOINID_3001 = '3001';	#10めくりっこ２！パーフェクトチャンス！（すぅぱぁも含む）（勝利後、盤面がすべて黒こまになります）
$PCCOINID_3002 = '3002';	#09めくりっこ２！配当５倍チャンス（すぅぱぁも含む）
$PCCOINID_3003 = '3003';	#09めくりっこ２！配当１０倍チャンス（すぅぱぁも含む）
$PCCOINID_3004 = '3004';	#09めくりっこ２！配当５０倍チャンス（すぅぱぁも含む）
$PCCOINID_4000 = '4000';	#11クイズ配当２倍チャンス
$PCCOINID_4001 = '4001';	#11クイズ配当５倍チャンス
$PCCOINID_4002 = '4002';	#11クイズ配当１０倍チャンス
$PCCOINID_4003 = '4003';	#11クイズ配当５０倍チャンス
$PCCOINID_5000 = '5000';	#12パネラー配当２倍チャンス
$PCCOINID_5001 = '5001';	#12パネラー配当５倍チャンス
$PCCOINID_5002 = '5002';	#12パネラー配当１０倍チャンス
$PCCOINID_5003 = '5003';	#12パネラー配当５０倍チャンス
$PCCOINID_6000 = '6000';	#13世直し旅配当２倍チャンス
$PCCOINID_6001 = '6001';	#13世直し旅配当５倍チャンス
$PCCOINID_6002 = '6002';	#13世直し旅配当１０倍チャンス
$PCCOINID_6003 = '6003';	#13世直し旅配当５０倍チャンス
$PCCOINID_7000 = '7000';	#13ビンゴバトラー配当２倍チャンス
$PCCOINID_7001 = '7001';	#13ビンゴバトラー配当５倍チャンス
$PCCOINID_7002 = '7002';	#13ビンゴバトラー配当１０倍チャンス
$PCCOINID_7003 = '7003';	#13ビンゴバトラー配当５０倍チャンス
$PCCOINID_8000 = '8000';	#13ピース名鑑配当２倍チャンス
$PCCOINID_8001 = '8001';	#13ピース名鑑配当５倍チャンス
$PCCOINID_8002 = '8002';	#13ピース名鑑配当１０倍チャンス
$PCCOINID_8003 = '8003';	#13ピース名鑑配当５０倍チャンス
$PCCOINID_9000 = '9000';	#13有効期限を３日プラスチャンス（無条件にすべて）育てゲームで天使になると必ず獲得できる
$PCCOINID_9001 = '9001';	#13有効期限を１５日プラスチャンス（無条件にすべて）育てゲームで天使になると獲得できる可能性あり（レア）



#GP区分ID
$PCGPKBNID_00 = '0';	#デフォルト
$PCGPKBNID_01 = '1';	#ツクル君の育てゲーム４
$PCGPKBNID_02 = '2';	#メールでビンゴ
$PCGPKBNID_03 = '3';	#かけっこ
$PCGPKBNID_04 = '4';	#めくりっこ２
$PCGPKBNID_05 = '5';	#めくりっこ２すぅぱぁ
$PCGPKBNID_06 = '6';	#クイズ
$PCGPKBNID_07 = '7';	#パネラー
$PCGPKBNID_08 = '8';	#世直し旅
$PCGPKBNID_09 = '9';	#スピードくじ
$PCGPKBNID_10 = '10';	#めくビンゴ！
$PCGPKBNID_11 = '11';	#ビンゴバトラー！
$PCGPKBNID_12 = '12';	#ピース名鑑！
$PCGPKBNID_13 = '13';	#七福神メールでビンゴ
$PCGPKBNID_14 = '14';	#七福神ビンゴバトラー！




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


#メールアドレス設定
#$PCEMAIL_10 = 'info@requestem.com';
#$PCEMAIL_20 = 'tech@requestem.com';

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


require "$PCMOJPATH/SQL/SQL3000.CGI";
require "$PCMOJPATH/SQL/SQL3010.CGI";
require "$PCMOJPATH/SQL/SQL3020.CGI";
require "$PCMOJPATH/SQL/SQL3030.CGI";
require "$PCMOJPATH/SQL/SQL3040.CGI";
require "$PCMOJPATH/SQL/SQL3050.CGI";
require "$PCMOJPATH/SQL/SQL3100.CGI";
require "$PCMOJPATH/SQL/SQL3110.CGI";
require "$PCMOJPATH/SQL/SQL3120.CGI";
require "$PCMOJPATH/SQL/SQL3200.CGI";
require "$PCMOJPATH/SQL/SQL3210.CGI";
require "$PCMOJPATH/SQL/SQL3220.CGI";
require "$PCMOJPATH/SQL/SQL3300.CGI";

require "$PCMOJPATH/SQL/SQL3410.CGI";
require "$PCMOJPATH/SQL/SQL3412.CGI";
require "$PCMOJPATH/SQL/SQL3420.CGI";
require "$PCMOJPATH/SQL/SQL3430.CGI";
require "$PCMOJPATH/SQL/SQL3440.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6013.CGI";

require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6052.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6140.CGI";
require "$PCMOJPATH/SQL/SQL6150.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";

require "$PCMOJPATH/SQL/SQL6662.CGI";

require "$PCMOJPATH/SQL/SQL6910.CGI";
require "$PCMOJPATH/SQL/SQL6914.CGI";
require "$PCMOJPATH/SQL/SQL6915.CGI";
require "$PCMOJPATH/SQL/SQL6920.CGI";
require "$PCMOJPATH/SQL/SQL6930.CGI";
require "$PCMOJPATH/SQL/SQL6931.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";

##20140107
require "$PCMOJPATH/SQL/SQL7011.CGI";

require "$PCMOJPATH/SQL/SQL7030.CGI";
require "$PCMOJPATH/SQL/SQL7031.CGI";
require "$PCMOJPATH/SQL/SQL7032.CGI";
require "$PCMOJPATH/SQL/SQL7033.CGI";
require "$PCMOJPATH/SQL/SQL7034.CGI";
require "$PCMOJPATH/SQL/SQL7035.CGI";
require "$PCMOJPATH/SQL/SQL7036.CGI";
require "$PCMOJPATH/SQL/SQL7037.CGI";


require "$PCMOJPATH/ANM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

require "$PCMOJPATH/SQL/SQLADP6010.CGI";
require "$PCMOJPATH/SQL/SQLADP6019.CGI";

require "$PCMOJPATH/SQL/SQLADP6190.CGI";
require "$PCMOJPATH/SQL/SQLADP6191.CGI";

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

	$mday1 = substr($mday+101,1,2);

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



	#テーブルフルのエラーが発生しているので、ディスクに書き込みます。
	SQL_ADMIN_SQL_BIG_TABLES_D();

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

	#$Vtextcm1=$Vtext;
	#$Vtextcm2=$Vtext2;

	#ビンゴ終了フラグ初期化 1:終了で次回のビンゴ準備を行う
	$BingEndFlg=1;

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>ビンゴ抽選中です</TITLE>\n";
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

	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"000000000M\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	#print "<br><textarea wrap = hard  rows =10 cols = 64  NAME = MSGNAM  >\n";
	#print "$Msgnam";
	#print "</textarea ><br>\n";





	print "<b><font size=7>ビンゴ抽選中！</font></b><br>\n";

##前回のビンゴ抽選のレース結果を作成します。


	#現在行われているビンゴのＩＤを取得します。
	#SQL_CHK_3410_BINGOIDDESC1();
	SQL_CHK_3410_BINGOIDDESC2();
	if ($intRet eq 0){
	#ビンゴは、行われていない

	}else{
	#ビンゴが行われていた。

##抽選に参照するのは、必ず一回前のもの（これは、２回並行リレータスクのため）

		#レース結果の作成を行います。
##２回フェッチする（前回）（これは、２回並行リレータスクのため）
		$ref = $sth->fetchrow_hashref();
		$ref = $sth->fetchrow_hashref();

		#最大シーケンス番号を取得します。
	       	$BingoID = $ref->{'BINGOID'};
	       	$Hcnt = $ref->{'HCNT'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$Fidn = $ref->{'FIDN'};

	       	$Lcline1 = $ref->{'LCLINE1'};
	       	$Lcline2 = $ref->{'LCLINE2'};

##ラッキーライン増設ここから
	       	$Lcline3 = $ref->{'LCLINE3'};
	       	$Lcline4 = $ref->{'LCLINE4'};
##ラッキーライン増設ここまで

	       	$TyusenF1 = $ref->{'F1'};
	       	$TyusenF2 = $ref->{'F2'};
	       	$TyusenF3 = $ref->{'F3'};
	       	$TyusenF4 = $ref->{'F4'};
	       	$TyusenF5 = $ref->{'F5'};
	       	$TyusenF6 = $ref->{'F6'};
	       	$TyusenF7 = $ref->{'F7'};
	       	$TyusenF8 = $ref->{'F8'};
	       	$TyusenF9 = $ref->{'F9'};
	       	$TyusenF10 = $ref->{'F10'};
	       	$TyusenF11 = $ref->{'F11'};
	       	$TyusenF12 = $ref->{'F12'};
	       	$TyusenF13 = $ref->{'F13'};
	       	$TyusenF14 = $ref->{'F14'};
	       	$TyusenF15 = $ref->{'F15'};

		#今回の番号を抽選します。
		#ただし、番号はユニークであるため、前回抽選した番号に該当した場合は、再度抽選を行います。

		#配列全体を空のリストにする
		#@FIDNOderrnd = (); 
		splice (@FIDNOderrnd,0);

		$FIDNsthkeisairr=0;

		$PistrBINGOID=$BingoID;
		$PistrMEMBID='000000000M';
		#クローズ分のみ抜き取ります。
		$PistrFIDH=0;
		SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPEN();
		$sthkeisai = $sth;


		while($ref = $sthkeisai->fetchrow_hashref()) {

		       	$VFidn = $ref->{'FIDN'};
			
			$FIDNsthkeisairr++;
			splice (@FIDNOderrnd ,$FIDNsthkeisairr,1,$VFidn);


		}

		#乱数
		$RndoderID= int(rand $FIDNsthkeisairr);
		$Fidn=$FIDNOderrnd[$RndoderID];



#抽選予\告機能\
		if ($Hcnt eq 0){
			if ($TyusenF1 >0 and $TyusenF1<26){
				$Fidn=$TyusenF1;
			}
		}
		if ($Hcnt eq 1){
			if ($TyusenF1 eq $TyusenF2){
			}else{
				if ($TyusenF2 >0 and $TyusenF2<26){
					$Fidn=$TyusenF2;
				}
			}
		}
		if ($Hcnt eq 2){
			if ($TyusenF1 eq $TyusenF2 or $TyusenF1 eq $TyusenF3){
			}else{
				if ($TyusenF3 >0 and $TyusenF3<26){
					$Fidn=$TyusenF3;
				}
			}
		}

		if ($Hcnt eq 3){
			if ($TyusenF4 >0 and $TyusenF4<26){
				$Fidn=$TyusenF4;
			}
		}
		if ($Hcnt eq 4){
			if ($TyusenF5 >0 and $TyusenF5<26){
				$Fidn=$TyusenF5;
			}
		}
		if ($Hcnt eq 5){
			if ($TyusenF6 >0 and $TyusenF6<26){
				$Fidn=$TyusenF6;
			}
		}
		if ($Hcnt eq 6){
			if ($TyusenF7 >0 and $TyusenF7<26){
				$Fidn=$TyusenF7;
			}
		}
		if ($Hcnt eq 7){
			if ($TyusenF8 >0 and $TyusenF8<26){
				$Fidn=$TyusenF8;
			}
		}
		if ($Hcnt eq 8){
			if ($TyusenF9 >0 and $TyusenF9<26){
				$Fidn=$TyusenF9;
			}
		}
		if ($Hcnt eq 9){
			if ($TyusenF10 >0 and $TyusenF10<26){
				$Fidn=$TyusenF10;
			}
		}
		if ($Hcnt eq 10){
			if ($TyusenF11 >0 and $TyusenF11<26){
				$Fidn=$TyusenF11;
			}
		}
		if ($Hcnt eq 11){
			if ($TyusenF12 >0 and $TyusenF12<26){
				$Fidn=$TyusenF12;
			}
		}
		if ($Hcnt eq 12){
			if ($TyusenF13 >0 and $TyusenF13<26){
				$Fidn=$TyusenF13;
			}
		}
		if ($Hcnt eq 13){
			if ($TyusenF14 >0 and $TyusenF14<26){
				$Fidn=$TyusenF14;
			}
		}
		if ($Hcnt eq 14){
			if ($TyusenF15 >0 and $TyusenF15<26){
				$Fidn=$TyusenF15;
			}
		}


		print "FIDN $Fidn<br>\n";

		#今回の抽選番号をセットします。
		$PistrBINGOID=$BingoID;
		SQL_UPD_3410_BINGOIDFIDN();


		#抽選回数をインクリメント
		$Hcnt++;
		$PistrBINGOID=$BingoID;
		SQL_UPD_3410_BINGOIDHCNT();

		#参加している人全員の抽選番号と、パネルオープンフラグを一括更新します。
		$PistrBINGOID=$BingoID;
		$PistrFIDN=$Fidn;
		#オープンにします。
		$Fidh=1;
		SQL_UPD_3440_BINGOIDFIDH();

		$FidnNow=$Fidn;

		#２桁に調整する
		$FidnNow = substr($FidnNow+100,1,2);

		#今回は、何回目の抽選か？ MAXHCNT を超える場合は、このビンゴは終了となります。
		if ($Hcnt >= $Maxhcnt){
		#ビンゴ終了

			#終了通知
			#さらに、次回のビンゴの準備を実行するフラグを立てます。


			$BingEndFlg=1;

		}else{
			#継続
			$BingEndFlg=0;


		}


		$MFidnSHTML='';
		$MFidnS='';
		$OOatari='';

		$PistrBINGOID=$BingoID;
		$PistrMEMBID='000000000M';
		#オープン分のみ抜き取ります。
		$PistrFIDH=1;
		$Rkai=0;
		#SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPEN();
		SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPENLIST();
		while($ref = $sth->fetchrow_hashref()) {

		       	$VFidn = $ref->{'FIDN'};
			#２桁に調整する
			$VFidn = substr($VFidn+100,1,2);

		       	$VHTMLTrkymd = $ref->{'TRKYMD'};
		       	$VHTMLTrktim = $ref->{'TRKTIM'};

			$Rkai++;			
			$MFidnS .= $VFidn.' ';

			$MFidnSHTML .= "$Rkai 回目の抽選番号は<br>\n";
			$MFidnSHTML .= "┏━┓ <br>\n";
			$MFidnSHTML .= "┃$VFidn┃ $VFidn 番  です。($VHTMLTrkymd $VHTMLTrktim）<br>\n";
			$MFidnSHTML .= "┗━┛ <br>\n";
			#$MFidnSHTML .= "$Rkai 回目の抽選番号は<br>\n";

		}





	#発表ページの作成
		$file = "$PCMOJPATH/bingonolist.htm";
		#書きこむ
		#if (!open(OUT,">>$file")) { &error('システムエラー','ファイルを書きこみオープンできません.'); }
		open(OUT,">$file") || die "Busy! : $!\n";

		print OUT "<HTML>\n";
		print OUT "<HEAD>\n";
		print OUT "<TITLE>第 $BingoID 回ツクル君のメールでビンゴ！ 抽選番号の発表\</TITLE>\n";
		print OUT "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print OUT "</HEAD>\n";
		print OUT "<body>\n";
		print OUT "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";


		print OUT "<br>\n";

		print OUT "<font color=#9966FF size=3>第 $BingoID 回ツクル君のメールでビンゴ！ 抽選番号の発表\ </font>$now 更新<br>\n";


		print OUT "<font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print OUT "$MFidnSHTML\n";
		print OUT "</font>\n";

		print OUT "\n";
		#print OUT "<hr color=#6633FF>\n";
		print OUT "さらに、　第 $BingoID 回ツクル君のメールでビンゴ！　へ参加いただいております方には、<br>個別に、ご参加いただいているビンゴカードに沿った解説を交えて、<br>メールでご連絡差し上げますので、ご確認いただきますようお願いいたします。<br>\n";
		print OUT "ラッキーラインのご説明や、ビンゴ状況の情報が記載されております。<br>\n";
		print OUT "<a href=\"bingo.htm\">\n";
		print OUT "詳しくは、こちらをご覧ください。\n";
		print OUT "</a>\n";
		print OUT "<br>\n";
		print OUT "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
		print OUT "</body>\n";
		print OUT "</HTML>\n";

		close(OUT);




###退避

		#最大シーケンス番号を取得します。
	       	$KONBingoID = $BingoID;
	       	$KONHcnt = $Hcnt;
	       	$KONMaxhcnt = $Maxhcnt;
	       	$KONFidn = $Fidn;

	       	$KONLcline1 = $Lcline1;
	       	$KONLcline2 = $Lcline2;

##ラッキーライン増設ここから
	       	$KONLcline3 = $Lcline3;
	       	$KONLcline4 = $Lcline4;
##ラッキーライン増設ここまで

	       	$KONTyusenF1 = $TyusenF1;
	       	$KONTyusenF2 = $TyusenF2;
	       	$KONTyusenF3 = $TyusenF3;
	       	$KONTyusenF4 = $TyusenF4;
	       	$KONTyusenF5 = $TyusenF5;
	       	$KONTyusenF6 = $TyusenF6;
	       	$KONTyusenF7 = $TyusenF7;
	       	$KONTyusenF8 = $TyusenF8;
	       	$KONTyusenF9 = $TyusenF9;
	       	$KONTyusenF10 = $TyusenF10;
	       	$KONTyusenF11 = $TyusenF11;
	       	$KONTyusenF12 = $TyusenF12;
	       	$KONTyusenF13 = $TyusenF13;
	       	$KONTyusenF14 = $TyusenF14;
	       	$KONTyusenF15 = $TyusenF15;




##次回のビンゴの準備を行います。

		if ($BingEndFlg eq 1){
		#新規作成

			#まず、レースIDを採番します。
			#採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
			SQL_CHK_3420_ALL();


			if ($intRet eq 0){

				$BingoID = 1;
				#すばやく更新
				SQL_INS_3420_BINGOID();

			}
			else {


				$ref = $sth->fetchrow_hashref();
				#最大シーケンス番号を取得します。
			       	$MaxbingoID = $ref->{'BINGOID'};
				$MaxbingoID = $MaxbingoID + 1;

				$BingoID = $MaxbingoID;
				#すばやく更新
				SQL_UPD_3420_BINGOID();

			}	
			

			#レースのオーダーを追加します。
			$PistrBINGOID = $BingoID;
			SQL_CHK_3410_BINGOID();
			if ($intRet eq 0){
			#レースのオーダーを追加します。

				$Bingonam = "第 $BingoID 回ビンゴ($now)";

				#ビンゴ基本テーブルを追加します（１レコード）

				$Hcnt=0;
				$Maxhcnt=15;
				$Fidn=0;
				$Fidh=0;

				$Lcline1=0;
				$Lcline2=0;

##ラッキーライン増設ここから
				$Lcline3=0;
				$Lcline4=0;
##ラッキーライン増設ここまで


				$PistrBINGOID = $BingoID;
				SQL_CHK_3412_BINGOID();
				if ($intRet eq 0){
				#予\告なし
					$TyusenF1=0;
					$TyusenF2=0;
					$TyusenF3=0;
					$TyusenF4=0;
					$TyusenF5=0;
					$TyusenF6=0;
					$TyusenF7=0;
					$TyusenF8=0;
					$TyusenF9=0;
					$TyusenF10=0;
					$TyusenF11=0;
					$TyusenF12=0;
					$TyusenF13=0;
					$TyusenF14=0;
					$TyusenF15=0;
				}else{

					$ref = $sth->fetchrow_hashref();

				       	$TyusenF1 = $ref->{'F1'};
				       	$TyusenF2 = $ref->{'F2'};
				       	$TyusenF3 = $ref->{'F3'};
				       	$TyusenF4 = $ref->{'F4'};
				       	$TyusenF5 = $ref->{'F5'};
				       	$TyusenF6 = $ref->{'F6'};
				       	$TyusenF7 = $ref->{'F7'};
				       	$TyusenF8 = $ref->{'F8'};
				       	$TyusenF9 = $ref->{'F9'};
				       	$TyusenF10 = $ref->{'F10'};
				       	$TyusenF11 = $ref->{'F11'};
				       	$TyusenF12 = $ref->{'F12'};
				       	$TyusenF13 = $ref->{'F13'};
				       	$TyusenF14 = $ref->{'F14'};
				       	$TyusenF15 = $ref->{'F15'};

				}



				$Bingo1=0;
				$Bingo2=0;
				$Bingo3=0;

##ラッキーラインここから

				$rrrrrrr=0;
				while(1){
					$rrrrrrr++;
					if ($rrrrrrr>5000){
						last;
					}

					$Lcline1= int(rand 12)+1;
					if ($Lcline1 < 1 or $Lcline1 >12){
						$Lcline1=7;
					}
					last;
				}


				$rrrrrrr=0;
				while(1){
					$rrrrrrr++;
					if ($rrrrrrr>5000){
						last;
					}

					$Lcline2= int(rand 12)+1;
					if ($Lcline2 < 1 or $Lcline2 >12){
						$Lcline2=8;
					}

					if ($Lcline1 eq $Lcline2 ){
					}else{
						last;
					}

				}

#				$rrrrrrr=0;
#				while(1){
#					$rrrrrrr++;
#					if ($rrrrrrr>5000){
#						last;
#					}
#
#					$Lcline3= int(rand 12)+1;
#					if ($Lcline3 < 1 or $Lcline3 >12){
#						$Lcline3=9;
#					}
#
#					if ($Lcline1 eq $Lcline3 or $Lcline2 eq $Lcline3 ){
#					}else{
#						last;
#					}
#
#				}
#
##ラッキーラインここまで

				SQL_INS_3410_BINGOID();


				#ビンゴメンバー基本テービルを追加します。（１レコード）
				$Fidkitaigp=0;
				$Bingosu=0;
				#ID は、ビンゴ履歴用で登録します。
				$MembID='000000000M';
				SQL_INS_3430_BINGOIDMEMBID();


				#ビンゴ番号のシーケンスを明細で登録します。

				#２５件のレコードを追加

				$Fr=0;
				while(1){
					$Fr++;
					if ($Fr > 25){
						last;
					}
					#クローズ状態
					$Fidn=0;

					#フィールド番号
					$FID=$Fr;

					#ビンゴ番号
					$Fidn=$Fr;

					#期待ＧＰはなし
					$Fidkitaigp=0;

					SQL_INS_3440_BINGOIDFID();
				}


				#過去５回前のログを削除します
				$DELBingoID = $BingoID-5;
				#削除を実行します。
				$PistrBINGOID = $DELBingoID;
				SQL_DEL_3440_BINGOIDOLD();
				print "実行ＳＱＬ文：<br>$query<br>\n";
				print "$DELBingoID 回以前 ログの物理削除実行 完了！ <br>\n";



				#乱数
#				$TyusenF1= int(rand 25)+1;
#
#				if ($TyusenF1 < 1 or $TyusenF1 >25){
#					$TyusenF1=1;
#				}
#
#				$RndCnt=0;
#				while(1){
#					$RndCnt++;
#					if ($RndCnt>500){
#						last;
#					}
#					$TyusenF2= int(rand 25)+1;
#					if ($TyusenF2 < 1 or $TyusenF2 >25 or $TyusenF1 eq $TyusenF2){
#					}else{
#						last;
#					}
#				}
#
#				$RndCnt=0;
#				while(1){
#					$RndCnt++;
#					if ($RndCnt>500){
#						last;
#					}
#					$TyusenF3= int(rand 25)+1;
#					if ($TyusenF3 < 1 or $TyusenF3 >25 or $TyusenF2 eq $TyusenF3 or $TyusenF1 eq $TyusenF3){
#					}else{
#						last;
#					}
#				}
#



				$TyusenF1=0;
				$TyusenF2=0;
				$TyusenF3=0;
				$TyusenF4=0;
				$TyusenF5=0;
				$TyusenF6=0;
				$TyusenF7=0;
				$TyusenF8=0;
				$TyusenF9=0;
				$TyusenF10=0;
				$TyusenF11=0;
				$TyusenF12=0;
				$TyusenF13=0;
				$TyusenF14=0;
				$TyusenF15=0;

				##15回分の抽選を行います
				$tyusencnt=0;
				while(1){
					$tyusencnt++;
					if ($tyusencnt>15){
						last;
					}

					$RndCnt=0;
					while(1){
						$RndCnt++;
						if ($RndCnt>5000){
							last;
						}

						$CHK_Tyusenbango=0;

						if ($tyusencnt eq 1){
							$TyusenF1= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF1;
						}
						if ($tyusencnt eq 2){
							$TyusenF2= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF2;
						}
						if ($tyusencnt eq 3){
							$TyusenF3= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF3;
						}
						if ($tyusencnt eq 4){
							$TyusenF4= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF4;
						}
						if ($tyusencnt eq 5){
							$TyusenF5= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF5;
						}
						if ($tyusencnt eq 6){
							$TyusenF6= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF6;
						}
						if ($tyusencnt eq 7){
							$TyusenF7= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF7;
						}
						if ($tyusencnt eq 8){
							$TyusenF8= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF8;
						}
						if ($tyusencnt eq 9){
							$TyusenF9= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF9;
						}
						if ($tyusencnt eq 10){
							$TyusenF10= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF10;
						}
						if ($tyusencnt eq 11){
							$TyusenF11= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF11;
						}
						if ($tyusencnt eq 12){
							$TyusenF12= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF12;
						}
						if ($tyusencnt eq 13){
							$TyusenF13= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF13;
						}
						if ($tyusencnt eq 14){
							$TyusenF14= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF14;
						}
						if ($tyusencnt eq 15){
							$TyusenF15= int(rand 25)+1;
							$CHK_Tyusenbango=$TyusenF15;
						}

						$CHK_chkflg=0;
						CHK_TYUSENBANGOLIST();
						if ($CHK_chkflg eq 1){
							last;
						}

					}

				}


				#２回先の予想をします。
				$BingoIDW=$BingoID;
				$BingoID = $BingoID+2;
				$BingoIDNXT=$BingoID;
				SQL_INS_3412_BINGOID();
				$BingoID=$BingoIDW;



				#このタイミングで、予告メールマガジンの予約を行います。
				$nextFidhxlc01='  ';
				$nextFidhxlc02='  ';
				$nextFidhxlc03='  ';
				$nextFidhxlc04='  ';
				$nextFidhxlc05='  ';
				$nextFidhxlc06='  ';
				$nextFidhxlc07='  ';
				$nextFidhxlc08='  ';
				$nextFidhxlc09='  ';
				$nextFidhxlc10='  ';
				$nextFidhxlc11='  ';
				$nextFidhxlc12='  ';
				$nextFidhxlc13='  ';
				$nextFidhxlc14='  ';
				$nextFidhxlc15='  ';
				$nextFidhxlc16='  ';
				$nextFidhxlc17='  ';
				$nextFidhxlc18='  ';
				$nextFidhxlc19='  ';
				$nextFidhxlc20='  ';
				$nextFidhxlc21='  ';
				$nextFidhxlc22='  ';
				$nextFidhxlc23='  ';
				$nextFidhxlc24='  ';
				$nextFidhxlc25='  ';

				$nextBingonolc01=0;
				$nextBingonolc02=0;
				$nextBingonolc03=0;
				$nextBingonolc04=0;
				$nextBingonolc05=0;
				$nextBingonolc06=0;
				$nextBingonolc07=0;
				$nextBingonolc08=0;
				$nextBingonolc09=0;
				$nextBingonolc10=0;
				$nextBingonolc11=0;
				$nextBingonolc12=0;

				#全１２ライン
				$Bingolinenam='■';
##ラッキーライン増設ここから
				if ($Lcline1 eq 1 or $Lcline2 eq 1 or $Lcline3 eq 1 or $Lcline4 eq 1){
				#ビンゴ！
					$nextBingonolc01=1;
					$nextFidhxlc01=$Bingolinenam;
					$nextFidhxlc02=$Bingolinenam;
					$nextFidhxlc03=$Bingolinenam;
					$nextFidhxlc04=$Bingolinenam;
					$nextFidhxlc05=$Bingolinenam;
				}
				if ($Lcline1 eq 2 or $Lcline2 eq 2 or $Lcline3 eq 2 or $Lcline4 eq 2){
				#ビンゴ！
					$nextBingonolc02=1;
					$nextFidhxlc06=$Bingolinenam;
					$nextFidhxlc07=$Bingolinenam;
					$nextFidhxlc08=$Bingolinenam;
					$nextFidhxlc09=$Bingolinenam;
					$nextFidhxlc10=$Bingolinenam;
				}
				if ($Lcline1 eq 3 or $Lcline2 eq 3 or $Lcline3 eq 3 or $Lcline4 eq 3){
				#ビンゴ！
					$nextBingonolc03=1;
					$nextFidhxlc11=$Bingolinenam;
					$nextFidhxlc12=$Bingolinenam;
					$nextFidhxlc13=$Bingolinenam;
					$nextFidhxlc14=$Bingolinenam;
					$nextFidhxlc15=$Bingolinenam;
				}
				if ($Lcline1 eq 4 or $Lcline2 eq 4 or $Lcline3 eq 4 or $Lcline4 eq 4){
				#ビンゴ！
					$nextBingonolc04=1;
					$nextFidhxlc16=$Bingolinenam;
					$nextFidhxlc17=$Bingolinenam;
					$nextFidhxlc18=$Bingolinenam;
					$nextFidhxlc19=$Bingolinenam;
					$nextFidhxlc20=$Bingolinenam;
				}
				if ($Lcline1 eq 5 or $Lcline2 eq 5 or $Lcline3 eq 5 or $Lcline4 eq 5){
				#ビンゴ！
					$nextBingonolc05=1;
					$nextFidhxlc21=$Bingolinenam;
					$nextFidhxlc22=$Bingolinenam;
					$nextFidhxlc23=$Bingolinenam;
					$nextFidhxlc24=$Bingolinenam;
					$nextFidhxlc25=$Bingolinenam;
				}
				if ($Lcline1 eq 6 or $Lcline2 eq 6 or $Lcline3 eq 6 or $Lcline4 eq 6){
				#ビンゴ！
					$nextBingonolc06=1;
					$nextFidhxlc01=$Bingolinenam;
					$nextFidhxlc06=$Bingolinenam;
					$nextFidhxlc11=$Bingolinenam;
					$nextFidhxlc16=$Bingolinenam;
					$nextFidhxlc21=$Bingolinenam;
				}
				if ($Lcline1 eq 7 or $Lcline2 eq 7 or $Lcline3 eq 7 or $Lcline4 eq 7){
				#ビンゴ！
					$nextBingonolc07=1;
					$nextFidhxlc02=$Bingolinenam;
					$nextFidhxlc07=$Bingolinenam;
					$nextFidhxlc12=$Bingolinenam;
					$nextFidhxlc17=$Bingolinenam;
					$nextFidhxlc22=$Bingolinenam;
				}
				if ($Lcline1 eq 8 or $Lcline2 eq 8 or $Lcline3 eq 8 or $Lcline4 eq 8){
				#ビンゴ！
					$nextBingonolc08=1;
					$nextFidhxlc03=$Bingolinenam;
					$nextFidhxlc08=$Bingolinenam;
					$nextFidhxlc13=$Bingolinenam;
					$nextFidhxlc18=$Bingolinenam;
					$nextFidhxlc23=$Bingolinenam;
				}
				if ($Lcline1 eq 9 or $Lcline2 eq 9 or $Lcline3 eq 9 or $Lcline4 eq 9){
				#ビンゴ！
					$nextBingonolc09=1;
					$nextFidhxlc04=$Bingolinenam;
					$nextFidhxlc09=$Bingolinenam;
					$nextFidhxlc14=$Bingolinenam;
					$nextFidhxlc19=$Bingolinenam;
					$nextFidhxlc24=$Bingolinenam;
				}
				if ($Lcline1 eq 10 or $Lcline2 eq 10 or $Lcline3 eq 10 or $Lcline4 eq 10){
				#ビンゴ！
					$nextBingonolc10=1;
					$nextFidhxlc05=$Bingolinenam;
					$nextFidhxlc10=$Bingolinenam;
					$nextFidhxlc15=$Bingolinenam;
					$nextFidhxlc20=$Bingolinenam;
					$nextFidhxlc25=$Bingolinenam;
				}
				if ($Lcline1 eq 11 or $Lcline2 eq 11 or $Lcline3 eq 11 or $Lcline4 eq 11){
				#ビンゴ！
					$nextBingonolc11=1;
					$nextFidhxlc01=$Bingolinenam;
					$nextFidhxlc07=$Bingolinenam;
					$nextFidhxlc13=$Bingolinenam;
					$nextFidhxlc19=$Bingolinenam;
					$nextFidhxlc25=$Bingolinenam;
				}
				if ($Lcline1 eq 12 or $Lcline2 eq 12 or $Lcline3 eq 12 or $Lcline4 eq 12){
				#ビンゴ！
					$nextBingonolc12=1;
					$nextFidhxlc21=$Bingolinenam;
					$nextFidhxlc17=$Bingolinenam;
					$nextFidhxlc13=$Bingolinenam;
					$nextFidhxlc09=$Bingolinenam;
					$nextFidhxlc05=$Bingolinenam;

				}
##ラッキーライン増設ここまで

				#ヘッダ広告
				$Vtext='';
				#フッタ広告
				$Vtext2='';

				$DSP_CMRNDOMMZ_AdcontID='';
				$DSP_ADPCMRNDOMMZ_AdcontID='';

				#if ($MembID eq '000000000M'){
				#}else{
					##記事中
					$Dsp_Cmrondom2_Basyo=2;
					#広告をランダムにゲット
					DSP_CMRNDOM2();
				#}


				$BBBVtextcm1=$Vtext;
				$BBBVtextcm2=$Vtext2;

				$Melmagx = "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .="【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号\n";
				$Melmagx .= "ツクル君から 「ツクル君のメールでビンゴ！」のお知らせです。\n";
				
				#$Melmagx .= "Home: http://anetm.com/m/  当選者は http://anetm.com/m/gprank.htm\n";
				
				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "当選者は https://www.anetm.com/m/m.php?SC=dsp_rgmhappyou\n";

				#$Melmagx .= "\n";
				#$Melmagx .= "◆◆◆  専用レンタルサーバーをご利用なら、ここがお勧めです。   ◆◆◆\n";
				#$Melmagx .= "(^^)>  http://anetm.com/ATLINK/  24時間 手取り足取り、安心サポート！\n";
				$Melmagx .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";

				#$Melmagx .= "ツクル君「 また、携帯がつながらないや・・・ 」\n";
				$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "$BBBVtextcm1\n";
				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  １．┃ビンゴゲームルール                                  ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "    縦、横、斜めのラインを揃えるビンゴゲームです。\n";
				$Melmagx .= "    見事、揃えることができれば、グローバルポイント（ＧＰ）を獲得できます。\n";
				$Melmagx .= "\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/m.php?SC=dsp_role\n";
				$Melmagx .= "\n";
				$Melmagx .= "    前回の抽選番号の一覧です。\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/m.php?SC=dsp_rgmsokuhou\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ★第 $KONBingoID 回 抽選番号一覧\n";
				$Melmagx .= "   $MFidnS\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				#$Melmagx .= "    前月の七福神のビンゴゲームによる賞品の当選者の一覧です。\n";
				#$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				#$Melmagx .= "    → http://anetm.com/m/syohinget.htm\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				$Melmagx .= "\n";
				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ２．┃ビンゴゲームオープンの予\告                          ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「 もうすぐ行われるツクル君のビンゴゲーム予\告だよっ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「  第 $BingoIDNXT 回 ツクル君のメールでビンゴは、\n";

				#２桁に調整する
				$TyusenF1 = substr($TyusenF1+100,1,2);
				#２桁に調整する
				$TyusenF2 = substr($TyusenF2+100,1,2);
				#２桁に調整する
				$TyusenF3 = substr($TyusenF3+100,1,2);

				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF1┃ $TyusenF1 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF2┃ $TyusenF2 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF3┃ $TyusenF3 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "    の番号は確実にオープンするらしいのらっ！」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   七福神「 そうじゃの・・・やってみようかのぉ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ツクル君「 第 $BingoIDNXT 回 ツクル君のメールでビンゴなのらー！ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ※ビンゴカードは、あなた自身がオリジナルで作成できます。\n";
				$Melmagx .= "   有利な展開に持ち込めば、必ず勝利できるでしょう・・・\n";
				$Melmagx .= "\n";

				#$Melmagx .= "   参加する → http://anetm.com/m/login.htm\n";
				#$Melmagx .= "   はじめて参加する → http://anetm.com/m/reg.htm\n";

				$Melmagx .= "   参加する → https://www.anetm.com/m/\n";
				$Melmagx .= "   はじめて参加する → https://www.anetm.com/m/\n";

				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ３．┃購読・解除の手続き方法                              ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "  「ツクル君のメールでビンゴ」メールマガジンの\n";
				$Melmagx .= "\n";
				$Melmagx .= "      購読の 解除 は、次のページから、ご自身でお願いします。\n";
				$Melmagx .= "      メールでの解除依頼は、原則として受け付けておりません。\n";
				$Melmagx .= "\n";

			#	$Melmagx .= "      http://anetm.com/m/bingomgz.htm\n";
			#	$Melmagx .= "      http://anetm.com/m/info.htm\n";


				$Melmagx .= "    ログインして頂くとマガジン購読・解除手続きが行えます。\n";
				$Melmagx .= "    → https://www.anetm.com/m/\n";


				$Melmagx .= "\n";
				$Melmagx .= "  最後までみてくれて、ありがとう。\n";
				$Melmagx .= "  それでは、また。\n";
				$Melmagx .= "\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .= "発行元：アイネットマコト\n";
				$Melmagx .= "発行責任者：鶴丸\n";
				$Melmagx .= "編集スタッフ：まこりんとツクル君ファミリー ＆七福神のみなさん\n";
				$Melmagx .= "お問い合わせ:(ＰＣからのアクセス) https://www.anetm.com/m/info.htm\n";
				$Melmagx .= "(スマフォ,タブレットから) https://www.anetm.com/m/m.php?SC=dsp_qa\n";
				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "\n";
				$Melmagx .= "姉妹サイト 七福神のメールでビンゴもよろしく！→  https://www.anetm.com/r/\n";
				$Melmagx .= "このメールは、アイネットマコトを利用して発行しています。\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .= "ツクル君の スピードくじで賞品獲得チャンス拡大！（からくじなしです）\n";
				$Melmagx .= "http://anetm.com/a/a.cgi/SC=K&u=URL&n=l&m=MLM\n";


				$Melmagx="$Melmagx";

				$Mailtitle="【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号";
				$PistrSINGQSTR2 = $Mailtitle;
				COV_SINGQSTR2();
				$Mailtitle=$PistrSINGQSTR2;

				$PistrSINGQSTR2 = $Melmagx;
				COV_SINGQSTR2();
				$Melmagx=$PistrSINGQSTR2;

				$Maxseq9=$year.$mon.$mday1;
				$Maxseq10='05:00:00';

				#$Maxseq9=$Trkymd;
				#$Maxseq10=$Trktim;
				$Mailfrom=$PCEMAIL_R140;
				$MgzID=$PCMGZID_05;

				#ＤＢ更新
				#メンバー基本情報
				require "$PCMOJPATH/DSP/CHK_MGZDMDATAINS.CGI";
				CHK_MGZDMDATAINS();

				$PistrMGZID=$MgzID;
				SQL_CHK_6910_MGZID();

				$sthu = $sth;
				if ($intRet eq 0){
				#ユーザー該当なし



			        	$Email = '';
			        	$Melmagnam = '';
			        	$Bigmsg = '';
			        	$Simei = '';
			        	$Url = 'http://';
				       	$Hksyuki = '';
				       	$Hkmon = '0';
				       	$Hktue = '0';
				       	$Hkweb = '0';
				       	$Hkthu = '0';
				       	$Hkfri = '0';
				       	$Hksat = '0';
				       	$Hksun = '0';

					$Mgzimg='';
					$Mgzset='';
				



				}else{
				#ユーザー該当あり


					$ref = $sthu->fetchrow_hashref();

			        	$Email = $ref->{'EMAIL'};
			        	$Melmagnam = $ref->{'MELMAGNAM'};
			        	$Bigmsg = $ref->{'BIGMSG'};
			        	$Simei = $ref->{'SIMEI'};
			        	$Url = $ref->{'URL'};
				       	$Hksyuki = $ref->{'HKSYUKI'};
				       	$Hkmon = $ref->{'HKMON'};
				       	$Hktue = $ref->{'HKTUE'};
				       	$Hkweb = $ref->{'HKWEB'};
				       	$Hkthu = $ref->{'HKTHU'};
				       	$Hkfri = $ref->{'HKFRI'};
				       	$Hksat = $ref->{'HKSAT'};
				       	$Hksun = $ref->{'HKSUN'};
				       	$Nkyymd = $ref->{'NKYYMD'};
				       	$Nkytim = $ref->{'NKYTIM'};



				}



				$Mfrom=$Email;

				#登録メールを配信します。（ただし、予約状態）（マガジンイメージを送信します）
				require "$PCMOJPATH/MAIL/MAIL_MGZDMTRK.CGI";
				MAIL_MGZDMTRK();



				$Melmagx = "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .="【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号\n";
				$Melmagx .= "ツクル君から 「ツクル君のメールでビンゴ！」のお知らせです。\n";

		#		$Melmagx .= "Home: http://anetm.com/m/  当選者は http://anetm.com/m/gprank.htm\n";

				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "当選者は https://www.anetm.com/m/m.php?SC=dsp_rgmhappyou\n";

				$Melmagx .= "\n";

				$rriphone=6;
				#乱数
				$rriphoneID = int(rand $rriphone);
				if ($rriphoneID eq 0 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "研究、仕事、ドライブ、探検など総合的な測定環境に対応した、レコーダー！\n";
					$Melmagx .= "(^^)> GPS Recorder X → http://www.anetm.com/gpsrecorder/info_jp.html \n";
				}elsif ($rriphoneID eq 1 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "音声や動物の鳴き声など、音をキーボードの鍵盤に変換！演奏を記録再生も！\n";
					$Melmagx .= "(^^)> Voice Music → http://www.anetm.com/vim/info_jp.html \n";
				}elsif ($rriphoneID eq 2 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "パズル感覚のリバーシ！ツクル君が喜べば、勝利は目前！世界ランキングバトル付\n";
					$Melmagx .= "(^^)> めくりっこ！ → http://www.anetm.com/mekurikko/info_jp.html \n";
				}elsif ($rriphoneID eq 3 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "ドライブレコーダー！地図との融合動画も作成可能！Dropbox転送機能付き\n";
					$Melmagx .= "(^^)> Drive Recorder X Super Edition → http://www.anetm.com/driverecorderx/ \n";
				}else{
					#$Melmagx .= "◆◆◆  専用レンタルサーバーをご利用なら、ここがお勧めです。   ◆◆◆\n";
					#$Melmagx .= "(^^)> 24時間 手取り足取り、安心サポート！→ http://www.anetm.com/ATLINK/ \n";
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "七福神のメールでビンゴ！（懸賞）アプリ版（スマフォ、タブレット対応）\n";
					$Melmagx .= "(^^)> Android！\n";
					$Melmagx .= "→ https://play.google.com/store/apps/details?id=com.anetm.www.sevenbingo \n";
					$Melmagx .= "(^^)> iPhone/iPad！\n";
					$Melmagx .= "→ http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8 \n";
				}



				$Melmagx .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
				#$Melmagx .= "ツクル君「 また、携帯がつながらないや・・・ 」\n";
				$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
				$Melmagx .= "\n";
				##$Melmagx .= "$BBBVtextcm1\n";

				$Melmagx .= "  ★┃七┃福┃神┃の┃メ┃ー┃ル┃で┃ビ┃ン┃ゴ┃！┃★賞品チャンスは\n";
				$Melmagx .= "  ━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛★あなたに！┐\n";
				$Melmagx .= "└─＞  https://www.anetm.com/r/ ご要望につき終日開催中！ 当たる！\n";
				$Melmagx .= " ●さらに！ラッキービンゴラインでそろえると、何かが起こる！！\n";
				###$Melmagx .= " ●リニューアルキャンペーンも加わって、お楽しみも倍増！\n";


				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  １．┃ビンゴゲームルール                                  ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "    縦、横、斜めのラインを揃えるビンゴゲームです。\n";
				$Melmagx .= "    見事、揃えることができれば、グローバルポイント（ＧＰ）を獲得できます。\n";
				$Melmagx .= "\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/role.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "    前回の抽選番号の一覧です。\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/bingonolist.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ★第 $KONBingoID 回 抽選番号一覧\n";
				$Melmagx .= "   $MFidnS\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				#$Melmagx .= "    前月の七福神のビンゴゲームによる賞品の当選者の一覧です。\n";
				#$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				#$Melmagx .= "    → http://anetm.com/m/syohinget.htm\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				$Melmagx .= "\n";
				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ２．┃ビンゴゲームオープンの予\告                          ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「 もうすぐ行われるツクル君のビンゴゲーム予\告だよっ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「  第 $BingoIDNXT 回 ツクル君のメールでビンゴは、\n";

				#２桁に調整する
				$TyusenF1 = substr($TyusenF1+100,1,2);
				#２桁に調整する
				$TyusenF2 = substr($TyusenF2+100,1,2);
				#２桁に調整する
				$TyusenF3 = substr($TyusenF3+100,1,2);

				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF1┃ $TyusenF1 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF2┃ $TyusenF2 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF3┃ $TyusenF3 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "    の番号は確実にオープンするらしいのらっ！」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   七福神「 そうじゃの・・・やってみようかのぉ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ツクル君「 第 $BingoIDNXT 回 ツクル君のメールでビンゴなのらー！ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ※ビンゴカードは、あなた自身がオリジナルで作成できます。\n";
				$Melmagx .= "   有利な展開に持ち込めば、必ず勝利できるでしょう・・・\n";
				$Melmagx .= "\n";
				$Melmagx .= "   参加する → https://www.anetm.com/m/login.htm\n";
				$Melmagx .= "   はじめて参加する → https://www.anetm.com/m/reg.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ３．┃購読・解除の手続き方法                              ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "  「ツクル君のメールでビンゴ」メールマガジンの\n";
				$Melmagx .= "\n";
				$Melmagx .= "      購読の 解除 は、次のページから、ご自身でお願いします。\n";
				$Melmagx .= "      メールでの解除依頼は、原則として受け付けておりません。\n";
				$Melmagx .= "\n";
				$Melmagx .= "      https://www.anetm.com/m/bingomgz.htm\n";
				$Melmagx .= "      https://www.anetm.com/r/info.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "  最後までみてくれて、ありがとう。\n";
				$Melmagx .= "  それでは、また。\n";
				$Melmagx .= "\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .= "発行元：アイネットマコト\n";
				$Melmagx .= "発行責任者：鶴丸\n";
				$Melmagx .= "編集スタッフ：まこりんとツクル君ファミリー ＆七福神のみなさん\n";
				$Melmagx .= "お問い合わせ:(ＰＣからのアクセス) https://www.anetm.com/m/info.htm\n";
				$Melmagx .= "(スマフォ,タブレットから) https://www.anetm.com/m/m.php?SC=dsp_qa\n";
				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "\n";
				$Melmagx .= "姉妹サイト 七福神のメールでビンゴ！もよろしく！→  https://www.anetm.com/r/\n";
				#$Melmagx .= "このメールは、アイネットマコトを利用して発行しています。\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

				$Melmagx="$Melmagx";

				$Mailtitle="【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号";

				#$Melmagx .="$Melmagx";

				$Mailbody = "$Melmagx\n";
				$Mailbody .= "このメールマガジンは、配信スタンド「melma! 」から配信されました。\n";
				$Mailbody .= "http://anetm.com/m/bingo.htm\n";
				#$Mailbody .= "$Melmagx\n";

				##$MEmail='post-113867-JjH1o6gglqOgw@mailreg.melma.com';
				##$MEmail='v0A0P0q2l0F3H7oUF011D2oh49577a@melma.com';
				$MEmail='F060A0K2A013i7DUP0P1S2Shc4a791365a2793@melma.com';  ##2010/04/08 変更
				MAIL_BATMAIL();






				$Melmagx = "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .="【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号\n";
				$Melmagx .= "ツクル君から 「ツクル君のメールでビンゴ！」のお知らせです。\n";

			#	$Melmagx .= "Home: http://anetm.com/m/  当選者は http://anetm.com/m/gprank.htm\n";

				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "当選者は https://www.anetm.com/m/m.php?SC=dsp_rgmhappyou\n";

				$Melmagx .= "\n";

				$rriphone=6;
				#乱数
				$rriphoneID = int(rand $rriphone);
				if ($rriphoneID eq 0 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "研究、仕事、ドライブ、探検など総合的な測定環境に対応した、レコーダー！\n";
					$Melmagx .= "(^^)> GPS Recorder X → http://www.anetm.com/gpsrecorderx/ \n";
				}elsif ($rriphoneID eq 1 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "音声や動物の鳴き声など、音をキーボードの鍵盤に変換！演奏を記録再生も！\n";
					$Melmagx .= "(^^)> Voice Music → http://www.anetm.com/vim/info_jp.html \n";
				}elsif ($rriphoneID eq 2 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "パズル感覚のリバーシ！ツクル君が喜べば、勝利は目前！世界ランキングバトル付\n";
					$Melmagx .= "(^^)> めくりっこ！ → http://www.anetm.com/mekurikko/info_jp.html \n";
				}elsif ($rriphoneID eq 3 ){
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "ドライブレコーダー！地図との融合動画も作成可能！Dropbox転送機能付き\n";
					$Melmagx .= "(^^)> Drive Recorder X Super Edition → http://www.anetm.com/driverecorderx/ \n";
				}else{
					#$Melmagx .= "◆◆◆  専用レンタルサーバーをご利用なら、ここがお勧めです。   ◆◆◆\n";
					#$Melmagx .= "(^^)> 24時間 手取り足取り、安心サポート！→ http://anetm.com/ATLINK/ \n";
					$Melmagx .= "◆◆◆ iPhone & iPad & iPod touch をご利用なら、これがオススメ！ ◆◆◆\n";
					$Melmagx .= "七福神のメールでビンゴ！（懸賞）アプリ版（スマフォ、タブレット対応）\n";
					$Melmagx .= "(^^)> Android！\n";
					$Melmagx .= "→ https://play.google.com/store/apps/details?id=com.anetm.www.sevenbingo \n";
					$Melmagx .= "(^^)> iPhone/iPad！\n";
					$Melmagx .= "→ http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8 \n";
				}


				$Melmagx .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
				#$Melmagx .= "ツクル君「 また、携帯がつながらないや・・・ 」\n";
				$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
				$Melmagx .= "\n";
				##$Melmagx .= "$BBBVtextcm1\n";

				$Melmagx .= "  ★┃七┃福┃神┃の┃メ┃ー┃ル┃で┃ビ┃ン┃ゴ┃！┃★賞品チャンスは\n";
				$Melmagx .= "  ━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛━┛★あなたに！┐\n";
				$Melmagx .= "└─＞  https://www.anetm.com/r/ ご要望につき終日開催中！ 当たる！\n";
				$Melmagx .= " ●さらに！ラッキービンゴラインでそろえると、何かが起こる！！\n";
				##$Melmagx .= " ●リニューアルキャンペーンも加わって、お楽しみも倍増！\n";


				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  １．┃ビンゴゲームルール                                  ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "    縦、横、斜めのラインを揃えるビンゴゲームです。\n";
				$Melmagx .= "    見事、揃えることができれば、グローバルポイント（ＧＰ）を獲得できます。\n";
				$Melmagx .= "\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/role.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "    前回の抽選番号の一覧です。\n";
				$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				$Melmagx .= "    → https://www.anetm.com/m/bingonolist.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ★第 $KONBingoID 回 抽選番号一覧\n";
				$Melmagx .= "   $MFidnS\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				#$Melmagx .= "    前月の七福神のビンゴゲームによる賞品の当選者の一覧です。\n";
				#$Melmagx .= "    詳しくはこちらをご覧ください。\n";
				#$Melmagx .= "    → http://anetm.com/m/syohinget.htm\n";
				#$Melmagx .= "\n";
				#$Melmagx .= "    賞品にご当選されました場合は、事務局からメールでも連絡差し上げました。\n";
				$Melmagx .= "\n";
				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ２．┃ビンゴゲームオープンの予\告                          ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「 もうすぐ行われるツクル君のビンゴゲーム予\告だよっ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "ツクル君「  第 $BingoIDNXT 回 ツクル君のメールでビンゴは、\n";

				#２桁に調整する
				$TyusenF1 = substr($TyusenF1+100,1,2);
				#２桁に調整する
				$TyusenF2 = substr($TyusenF2+100,1,2);
				#２桁に調整する
				$TyusenF3 = substr($TyusenF3+100,1,2);

				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF1┃ $TyusenF1 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF2┃ $TyusenF2 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "     ┏━┓\n";
				$Melmagx .= "     ┃$TyusenF3┃ $TyusenF3 番\n";
				$Melmagx .= "     ┗━┛\n";
				$Melmagx .= "    の番号は確実にオープンするらしいのらっ！」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   七福神「 そうじゃの・・・やってみようかのぉ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ツクル君「 第 $BingoIDNXT 回 ツクル君のメールでビンゴなのらー！ 」\n";
				$Melmagx .= "\n";
				$Melmagx .= "   ※ビンゴカードは、あなた自身がオリジナルで作成できます。\n";
				$Melmagx .= "   有利な展開に持ち込めば、必ず勝利できるでしょう・・・\n";
				$Melmagx .= "\n";

				$Melmagx .= "   参加する → https://www.anetm.com/m/login.htm\n";
				$Melmagx .= "   はじめて参加する → https://www.anetm.com/m/reg.htm\n";

				$Melmagx .= "\n";
				$Melmagx .= "  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n";
				$Melmagx .= "  ┃                                                            ┃\n";
				$Melmagx .= "  ┃  ３．┃購読・解除の手続き方法                              ┃\n";
				$Melmagx .= "  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n";
				$Melmagx .= "\n";
				$Melmagx .= "  「ツクル君のメールでビンゴ」メールマガジンの\n";
				$Melmagx .= "\n";
				$Melmagx .= "      購読の 解除 は、次のページから、ご自身でお願いします。\n";
				$Melmagx .= "      メールでの解除依頼は、原則として受け付けておりません。\n";
				$Melmagx .= "\n";
				$Melmagx .= "      https://www.anetm.com/m/bingomgz.htm\n";
				$Melmagx .= "      https://www.anetm.com/m/info.htm\n";
				$Melmagx .= "\n";
				$Melmagx .= "  最後までみてくれて、ありがとう。\n";
				$Melmagx .= "  それでは、また。\n";
				$Melmagx .= "\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
				$Melmagx .= "発行元：アイネットマコト\n";
				$Melmagx .= "発行責任者：鶴丸\n";
				$Melmagx .= "編集スタッフ：まこりんとツクル君ファミリー ＆七福神のみなさん\n";
				$Melmagx .= "お問い合わせ: https://www.anetm.com/m/info.htm\n";
				$Melmagx .= "Home: https://www.anetm.com/m/\n";
				$Melmagx .= "\n";
				$Melmagx .= "姉妹サイト 七福神のメールでビンゴ！もよろしく！→  https://www.anetm.com/m/\n";
				#$Melmagx .= "このメールは、アイネットマコトを利用して発行しています。\n";
				$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

				$Melmagx="$Melmagx";

				$Mailtitle="まぐまぐ版【予\告 第 $BingoIDNXT 回】ツクル君のメールでビンゴ！ $year/$mon/$mday($week) 号";

				$Mailbody = "$Melmagx\n";
				$Mailbody .= "このメールマガジンは、配信スタンド「まぐまぐ 」から配信されました。\n";
				$Mailbody .= "https://www.anetm.com/m/bingo.htm\n";
				#$Mailbody .= "$Melmagx\n";

				$MEmail=$PCEMAIL_S210;
#				MAIL_BATMAIL();






			}else{
			#ありえないエラー

				$InputErrMsg1 = "ビンゴのオーダーを追加できません。";
				DSP_INPUTERRMSG();

			}

		}else{
		#継続して行う
		
		}













##もう一度検索します
##退避した変数でカバーします




		#最大シーケンス番号を取得します。
	       	$BingoID = $KONBingoID;
	       	$Hcnt = $KONHcnt;
	       	$Maxhcnt = $KONMaxhcnt;
	       	$Fidn = $KONFidn;

	       	$Lcline1 = $KONLcline1;
	       	$Lcline2 = $KONLcline2;

##ラッキーライン増設ここから
	       	$Lcline3 = $KONLcline3;
	       	$Lcline4 = $KONLcline4;
##ラッキーライン増設ここまで

	       	$TyusenF1 = $KONTyusenF1;
	       	$TyusenF2 = $KONTyusenF2;
	       	$TyusenF3 = $KONTyusenF3;
	       	$TyusenF4 = $KONTyusenF4;
	       	$TyusenF5 = $KONTyusenF5;
	       	$TyusenF6 = $KONTyusenF6;
	       	$TyusenF7 = $KONTyusenF7;
	       	$TyusenF8 = $KONTyusenF8;
	       	$TyusenF9 = $KONTyusenF9;
	       	$TyusenF10 = $KONTyusenF10;
	       	$TyusenF11 = $KONTyusenF11;
	       	$TyusenF12 = $KONTyusenF12;
	       	$TyusenF13 = $KONTyusenF13;
	       	$TyusenF14 = $KONTyusenF14;
	       	$TyusenF15 = $KONTyusenF15;













		#ビンゴの案内メールを配信します。

		$MailtypeID = $PCEMAILTYPEID_110;

		$Msubject = "【VCON】ツクル君のメールでビンゴからのお知らせ";
		$Mfrom = $PCEMAIL_R140;


		$PistrBINGOID=$BingoID;
		SQL_CHK_3440_BINGOIDALLGROUPBINGOIDMEMBID();
		$sthm = $sth;

		#参加メンバー数
		$SankamembCnt=0;

		$XZHcnt=$Hcnt;

		while($ref = $sthm->fetchrow_hashref()) {

		#メンバーでグループ化されている

		       	$MembID = $ref->{'MEMBID'};


			## 20140107add
			$Dvtkn = '';
			$Dvtkntype = '';
			$Dvtknmsg = 'ツクル君のメールでビンゴ！からのお知らせです。';
			if ($Hcnt eq 8 ){ 
				#$Dvtknmsg = 'ツクル君のメールでビンゴ！から抽選開始のお知らせです。';
				$Dvtknmsg = '抽選開始のお知らせです。';
			} 
			if ($Hcnt eq 12){ 
				#$Dvtknmsg = 'ツクル君のメールでビンゴ！から抽選状況のお知らせです。';
				$Dvtknmsg = '抽選状況のお知らせです。';
			} 
			if ($Hcnt >= 15){ 
				#$Dvtknmsg = 'ツクル君のメールでビンゴ！から抽選結果のお知らせです。';
				$Dvtknmsg = '抽選結果のお知らせです。';
			} 
			## 20140107add

			#まずは、メンバーの基本情報を取得します。

			$PistrMEMBID = $MembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBID();
			if ($intRet eq 0){
			#該当しない場合は、スキップします。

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


			}else{

				$ref = $sth->fetchrow_hashref();
				#最大シーケンス番号を取得します。
			       	$Gp = $ref->{'GP'};
			       	$Hname = $ref->{'HNAME'};
			       	$Email = $ref->{'EMAIL'};

			#携帯からの場合の情報
			       	$Imode = $ref->{'IMODE'};

			## 20140107add
			#       	$Dvtkn = $ref->{'DVTKN'};
			#       	$Dvtkntype = $ref->{'DVTKNTYPE'};
			## 20140107add

			## 20140107add
				##アプリごとに違います
				##メールでビンゴは、8

			       	$Dvtkn = '';
				$Dvtkntype = '';

				$PistrMEMBID = $MembID;		  
				#メンバーＩＤのチェック
				SQL_CHK_7037_MEMBID();
				if ($intRet eq 0){
				}else{
					$ref = $sth->fetchrow_hashref();
			       		$Dvtkn = $ref->{'DVTKN'};
				       	$Dvtkntype = $ref->{'DVTKNTYPE'};
				}

			## 20140107add



				#さらに、このメンバーIDで、再度抽出します。
				$PistrBINGOID=$BingoID;
				$PistrMEMBID = $MembID;		  
				SQL_CHK_3430_BINGOIDMEMBID();
				if ($intRet eq 0){


					#最大シーケンス番号を取得します。
				       	$Bingo1 = 0;
				       	$Bingo2 = 0;
				       	$Bingo3 = 0;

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

				}else{
					$ref = $sth->fetchrow_hashref();
				       	$Bingo1 = $ref->{'BINGO1'};
				       	$Bingo2 = $ref->{'BINGO2'};
				       	$Bingo3 = $ref->{'BINGO3'};

				}

				#さらに、このメンバーIDで、再度抽出します。
				$PistrBINGOID=$BingoID;
				$PistrMEMBID = $MembID;		  
				SQL_CHK_3440_BINGOIDMEMBID();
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

				}else{

					#獲得GPの合計値
					$Getgpsum = 0;
					$Gpmsg = 0;
					$Getgp=0;
					$Ksanmsg='';


					#さらに通知メールの作成をし、配信します。

					$Fidhx01='  ';
					$Fidhx02='  ';
					$Fidhx03='  ';
					$Fidhx04='  ';
					$Fidhx05='  ';
					$Fidhx06='  ';
					$Fidhx07='  ';
					$Fidhx08='  ';
					$Fidhx09='  ';
					$Fidhx10='  ';
					$Fidhx11='  ';
					$Fidhx12='  ';
					$Fidhx13='  ';
					$Fidhx14='  ';
					$Fidhx15='  ';
					$Fidhx16='  ';
					$Fidhx17='  ';
					$Fidhx18='  ';
					$Fidhx19='  ';
					$Fidhx20='  ';
					$Fidhx21='  ';
					$Fidhx22='  ';
					$Fidhx23='  ';
					$Fidhx24='  ';
					$Fidhx25='  ';



					$Fidhxopen01='  ';
					$Fidhxopen02='  ';
					$Fidhxopen03='  ';
					$Fidhxopen04='  ';
					$Fidhxopen05='  ';
					$Fidhxopen06='  ';
					$Fidhxopen07='  ';
					$Fidhxopen08='  ';
					$Fidhxopen09='  ';
					$Fidhxopen10='  ';
					$Fidhxopen11='  ';
					$Fidhxopen12='  ';
					$Fidhxopen13='  ';
					$Fidhxopen14='  ';
					$Fidhxopen15='  ';
					$Fidhxopen16='  ';
					$Fidhxopen17='  ';
					$Fidhxopen18='  ';
					$Fidhxopen19='  ';
					$Fidhxopen20='  ';
					$Fidhxopen21='  ';
					$Fidhxopen22='  ';
					$Fidhxopen23='  ';
					$Fidhxopen24='  ';
					$Fidhxopen25='  ';


					$Fidhxlc01='  ';
					$Fidhxlc02='  ';
					$Fidhxlc03='  ';
					$Fidhxlc04='  ';
					$Fidhxlc05='  ';
					$Fidhxlc06='  ';
					$Fidhxlc07='  ';
					$Fidhxlc08='  ';
					$Fidhxlc09='  ';
					$Fidhxlc10='  ';
					$Fidhxlc11='  ';
					$Fidhxlc12='  ';
					$Fidhxlc13='  ';
					$Fidhxlc14='  ';
					$Fidhxlc15='  ';
					$Fidhxlc16='  ';
					$Fidhxlc17='  ';
					$Fidhxlc18='  ';
					$Fidhxlc19='  ';
					$Fidhxlc20='  ';
					$Fidhxlc21='  ';
					$Fidhxlc22='  ';
					$Fidhxlc23='  ';
					$Fidhxlc24='  ';
					$Fidhxlc25='  ';

					$Bingonolc01=0;
					$Bingonolc02=0;
					$Bingonolc03=0;
					$Bingonolc04=0;
					$Bingonolc05=0;
					$Bingonolc06=0;
					$Bingonolc07=0;
					$Bingonolc08=0;
					$Bingonolc09=0;
					$Bingonolc10=0;
					$Bingonolc11=0;
					$Bingonolc12=0;

					#全１２ライン
					$Bingolinenam='■';
##ラッキーライン増設ここから
					if ($Lcline1 eq 1 or $Lcline2 eq 1 or $Lcline3 eq 1 or $Lcline4 eq 1){
					#ビンゴ！
						$Bingonolc01=1;
						$Fidhxlc01=$Bingolinenam;
						$Fidhxlc02=$Bingolinenam;
						$Fidhxlc03=$Bingolinenam;
						$Fidhxlc04=$Bingolinenam;
						$Fidhxlc05=$Bingolinenam;
					}
					if ($Lcline1 eq 2 or $Lcline2 eq 2 or $Lcline3 eq 2 or $Lcline4 eq 2){
					#ビンゴ！
						$Bingonolc02=1;
						$Fidhxlc06=$Bingolinenam;
						$Fidhxlc07=$Bingolinenam;
						$Fidhxlc08=$Bingolinenam;
						$Fidhxlc09=$Bingolinenam;
						$Fidhxlc10=$Bingolinenam;
					}
					if ($Lcline1 eq 3 or $Lcline2 eq 3 or $Lcline3 eq 3 or $Lcline4 eq 3){
					#ビンゴ！
						$Bingonolc03=1;
						$Fidhxlc11=$Bingolinenam;
						$Fidhxlc12=$Bingolinenam;
						$Fidhxlc13=$Bingolinenam;
						$Fidhxlc14=$Bingolinenam;
						$Fidhxlc15=$Bingolinenam;
					}
					if ($Lcline1 eq 4 or $Lcline2 eq 4 or $Lcline3 eq 4 or $Lcline4 eq 4){
					#ビンゴ！
						$Bingonolc04=1;
						$Fidhxlc16=$Bingolinenam;
						$Fidhxlc17=$Bingolinenam;
						$Fidhxlc18=$Bingolinenam;
						$Fidhxlc19=$Bingolinenam;
						$Fidhxlc20=$Bingolinenam;
					}
					if ($Lcline1 eq 5 or $Lcline2 eq 5 or $Lcline3 eq 5 or $Lcline4 eq 5){
					#ビンゴ！
						$Bingonolc05=1;
						$Fidhxlc21=$Bingolinenam;
						$Fidhxlc22=$Bingolinenam;
						$Fidhxlc23=$Bingolinenam;
						$Fidhxlc24=$Bingolinenam;
						$Fidhxlc25=$Bingolinenam;
					}
					if ($Lcline1 eq 6 or $Lcline2 eq 6 or $Lcline3 eq 6 or $Lcline4 eq 6){
					#ビンゴ！
						$Bingonolc06=1;
						$Fidhxlc01=$Bingolinenam;
						$Fidhxlc06=$Bingolinenam;
						$Fidhxlc11=$Bingolinenam;
						$Fidhxlc16=$Bingolinenam;
						$Fidhxlc21=$Bingolinenam;
					}
					if ($Lcline1 eq 7 or $Lcline2 eq 7 or $Lcline3 eq 7 or $Lcline4 eq 7){
					#ビンゴ！
						$Bingonolc07=1;
						$Fidhxlc02=$Bingolinenam;
						$Fidhxlc07=$Bingolinenam;
						$Fidhxlc12=$Bingolinenam;
						$Fidhxlc17=$Bingolinenam;
						$Fidhxlc22=$Bingolinenam;
					}
					if ($Lcline1 eq 8 or $Lcline2 eq 8 or $Lcline3 eq 8 or $Lcline4 eq 8){
					#ビンゴ！
						$Bingonolc08=1;
						$Fidhxlc03=$Bingolinenam;
						$Fidhxlc08=$Bingolinenam;
						$Fidhxlc13=$Bingolinenam;
						$Fidhxlc18=$Bingolinenam;
						$Fidhxlc23=$Bingolinenam;
					}
					if ($Lcline1 eq 9 or $Lcline2 eq 9 or $Lcline3 eq 9 or $Lcline4 eq 9){
					#ビンゴ！
						$Bingonolc09=1;
						$Fidhxlc04=$Bingolinenam;
						$Fidhxlc09=$Bingolinenam;
						$Fidhxlc14=$Bingolinenam;
						$Fidhxlc19=$Bingolinenam;
						$Fidhxlc24=$Bingolinenam;
					}
					if ($Lcline1 eq 10 or $Lcline2 eq 10 or $Lcline3 eq 10 or $Lcline4 eq 10){
					#ビンゴ！
						$Bingonolc10=1;
						$Fidhxlc05=$Bingolinenam;
						$Fidhxlc10=$Bingolinenam;
						$Fidhxlc15=$Bingolinenam;
						$Fidhxlc20=$Bingolinenam;
						$Fidhxlc25=$Bingolinenam;
					}
					if ($Lcline1 eq 11 or $Lcline2 eq 11 or $Lcline3 eq 11 or $Lcline4 eq 11){
					#ビンゴ！
						$Bingonolc11=1;
						$Fidhxlc01=$Bingolinenam;
						$Fidhxlc07=$Bingolinenam;
						$Fidhxlc13=$Bingolinenam;
						$Fidhxlc19=$Bingolinenam;
						$Fidhxlc25=$Bingolinenam;
					}
					if ($Lcline1 eq 12 or $Lcline2 eq 12 or $Lcline3 eq 12 or $Lcline4 eq 12){
					#ビンゴ！
						$Bingonolc12=1;
						$Fidhxlc21=$Bingolinenam;
						$Fidhxlc17=$Bingolinenam;
						$Fidhxlc13=$Bingolinenam;
						$Fidhxlc09=$Bingolinenam;
						$Fidhxlc05=$Bingolinenam;
					}

##ラッキーライン増設ここまで

					
					#ここからは、同じメンバーのみでループ
					##$rmemb=0;
					$sthz = $sth;
					while($ref = $sthz->fetchrow_hashref()) {

					       	$FID = $ref->{'FID'};
					       	$Fidn = $ref->{'FIDN'};
					       	$Fidh = $ref->{'FIDH'};
					       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

						#２桁に調整する
						$Fidn = substr($Fidn+100,1,2);


						if ($Fidh eq 0){
						#クローズ
							$Fidnx='  '; 
							$Fidnopenx='  '; 
						}else{
						#オープン
							$Fidnx=$Fidn; 
							$Fidnopenx='■'; 
						}

						#ビンゴカードのオープン状況を作成します。
						if ($FID eq 1){
							$Fidn01=$Fidn;
							$Fidh01=$Fidh;
							$Fidnx01=$Fidnx;
							$Fidnxopen01=$Fidnopenx;
						}elsif ($FID eq 2){
							$Fidn02=$Fidn;
							$Fidh02=$Fidh;
							$Fidnx02=$Fidnx;
							$Fidnxopen02=$Fidnopenx;
						}elsif ($FID eq 3){
							$Fidn03=$Fidn;
							$Fidh03=$Fidh;
							$Fidnx03=$Fidnx;
							$Fidnxopen03=$Fidnopenx;
						}elsif ($FID eq 4){
							$Fidn04=$Fidn;
							$Fidh04=$Fidh;
							$Fidnx04=$Fidnx;
							$Fidnxopen04=$Fidnopenx;
						}elsif ($FID eq 5){
							$Fidn05=$Fidn;
							$Fidh05=$Fidh;
							$Fidnx05=$Fidnx;
							$Fidnxopen05=$Fidnopenx;
						}elsif ($FID eq 6){
							$Fidn06=$Fidn;
							$Fidh06=$Fidh;
							$Fidnx06=$Fidnx;
							$Fidnxopen06=$Fidnopenx;
						}elsif ($FID eq 7){
							$Fidn07=$Fidn;
							$Fidh07=$Fidh;
							$Fidnx07=$Fidnx;
							$Fidnxopen07=$Fidnopenx;
						}elsif ($FID eq 8){
							$Fidn08=$Fidn;
							$Fidh08=$Fidh;
							$Fidnx08=$Fidnx;
							$Fidnxopen08=$Fidnopenx;
						}elsif ($FID eq 9){
							$Fidn09=$Fidn;
							$Fidh09=$Fidh;
							$Fidnx09=$Fidnx;
							$Fidnxopen09=$Fidnopenx;
						}elsif ($FID eq 10){
							$Fidn10=$Fidn;
							$Fidh10=$Fidh;
							$Fidnx10=$Fidnx;
							$Fidnxopen10=$Fidnopenx;
						}elsif ($FID eq 11){
							$Fidn11=$Fidn;
							$Fidh11=$Fidh;
							$Fidnx11=$Fidnx;
							$Fidnxopen11=$Fidnopenx;
						}elsif ($FID eq 12){
							$Fidn12=$Fidn;
							$Fidh12=$Fidh;
							$Fidnx12=$Fidnx;
							$Fidnxopen12=$Fidnopenx;
						}elsif ($FID eq 13){
							$Fidn13=$Fidn;
							$Fidh13=$Fidh;
							$Fidnx13=$Fidnx;
							$Fidnxopen13=$Fidnopenx;
						}elsif ($FID eq 14){
							$Fidn14=$Fidn;
							$Fidh14=$Fidh;
							$Fidnx14=$Fidnx;
							$Fidnxopen14=$Fidnopenx;
						}elsif ($FID eq 15){
							$Fidn15=$Fidn;
							$Fidh15=$Fidh;
							$Fidnx15=$Fidnx;
							$Fidnxopen15=$Fidnopenx;
						}elsif ($FID eq 16){
							$Fidn16=$Fidn;
							$Fidh16=$Fidh;
							$Fidnx16=$Fidnx;
							$Fidnxopen16=$Fidnopenx;
						}elsif ($FID eq 17){
							$Fidn17=$Fidn;
							$Fidh17=$Fidh;
							$Fidnx17=$Fidnx;
							$Fidnxopen17=$Fidnopenx;
						}elsif ($FID eq 18){
							$Fidn18=$Fidn;
							$Fidh18=$Fidh;
							$Fidnx18=$Fidnx;
							$Fidnxopen18=$Fidnopenx;
						}elsif ($FID eq 19){
							$Fidn19=$Fidn;
							$Fidh19=$Fidh;
							$Fidnx19=$Fidnx;
							$Fidnxopen19=$Fidnopenx;
						}elsif ($FID eq 20){
							$Fidn20=$Fidn;
							$Fidh20=$Fidh;
							$Fidnx20=$Fidnx;
							$Fidnxopen20=$Fidnopenx;
						}elsif ($FID eq 21){
							$Fidn21=$Fidn;
							$Fidh21=$Fidh;
							$Fidnx21=$Fidnx;
							$Fidnxopen21=$Fidnopenx;
						}elsif ($FID eq 22){
							$Fidn22=$Fidn;
							$Fidh22=$Fidh;
							$Fidnx22=$Fidnx;
							$Fidnxopen22=$Fidnopenx;
						}elsif ($FID eq 23){
							$Fidn23=$Fidn;
							$Fidh23=$Fidh;
							$Fidnx23=$Fidnx;
							$Fidnxopen23=$Fidnopenx;
						}elsif ($FID eq 24){
							$Fidn24=$Fidn;
							$Fidh24=$Fidh;
							$Fidnx24=$Fidnx;
							$Fidnxopen24=$Fidnopenx;
						}elsif ($FID eq 25){
							$Fidn25=$Fidn;
							$Fidh25=$Fidh;
							$Fidnx25=$Fidnx;
							$Fidnxopen25=$Fidnopenx;
						}
					}

					#ビンゴ調査変数初期化
					$Bingosulc=0;
					$Bingosu=0;
					$Bingono01=0;
					$Bingono02=0;
					$Bingono03=0;
					$Bingono04=0;
					$Bingono05=0;
					$Bingono06=0;
					$Bingono07=0;
					$Bingono08=0;
					$Bingono09=0;
					$Bingono10=0;
					$Bingono11=0;
					$Bingono12=0;

					$Lcline1get=0;
					$Lcline2get=0;

##ラッキーライン増設ここから
					$Lcline3get=0;
					$Lcline4get=0;
##ラッキーライン増設ここまで


					#ビンゴ条件を作成して、ビンゴ数を更新します。
					#全１２ライン
					$Bingolinenam='■';
					if ($Fidh01 eq 1 and $Fidh02 eq 1 and $Fidh03 eq 1 and $Fidh04 eq 1 and $Fidh05 eq 1){
					#ビンゴ！
						$Bingono01=1;
						$Bingosu++;
						$Fidhx01=$Bingolinenam;
						$Fidhx02=$Bingolinenam;
						$Fidhx03=$Bingolinenam;
						$Fidhx04=$Bingolinenam;
						$Fidhx05=$Bingolinenam;
					}
					if ($Fidh06 eq 1 and $Fidh07 eq 1 and $Fidh08 eq 1 and $Fidh09 eq 1 and $Fidh10 eq 1){
					#ビンゴ！
						$Bingono02=1;
						$Bingosu++;
						$Fidhx06=$Bingolinenam;
						$Fidhx07=$Bingolinenam;
						$Fidhx08=$Bingolinenam;
						$Fidhx09=$Bingolinenam;
						$Fidhx10=$Bingolinenam;
					}
					if ($Fidh11 eq 1 and $Fidh12 eq 1 and $Fidh13 eq 1 and $Fidh14 eq 1 and $Fidh15 eq 1){
					#ビンゴ！
						$Bingono03=1;
						$Bingosu++;
						$Fidhx11=$Bingolinenam;
						$Fidhx12=$Bingolinenam;
						$Fidhx13=$Bingolinenam;
						$Fidhx14=$Bingolinenam;
						$Fidhx15=$Bingolinenam;
					}
					if ($Fidh16 eq 1 and $Fidh17 eq 1 and $Fidh18 eq 1 and $Fidh19 eq 1 and $Fidh20 eq 1){
					#ビンゴ！
						$Bingono04=1;
						$Bingosu++;
						$Fidhx16=$Bingolinenam;
						$Fidhx17=$Bingolinenam;
						$Fidhx18=$Bingolinenam;
						$Fidhx19=$Bingolinenam;
						$Fidhx20=$Bingolinenam;
					}
					if ($Fidh21 eq 1 and $Fidh22 eq 1 and $Fidh23 eq 1 and $Fidh24 eq 1 and $Fidh25 eq 1){
					#ビンゴ！
						$Bingono05=1;
						$Bingosu++;
						$Fidhx21=$Bingolinenam;
						$Fidhx22=$Bingolinenam;
						$Fidhx23=$Bingolinenam;
						$Fidhx24=$Bingolinenam;
						$Fidhx25=$Bingolinenam;
					}
					if ($Fidh01 eq 1 and $Fidh06 eq 1 and $Fidh11 eq 1 and $Fidh16 eq 1 and $Fidh21 eq 1){
					#ビンゴ！
						$Bingono06=1;
						$Bingosu++;
						$Fidhx01=$Bingolinenam;
						$Fidhx06=$Bingolinenam;
						$Fidhx11=$Bingolinenam;
						$Fidhx16=$Bingolinenam;
						$Fidhx21=$Bingolinenam;
					}
					if ($Fidh02 eq 1 and $Fidh07 eq 1 and $Fidh12 eq 1 and $Fidh17 eq 1 and $Fidh22 eq 1){
					#ビンゴ！
						$Bingono07=1;
						$Bingosu++;
						$Fidhx02=$Bingolinenam;
						$Fidhx07=$Bingolinenam;
						$Fidhx12=$Bingolinenam;
						$Fidhx17=$Bingolinenam;
						$Fidhx22=$Bingolinenam;
					}
					if ($Fidh03 eq 1 and $Fidh08 eq 1 and $Fidh13 eq 1 and $Fidh18 eq 1 and $Fidh23 eq 1){
					#ビンゴ！
						$Bingono08=1;
						$Bingosu++;
						$Fidhx03=$Bingolinenam;
						$Fidhx08=$Bingolinenam;
						$Fidhx13=$Bingolinenam;
						$Fidhx18=$Bingolinenam;
						$Fidhx23=$Bingolinenam;
					}
					if ($Fidh04 eq 1 and $Fidh09 eq 1 and $Fidh14 eq 1 and $Fidh19 eq 1 and $Fidh24 eq 1){
					#ビンゴ！
						$Bingono09=1;
						$Bingosu++;
						$Fidhx04=$Bingolinenam;
						$Fidhx09=$Bingolinenam;
						$Fidhx14=$Bingolinenam;
						$Fidhx19=$Bingolinenam;
						$Fidhx24=$Bingolinenam;
					}
					if ($Fidh05 eq 1 and $Fidh10 eq 1 and $Fidh15 eq 1 and $Fidh20 eq 1 and $Fidh25 eq 1){
					#ビンゴ！
						$Bingono10=1;
						$Bingosu++;
						$Fidhx05=$Bingolinenam;
						$Fidhx10=$Bingolinenam;
						$Fidhx15=$Bingolinenam;
						$Fidhx20=$Bingolinenam;
						$Fidhx25=$Bingolinenam;
					}
					if ($Fidh01 eq 1 and $Fidh07 eq 1 and $Fidh13 eq 1 and $Fidh19 eq 1 and $Fidh25 eq 1){
					#ビンゴ！
						$Bingono11=1;
						$Bingosu++;
						$Fidhx01=$Bingolinenam;
						$Fidhx07=$Bingolinenam;
						$Fidhx13=$Bingolinenam;
						$Fidhx19=$Bingolinenam;
						$Fidhx25=$Bingolinenam;
					}
					if ($Fidh21 eq 1 and $Fidh17 eq 1 and $Fidh13 eq 1 and $Fidh09 eq 1 and $Fidh05 eq 1){
					#ビンゴ！
						$Bingono12=1;
						$Bingosu++;
						$Fidhx21=$Bingolinenam;
						$Fidhx17=$Bingolinenam;
						$Fidhx13=$Bingolinenam;
						$Fidhx09=$Bingolinenam;
						$Fidhx05=$Bingolinenam;
					}

					#全１２ライン
##ラッキーライン増設ここから
					#全１２ライン
					if ($Bingono01 eq 1 and $Bingonolc01 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono02 eq 1 and $Bingonolc02 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono03 eq 1 and $Bingonolc03 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono04 eq 1 and $Bingonolc04 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono05 eq 1 and $Bingonolc05 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono06 eq 1 and $Bingonolc06 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono07 eq 1 and $Bingonolc07 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono08 eq 1 and $Bingonolc08 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono09 eq 1 and $Bingonolc09 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono10 eq 1 and $Bingonolc10 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono11 eq 1 and $Bingonolc11 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}
					if ($Bingono12 eq 1 and $Bingonolc12 eq 1){
					#ビンゴ！
						$Bingosulc++;
						if ($Bingosulc eq 1){
							$Lcline1get=$Lcline1;
						}elsif ($Bingosulc eq 2){
							$Lcline2get=$Lcline2;
						}elsif ($Bingosulc eq 3){
							$Lcline3get=$Lcline3;
						}elsif ($Bingosulc eq 4){
							$Lcline4get=$Lcline4;
						}
					}

##ラッキーライン増設ここまで




					$PistrBINGOID = $BingoID;
					$PistrMEMBID = $MembID;
					SQL_UPD_3430_BINGOIDBINGOSU();


					$PistrBINGOID = $BingoID;
					$PistrMEMBID = $MembID;
					SQL_UPD_3430_BINGOIDLCLINE1LCLINE2();



				#	#デフォルト値の設定を変更
				#	$Gp=$Gp+$Getgp;
				#	SQL_UPD_6010_MEMBGP();

				#	$Getgpf=0+$Getgp;

				#	#ＧＰログ
				#	SQL_INS_6050_GETGP();

				#	if ($Getgp > 0){
				#		$Gpmsg=" $Getgp GP獲得。\n";
				#	}else{
				#		$Gpmsg=" $Getgp GP失った。\n";
				#	}



				##20130313 add 
				$Dvtknmsgfinish='';
				##20130313 add 



	##抽選メールは、４回目、８回目、１２回目の合計３回配信する。（毎日できる）
	############### 14:00 17:00 21:00  22:00～13:00 までがビンゴカードを購入できる時間帯


					if ($Hcnt eq 8 or $Hcnt eq 12 or $Hcnt >= 15){ 


						if ($Hcnt eq 8 ){ 
							$Bingo1=$Bingosu;
							$PistrBINGOID = $BingoID;
							$PistrMEMBID = $MembID;
							SQL_UPD_3430_BINGOIDBINGO1();
						}
						if ($Hcnt eq 12){ 
							$Bingo2=$Bingosu;
							$PistrBINGOID = $BingoID;
							$PistrMEMBID = $MembID;
							SQL_UPD_3430_BINGOIDBINGO2();
						}
						if ($Hcnt eq 15){ 
							$Bingo3=$Bingosu;
							$PistrBINGOID = $BingoID;
							$PistrMEMBID = $MembID;
							SQL_UPD_3430_BINGOIDBINGO3();
						}

						if ($Bingo1 > 0){
							$Bingosu1nam = "$Bingo1 ビンゴ！";
						}else{
							$Bingosu1nam = "ノー";
						}

						if ($Bingo2 > 0){
							$Bingosu2nam = "$Bingo2 ビンゴ！";
						}else{
							$Bingosu2nam = "ノー";
						}

						if ($Bingo3 > 0){
							$Bingosu3nam = "$Bingo3 ビンゴ！";
						}else{
							$Bingosu3nam = "ノー";
						}

						$Bingokiseki = '';
						if ($Hcnt >= 15 ){ 
							$Bingokiseki .= "$Bingosu1nam → $Bingosu2nam → $Bingosu3nam \n";
						}elsif ($Hcnt >= 12 ){ 
							$Bingokiseki .= "$Bingosu1nam → $Bingosu2nam → ？\n";
						}elsif ($Hcnt >= 8 ){ 
							$Bingokiseki .= "$Bingosu1nam → ？ → ？\n";
						}else{
							$Bingokiseki .= "？ → ？ → ？\n";
						}



						#$Vtextcm1=$Vtext;
						#$Vtextcm2=$Vtext2;

						$DSP_CMRNDOMMZ_AdcontID='';
						$DSP_ADPCMRNDOMMZ_AdcontID='';


						#ヘッダ広告
						$Vtext='';
						#フッタ広告
						$Vtext2='';

##2014.02.26
$Spdurl1='';
$Spdurl2='';
##2014.02.26

						if ($MembID eq '000000000M'){
						}elsif ($Imode eq $PCKANKYO_10){
						#携帯
						}else{
							##スピードくじ
							$Dsp_Cmrondom2_Basyo=4;
							#広告をランダムにゲット
							DSP_CMRNDOM();
						}

##2014.02.26
$Spdurl1=$Cmrndomspdurl1;
$Spdurl2='';
##2014.02.26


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


						$Getgpsum=$Getgpf;

						$Mailtitle=$Msubject;

						$Mailfrom=$Mfrom;

						##戻り先
						$Retmail=$PCEMAIL_S400;
						$Errmail=$PCEMAIL_S400;

	#$Email='makorin@anetm.com';

						$MEmail=$Email;


						$PistrTAGSTR = $Email;
						COV_TAGSTR();
						$TMEmail=$PistrTAGSTR;

						$PistrTAGSTR = $Hname;
						COV_TAGSTR();
						$TMHname=$PistrTAGSTR;
						

						$SankamembCnt++;

		#乱数
		$RndoderID= int(rand $HITOROGOTOsthkeisairr);
		$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

		#乱数
		$RndoderID= int(rand $HITOROGOTOsthkeisairr);
		$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];



						if ($Imode eq $PCKANKYO_10){
						#携帯


							$Mailbody ='';

							$Mailbody .= "\n";
							$Mailbody .= "第 $BingoID 回 \nツクル君のメールでビンゴ！\n";
							#$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
							#$Mailbody .= "$BBBVtextcm1\n";
							#$Mailbody .= "\n";
							$Mailbody .= "$Hname 様\n";
							#$Mailbody .= "こんにちは！ ご参加、ありがとう！\n";
							#$Mailbody .= "第 $BingoID 回「ツクル君のメールでビンゴ」ご参加、ありがとうございます。\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "さて、ツクル君から 「抽選結果」のお知らせです。\n";

							#$Mailbody .= "★今回までの抽選番号\n";
							#$Mailbody .= "$MFidnS\n";
							#$Mailbody .= "★ビンゴ数\n";
							#$Mailbody .= "$Bingosu\n";
							#$Mailbody .= "★ラッキーライン数\n";
							#$Mailbody .= "$Bingosulc\n";


							$Mailbody .= "\n";
							#$Mailbody .= "★抽選数\n";
							#$Mailbody .= " $Hcnt 回抽選\n";
							$Maxhcntmm =  $Maxhcnt-$Hcnt;
							if ($Maxhcntmm >0){
								$Mailbody .= "あと $Maxhcntmm 回抽選\n";
							}else{
								$Mailbody .= "抽選終了\n";

							}
##ラッキーライン増設ここから
							if ($Bingosulc eq 1){
								$Bingosulcbai = 5;
							}elsif ($Bingosulc eq 2){
								$Bingosulcbai = 10;
							}elsif ($Bingosulc eq 3){
								$Bingosulcbai = 20;
							}elsif ($Bingosulc eq 4){
								$Bingosulcbai = 40;
							}else{
								$Bingosulcbai = 1;
							}
##ラッキーライン増設ここまで

							$Mailbody .= " \n";
							#$Mailbody .= "★ビンゴオッズ\n";
							$Bingosubai=0;
							if ($Bingosu > 0){
								if ($Bingosu eq 1){
									$Bingosubai = 10;
								}elsif ($Bingosu eq 2){
									$Bingosubai = 50;
								}elsif ($Bingosu eq 3){
									$Bingosubai = 300;
								}elsif ($Bingosu eq 4){
									$Bingosubai = 1000;
								}else{
									$Bingosubai = 1;
								}
								#$Mailbody .= "$Bingosubai 倍チャンス\n";
							}else{
								#$Mailbody .= "ノービンゴです。\n";
							}

							$Bingosuallbai = $Bingosubai * $Bingosulcbai;

							if ($Bingosulc >0){
								#$Mailbody .= "さらに！ラッキーラインにより倍率が $Bingosulcbai 倍アップ！\n";
								#$Mailbody .= "トータルで $Bingosuallbai 倍チャンス\n";
							}


							if ($Fidnxopen01 eq '■'){$Fidn01 = '■';}
							if ($Fidnxopen02 eq '■'){$Fidn02 = '■';}
							if ($Fidnxopen03 eq '■'){$Fidn03 = '■';}
							if ($Fidnxopen04 eq '■'){$Fidn04 = '■';}
							if ($Fidnxopen05 eq '■'){$Fidn05 = '■';}
							if ($Fidnxopen06 eq '■'){$Fidn06 = '■';}
							if ($Fidnxopen07 eq '■'){$Fidn07 = '■';}
							if ($Fidnxopen08 eq '■'){$Fidn08 = '■';}
							if ($Fidnxopen09 eq '■'){$Fidn09 = '■';}
							if ($Fidnxopen10 eq '■'){$Fidn10 = '■';}
							if ($Fidnxopen11 eq '■'){$Fidn11 = '■';}
							if ($Fidnxopen12 eq '■'){$Fidn12 = '■';}
							if ($Fidnxopen13 eq '■'){$Fidn13 = '■';}
							if ($Fidnxopen14 eq '■'){$Fidn14 = '■';}
							if ($Fidnxopen15 eq '■'){$Fidn15 = '■';}
							if ($Fidnxopen16 eq '■'){$Fidn16 = '■';}
							if ($Fidnxopen17 eq '■'){$Fidn17 = '■';}
							if ($Fidnxopen18 eq '■'){$Fidn18 = '■';}
							if ($Fidnxopen19 eq '■'){$Fidn19 = '■';}
							if ($Fidnxopen20 eq '■'){$Fidn20 = '■';}
							if ($Fidnxopen21 eq '■'){$Fidn21 = '■';}
							if ($Fidnxopen22 eq '■'){$Fidn22 = '■';}
							if ($Fidnxopen23 eq '■'){$Fidn23 = '■';}
							if ($Fidnxopen24 eq '■'){$Fidn24 = '■';}
							if ($Fidnxopen25 eq '■'){$Fidn25 = '■';}

							$Mailbody .= " \n";
							#$Mailbody .= "★今回までのビンゴ数の軌跡\n";
							#$Mailbody .= " $Bingokiseki\n";
							#$Mailbody .= "\n";
							$Mailbody .= "★ビンゴカードオープン\n";
							$Mailbody .= "$Fidn01 $Fidn02 $Fidn03 $Fidn04 $Fidn05\n";
							$Mailbody .= "$Fidn06 $Fidn07 $Fidn08 $Fidn09 $Fidn10\n";
							$Mailbody .= "$Fidn11 $Fidn12 $Fidn13 $Fidn14 $Fidn15\n";
							$Mailbody .= "$Fidn16 $Fidn17 $Fidn18 $Fidn19 $Fidn20\n";
							$Mailbody .= "$Fidn21 $Fidn22 $Fidn23 $Fidn24 $Fidn25\n";

							$Mailbody .= " \n";

							#$Mailbody .= "★あなたのビンゴカード設定状況 ■はオープン済み\n";
							#$Mailbody .= "$Fidnxopen01 $Fidnxopen02 $Fidnxopen03 $Fidnxopen04 $Fidnxopen05 \n";
							#$Mailbody .= "$Fidnxopen06 $Fidnxopen07 $Fidnxopen08 $Fidnxopen09 $Fidnxopen10 \n";
							#$Mailbody .= "$Fidnxopen11 $Fidnxopen12 $Fidnxopen13 $Fidnxopen14 $Fidnxopen15 \n";
							#$Mailbody .= "$Fidnxopen16 $Fidnxopen17 $Fidnxopen18 $Fidnxopen19 $Fidnxopen20 \n";
							#$Mailbody .= "$Fidnxopen21 $Fidnxopen22 $Fidnxopen23 $Fidnxopen24 $Fidnxopen25 \n";

							#$Mailbody .= " \n";


							#$Mailbody .= " \n";
							if ($Fidhxlc01 eq '■'){$Fidhxlc01 = '■';}else{$Fidhxlc01 = '□';}
							if ($Fidhxlc02 eq '■'){$Fidhxlc02 = '■';}else{$Fidhxlc02 = '□';}
							if ($Fidhxlc03 eq '■'){$Fidhxlc03 = '■';}else{$Fidhxlc03 = '□';}
							if ($Fidhxlc04 eq '■'){$Fidhxlc04 = '■';}else{$Fidhxlc04 = '□';}
							if ($Fidhxlc05 eq '■'){$Fidhxlc05 = '■';}else{$Fidhxlc05 = '□';}
							if ($Fidhxlc06 eq '■'){$Fidhxlc06 = '■';}else{$Fidhxlc06 = '□';}
							if ($Fidhxlc07 eq '■'){$Fidhxlc07 = '■';}else{$Fidhxlc07 = '□';}
							if ($Fidhxlc08 eq '■'){$Fidhxlc08 = '■';}else{$Fidhxlc08 = '□';}
							if ($Fidhxlc09 eq '■'){$Fidhxlc09 = '■';}else{$Fidhxlc09 = '□';}
							if ($Fidhxlc10 eq '■'){$Fidhxlc10 = '■';}else{$Fidhxlc10 = '□';}
							if ($Fidhxlc11 eq '■'){$Fidhxlc11 = '■';}else{$Fidhxlc11 = '□';}
							if ($Fidhxlc12 eq '■'){$Fidhxlc12 = '■';}else{$Fidhxlc12 = '□';}
							if ($Fidhxlc13 eq '■'){$Fidhxlc13 = '■';}else{$Fidhxlc13 = '□';}
							if ($Fidhxlc14 eq '■'){$Fidhxlc14 = '■';}else{$Fidhxlc14 = '□';}
							if ($Fidhxlc15 eq '■'){$Fidhxlc15 = '■';}else{$Fidhxlc15 = '□';}
							if ($Fidhxlc16 eq '■'){$Fidhxlc16 = '■';}else{$Fidhxlc16 = '□';}
							if ($Fidhxlc17 eq '■'){$Fidhxlc17 = '■';}else{$Fidhxlc17 = '□';}
							if ($Fidhxlc18 eq '■'){$Fidhxlc18 = '■';}else{$Fidhxlc18 = '□';}
							if ($Fidhxlc19 eq '■'){$Fidhxlc19 = '■';}else{$Fidhxlc19 = '□';}
							if ($Fidhxlc20 eq '■'){$Fidhxlc20 = '■';}else{$Fidhxlc20 = '□';}
							if ($Fidhxlc21 eq '■'){$Fidhxlc21 = '■';}else{$Fidhxlc21 = '□';}
							if ($Fidhxlc22 eq '■'){$Fidhxlc22 = '■';}else{$Fidhxlc22 = '□';}
							if ($Fidhxlc23 eq '■'){$Fidhxlc23 = '■';}else{$Fidhxlc23 = '□';}
							if ($Fidhxlc24 eq '■'){$Fidhxlc24 = '■';}else{$Fidhxlc24 = '□';}
							if ($Fidhxlc25 eq '■'){$Fidhxlc25 = '■';}else{$Fidhxlc25 = '□';}


							$Mailbody .= "★ラッキーライン\n";
							#$Mailbody .= "■のラインで並んだ場合は、さらに配当が倍！\n";
							$Mailbody .= "$Fidhxlc01 $Fidhxlc02 $Fidhxlc03 $Fidhxlc04 $Fidhxlc05 \n";
							$Mailbody .= "$Fidhxlc06 $Fidhxlc07 $Fidhxlc08 $Fidhxlc09 $Fidhxlc10 \n";
							$Mailbody .= "$Fidhxlc11 $Fidhxlc12 $Fidhxlc13 $Fidhxlc14 $Fidhxlc15 \n";
							$Mailbody .= "$Fidhxlc16 $Fidhxlc17 $Fidhxlc18 $Fidhxlc19 $Fidhxlc20 \n";
							$Mailbody .= "$Fidhxlc21 $Fidhxlc22 $Fidhxlc23 $Fidhxlc24 $Fidhxlc25 \n";
							$Mailbody .= " \n";


							if ($Maxhcntmm eq 0){

								$PistrBINGOID = $BingoID;
								$PistrMEMBID = $MembID;
								SQL_CHK_3430_BINGOIDMEMBID();
								if ($intRet eq 0){
								#レースは、行われていない

								       	$Fidkitaigp = 1;
								}else{
								#レースが行われていた。
									$ref = $sth->fetchrow_hashref();

								       	$Fidkitaigp = $ref->{'FIDKITAIGP'};
									
								}

								$Mailbody .= "$Fidkitaigp GPかけました。\n";

								$Getgp = 0;

								if ($Bingosu > 0){
									$Getgp = $Getgp + $Fidkitaigp * $Bingosuallbai;
									$Mailbody .= "ビンゴ $Bingosuラインで× $Bingosubai倍！\n";

									if ($Bingosulc > 0){
										$Mailbody .= "ラッキーライン $Bingosulc で× $Bingosulcbai倍！\n";
										$Mailbody .= "トータル $Bingosuallbai 倍！\n";
									}else{
										$Mailbody .= "ラッキーラインなし\n";
									}





###さらに、ツクル君のコインを持っていると、発動します！



									$Ccoin1=0;
									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1004;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=2;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1005;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=5;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1006;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=10;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1007;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=50;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

	
									if ($Ccoin1 > 0){

										$PistrMEMBID=$MembID;
										$PistrGETCOINID=$SIYOUGetcoinID;
										SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW();

										##$Coingp=$Getgp;
										##$Getgp=$Getgp+$Coingp;

										##$CoingpFmt=$Coingp;
										##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

										##$Ksanmsg .= "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ配当２倍発動）\n";

										$GetCancegp =$Getgp*$Ccoin1;

										$Ksanmsg .= "●ビンゴ配当 ".$Ccoin1." 倍チャンスコイン発動\n";

										$GetgpCanceFmt=$GetCancegp;
										$GetgpCanceFmt=COV_NUMCONMA($GetgpCanceFmt);

										$Ksanmsg .= "★ボーナス計算 \n";
										$Ksanmsg .= "$Getgp GP × $Ccoin1 倍 \n";
										$Ksanmsg .= " ＝ ".$GetgpCanceFmt."ＧＰ獲得\n";


										$Getgp=$Getgp*$Ccoin1;


									}



								}else{
									$Getgp = $Getgp - $Fidkitaigp;
									$Mailbody .= "ビンゴラインなし\n";
								}












$Gpkbn=$PCGPKBNID_02;

								$Getgpsum = $Getgp;

								#デフォルト値の設定を変更
								$Gp=$Gp+$Getgp;
								####SQL_UPD_6010_MEMBGP();


								$Getgpf=0+$Getgp;

								$Addgp=$Getgpf;
								SQL_UPD_6010_MEMBADDGP();

								#ＧＰログ
								####SQL_INS_6050_GETGP();
								SQL_INS_6050_GETGPGPKBN();

								if ($Getgp > 0){
									$Gpmsg=" $Getgp GP獲得。\n";
								}else{
									$Gpmsg=" $Getgp GP失った。\n";
								}



								if (length($Ksanmsg) eq 0){
								}else{

									$Mailbody .= "\n";
									$Mailbody .= "$Ksanmsg\n";
								}



								$GetgpsumFmt=$Getgpsum;
								$GetgpsumFmt=COV_NUMCONMA($GetgpsumFmt);

								if ($Getgpsum > 0){
									$Mailbody .= "\n";
									$Mailbody .= "$GetgpsumFmt GP獲得。\n";
									#$Mailbody .= "\n";
									#$Mailbody .= "※このメールは、上記GPが加算された後に配信されています。\n";

									if ($Bingosu eq 1){
										$OOatari .= "1ビンゴです。$Hname 様は 今回は $GetgpsumFmt GP獲得なされました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}
									if ($Bingosu eq 2){
										$OOatari .= "2ビンゴです。$Hname 様は 今回は $GetgpsumFmt GP獲得なされました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

									if ($Bingosu eq 3){
									#	$Mailbody .= "さらに、図書券1000円分の賞品獲得の権利を得ました。\n";
									#	$Mailbody .= "抽選結果まで楽しみにお待ちください。\n";
									#
									#
										$OOatari .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";
										$OOatari .= "3ビンゴ、図書券1000円分の賞品獲得の権利を得ました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

									if ($Bingosu eq 4){
									#	$Mailbody .= "さらに、図書券1000円分の賞品獲得の権利を得ました。\n";
									#	$Mailbody .= "抽選結果まで楽しみにお待ちください。\n";
									#
									#
										$OOatari .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";
										$OOatari .= "★4ビンゴ、図書券2000円分の賞品獲得の権利を得ました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!!!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

								}elsif ($Getgpsum < 0){
									$Mailbody .= "\n";
									#$Mailbody .= "$GetgpsumFmt GP失った。\n";
									$Mailbody .= "$GetgpsumFmt GPです。\n";
									#$Mailbody .= "\n";
									#$Mailbody .= "※このメールは、上記GPが減算された後に配信されています。\n";
								}else{
									$Mailbody .= "\n";
									$Mailbody .= "今回はGPの増減なし\n";
									#$Mailbody .= "\n";
								}
							}

							$Mailbody .= "\n";
							#$Mailbody .= "$Vtextcm1\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "このメールは、「ツクル君のメールでビンゴ」へ今回参加された方に、\n";
							#$Mailbody .= "配信されています。\n";
							#$Mailbody .= "※参加していない場合は、配信対象となりません。\n";
							#$Mailbody .= "\n";
							$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "最後まで見てくれて、ありがとう。\n";
							#$Mailbody .= "それでは、また。\n";
							#$Mailbody .= "\n";
							$Mailbody .= "バーチャルコネクション\n";
							$Mailbody .= "http://www.anetm.com/m/i/ \n";
							#$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
							#$Mailbody .= "発行元：バーチャルコネクション\n";
							#$Mailbody .= "発行責任者：鶴丸\n";
							#$Mailbody .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
							#$Mailbody .= "お問い合わせ: http://anetm.com/m/info.htm\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "このメールは、アイネットマコトを利用して発行しています。\n";
							#$Mailbody .= "お得なサービスがいっぱい！( http://anetm.com/m/ )\n";
							#$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";


							$TAIHIMailtitle = $Mailtitle;
							$Mailtitle = "VCON ツクル君のメールでビンゴ";



							if ($MailtypeID eq $PCEMAILTYPEID_110){
								MAIL_BATMAIL();
							}elsif ($MailtypeID eq $PCEMAILTYPEID_120){
								MAIL_HTMLBATMAIL();
							}else{
								MAIL_BATMAIL();
							}


							##メールの記録
							$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
							$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
							$ISN_EMMAILOGEmmelmagseq=0;
							$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
							ISN_EMMAILOG();


							$Mailtitle = $TAIHIMailtitle;
							
							print "$rrrr y:$MembID: → 今回メールを配信しました。 $TMEmail,$TMHname<br>\n";


						}else{
						#PC


							$Mailbody ='';

							$Mailbody .= "\n";
							$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
							$Mailbody .= "バーチャルコネクション  の「ツクル君のメールでビンゴ」第 $BingoID 回\n";

							#$Mailbody .= "   ∧       $now\n";
							#$Mailbody .= " < ●))彡   ツクル君のメールでビンゴのおしらせです。 \n";
							#$Mailbody .= " mm====     Home:   https://www.anetm.com/m/ \n";

							$Mailbody .= " <       $now\n";
							$Mailbody .= "  ●)彡   ツクル君のメールでビンゴのおしらせです。 \n";
							$Mailbody .= " ^       Home:   https://www.anetm.com/m/ \n";

							$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
							$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";

							$rr=4;

							#乱数
							$CmRandmChkID = int(rand $rr);
							if ($CmRandmChkID eq 0 ){
							##成果報酬
								$Mailbody .= "$BBBVtextcm1\n";
							}elsif ($CmRandmChkID eq 1 ){
							##クリック広告
								$Mailbody .= "$Melmagx2\n";
							}elsif ($CmRandmChkID eq 2 ){
							##クリック広告
								$Mailbody .= "$Melmagx3\n";
							}else{
							##クリック広告

								$Mailbody .= "$Melmagx1\n";
							}
							$Mailbody .= "\n";
							$Mailbody .= "$Hname 様\n";
							$Mailbody .= "こんにちは！ \n";
							$Mailbody .= "第 $BingoID 回「ツクル君のメールでビンゴ」ご参加、ありがとうございます。\n";
							$Mailbody .= "\n";
							$Mailbody .= "さて、ツクル君から  「ツクル君のメールでビンゴ抽選結果」のお知らせです。\n";

							$Mailbody .= "★今回の抽選された番号\n";
							$Mailbody .= "  ┏━┓\n";
							$Mailbody .= "  ┃$FidnNow┃\n";
							$Mailbody .= "  ┗━┛\n";
							$Mailbody .= " $FidnNow 番\n";
							$Mailbody .= " \n";
							$Mailbody .= "★今回までの抽選番号一覧\n";
							$Mailbody .= " $MFidnS\n";
							$Mailbody .= " \n";
							$Mailbody .= "★今回までのビンゴ数\n";
							$Mailbody .= " $Bingosu\n";
							$Mailbody .= " \n";
							$Mailbody .= "★今回までのラッキーラインビンゴ数\n";
							$Mailbody .= " $Bingosulc\n";
							$Mailbody .= " \n";
							$Mailbody .= "★今回までのビンゴ抽選回数\n";
							$Mailbody .= " $Hcnt 回抽選されました。\n";
							$Maxhcntmm =  $Maxhcnt-$Hcnt;
							if ($Maxhcntmm >0){
								$Mailbody .= " あと $Maxhcntmm 回抽選されます。\n";
							}else{
								$Mailbody .= " 抽選が終了しました。\n";

							}

##ラッキーライン増設ここから
							if ($Bingosulc eq 1){
								$Bingosulcbai = 5;
							}elsif ($Bingosulc eq 2){
								$Bingosulcbai = 10;
							}elsif ($Bingosulc eq 3){
								$Bingosulcbai = 20;
							}elsif ($Bingosulc eq 4){
								$Bingosulcbai = 40;
							}else{
								$Bingosulcbai = 1;
							}
##ラッキーライン増設ここまで

							$Mailbody .= " \n";
							$Mailbody .= "★今回までの獲得ビンゴオッズ\n";
							$Bingosubai=0;
							if ($Bingosu > 0){
								if ($Bingosu eq 1){
									$Bingosubai = 10;
								}elsif ($Bingosu eq 2){
									$Bingosubai = 50;
								}elsif ($Bingosu eq 3){
									$Bingosubai = 300;
								}elsif ($Bingosu eq 4){
									$Bingosubai = 1000;
								}else{
									$Bingosubai = 1;
								}
								$Mailbody .= " $Bingosubai 倍のＧＰ獲得チャンスです。\n";
							}else{
								$Mailbody .= " ノービンゴです。\n";
							}

							$Bingosuallbai = $Bingosubai * $Bingosulcbai;

							if ($Bingosulc >0){
								$Mailbody .= " さらに！ラッキーラインビンゴ により倍率が $Bingosulcbai 倍アップ！\n";
								$Mailbody .= " トータルで $Bingosuallbai 倍のＧＰ獲得チャンスです。\n";
							}

							$Mailbody .= " \n";
							$Mailbody .= "★今回までのビンゴ数の軌跡\n";
							$Mailbody .= " $Bingokiseki\n";
							$Mailbody .= "\n";
							$Mailbody .= "★あなたのビンゴカードオープン状況\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidnx01┃┃$Fidnx02┃┃$Fidnx03┃┃$Fidnx04┃┃$Fidnx05┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidnx06┃┃$Fidnx07┃┃$Fidnx08┃┃$Fidnx09┃┃$Fidnx10┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidnx11┃┃$Fidnx12┃┃$Fidnx13┃┃$Fidnx14┃┃$Fidnx15┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidnx16┃┃$Fidnx17┃┃$Fidnx18┃┃$Fidnx19┃┃$Fidnx20┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidnx21┃┃$Fidnx22┃┃$Fidnx23┃┃$Fidnx24┃┃$Fidnx25┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";

							$Mailbody .= " \n";

							$Mailbody .= "★あなたのビンゴカード設定状況 ■はオープン済み\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidn01┃┃$Fidn02┃┃$Fidn03┃┃$Fidn04┃┃$Fidn05┃\n";
							$Mailbody .= "    ┗$Fidnxopen01┛┗$Fidnxopen02┛┗$Fidnxopen03┛┗$Fidnxopen04┛┗$Fidnxopen05┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidn06┃┃$Fidn07┃┃$Fidn08┃┃$Fidn09┃┃$Fidn10┃\n";
							$Mailbody .= "    ┗$Fidnxopen06┛┗$Fidnxopen07┛┗$Fidnxopen08┛┗$Fidnxopen09┛┗$Fidnxopen10┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidn11┃┃$Fidn12┃┃$Fidn13┃┃$Fidn14┃┃$Fidn15┃\n";
							$Mailbody .= "    ┗$Fidnxopen11┛┗$Fidnxopen12┛┗$Fidnxopen13┛┗$Fidnxopen14┛┗$Fidnxopen15┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidn16┃┃$Fidn17┃┃$Fidn18┃┃$Fidn19┃┃$Fidn20┃\n";
							$Mailbody .= "    ┗$Fidnxopen16┛┗$Fidnxopen17┛┗$Fidnxopen18┛┗$Fidnxopen19┛┗$Fidnxopen20┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidn21┃┃$Fidn22┃┃$Fidn23┃┃$Fidn24┃┃$Fidn25┃\n";
							$Mailbody .= "    ┗$Fidnxopen21┛┗$Fidnxopen22┛┗$Fidnxopen23┛┗$Fidnxopen24┛┗$Fidnxopen25┛\n";


							$Mailbody .= " \n";

							$Mailbody .= "★あなたのビンゴカードライン状況 ■並びはラインを示します\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhx01┃┃$Fidhx02┃┃$Fidhx03┃┃$Fidhx04┃┃$Fidhx05┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhx06┃┃$Fidhx07┃┃$Fidhx08┃┃$Fidhx09┃┃$Fidhx10┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhx11┃┃$Fidhx12┃┃$Fidhx13┃┃$Fidhx14┃┃$Fidhx15┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhx16┃┃$Fidhx17┃┃$Fidhx18┃┃$Fidhx19┃┃$Fidhx20┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhx21┃┃$Fidhx22┃┃$Fidhx23┃┃$Fidhx24┃┃$Fidhx25┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= " ※ラッキービンゴラインでそろえれば、倍率が倍になります。\n";
							$Mailbody .= " \n";


							$Mailbody .= " \n";

							$Mailbody .= "★ラッキービンゴライン ■並びはラインを示します\n";
							$Mailbody .= "下記のラインで並んだ場合は、さらに配当が倍になります！\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhxlc01┃┃$Fidhxlc02┃┃$Fidhxlc03┃┃$Fidhxlc04┃┃$Fidhxlc05┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhxlc06┃┃$Fidhxlc07┃┃$Fidhxlc08┃┃$Fidhxlc09┃┃$Fidhxlc10┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhxlc11┃┃$Fidhxlc12┃┃$Fidhxlc13┃┃$Fidhxlc14┃┃$Fidhxlc15┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhxlc16┃┃$Fidhxlc17┃┃$Fidhxlc18┃┃$Fidhxlc19┃┃$Fidhxlc20┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
							$Mailbody .= "    ┃$Fidhxlc21┃┃$Fidhxlc22┃┃$Fidhxlc23┃┃$Fidhxlc24┃┃$Fidhxlc25┃\n";
							$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
							$Mailbody .= " \n";


							if ($Maxhcntmm eq 0){

								$PistrBINGOID = $BingoID;
								$PistrMEMBID = $MembID;
								SQL_CHK_3430_BINGOIDMEMBID();
								if ($intRet eq 0){
								#レースは、行われていない

								       	$Fidkitaigp = 1;
								}else{
								#レースが行われていた。
									$ref = $sth->fetchrow_hashref();

								       	$Fidkitaigp = $ref->{'FIDKITAIGP'};
									
								}

								$Mailbody .= " あなたがかけたGPは、 $Fidkitaigp GPです。\n";

								$Getgp = 0;

								if ($Bingosu > 0){
									$Getgp = $Getgp + $Fidkitaigp * $Bingosuallbai;
									$Mailbody .= " ビンゴ $Bingosu ラインで× $Bingosubai 倍！\n";

									if ($Bingosulc > 0){
										$Mailbody .= " ラッキービンゴ $Bingosulc ラインで× $Bingosulcbai 倍！\n";
										$Mailbody .= " トータル $Bingosuallbai 倍！\n";
									}else{
										$Mailbody .= " ラッキービンゴラインはありませんでした・・・\n";
									}



###さらに、ツクル君のコインを持っていると、発動します！




									$Ccoin1=0;
									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1004;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=2;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1005;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=5;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1006;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=10;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

									$PistrMEMBID=$MembID;
									$PistrGETCOINID=$PCCOINID_1007;
									SQL_CHK_6052_MEMBIDGETCOINID();
									if ($intRet eq 0){
										$Getcoinzannow=0;
									}else{
										$ref = $sth->fetchrow_hashref();
										$Getcoinzannow = $ref->{'GETCOINZANNOW'};
									}
									if ($Getcoinzannow > 0){
										$Ccoin1=50;
										$SIYOUGetcoinID=$PistrGETCOINID;
									}

	
									if ($Ccoin1 > 0){


										$PistrMEMBID=$MembID;
										$PistrGETCOINID=$SIYOUGetcoinID;
										SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW();


										##$Coingp=$Getgp;
										##$Getgp=$Getgp+$Coingp;

										##$CoingpFmt=$Coingp;
										##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

										##$Ksanmsg .= "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ配当２倍発動）\n";

										$GetCancegp =$Getgp*$Ccoin1;

										$Ksanmsg .= "●ビンゴ配当 ".$Ccoin1." 倍チャンスコイン発動\n";

										$GetgpCanceFmt=$GetCancegp;
										$GetgpCanceFmt=COV_NUMCONMA($GetgpCanceFmt);

										$Ksanmsg .= "★ボーナス計算 \n";
										$Ksanmsg .= "$Getgp GP × $Ccoin1 倍 \n";
										$Ksanmsg .= " ＝ ".$GetgpCanceFmt."ＧＰ獲得\n";


										$Getgp=$Getgp*$Ccoin1;


									}



								}else{
									$Getgp = $Getgp - $Fidkitaigp;
									$Mailbody .= " ビンゴラインはありませんでした・・・\n";
								}




$Gpkbn=$PCGPKBNID_02;

								$Getgpsum = $Getgp;

								#デフォルト値の設定を変更
								$Gp=$Gp+$Getgp;
								####SQL_UPD_6010_MEMBGP();


								$Getgpf=0+$Getgp;

								$Addgp=$Getgpf;
								SQL_UPD_6010_MEMBADDGP();

								#ＧＰログ
								####SQL_INS_6050_GETGP();
								SQL_INS_6050_GETGPGPKBN();

								if ($Getgp > 0){
									$Gpmsg=" $Getgp GP獲得。\n";
								}else{
									$Gpmsg=" $Getgp GP失った。\n";
								}


								if (length($Ksanmsg) eq 0){
								}else{

									$Mailbody .= "\n";
									$Mailbody .= "$Ksanmsg\n";
								}



								$GetgpsumFmt=$Getgpsum;
								$GetgpsumFmt=COV_NUMCONMA($GetgpsumFmt);


								if ($Getgpsum > 0){
									$Mailbody .= "\n";
									$Mailbody .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";
									$Mailbody .= "\n";
									$Mailbody .= "※このメールは、上記ＧＰが加算された後に配信されています。\n";

									if ($Bingosu eq 1){
										$OOatari .= "1ビンゴです。$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}
									if ($Bingosu eq 2){
										$OOatari .= "2ビンゴです。$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

									if ($Bingosu eq 3){
									#	$Mailbody .= "さらに、図書券1000円分の賞品獲得の権利を得ました。\n";
									#	$Mailbody .= "抽選結果まで楽しみにお待ちください。\n";
									#
									#
										$OOatari .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";
										$OOatari .= "3ビンゴ、図書券1000円分の賞品獲得の権利を得ました。\n";

										##20130313 add 
										$Dvtknmsgfinish='BINGO!!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

									if ($Bingosu eq 4){
									#	$Mailbody .= "さらに、図書券1000円分の賞品獲得の権利を得ました。\n";
									#	$Mailbody .= "抽選結果まで楽しみにお待ちください。\n";
									#
									#
										$OOatari .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ獲得なされました。\n";
										$OOatari .= "★4ビンゴ、図書券2000円分の賞品獲得の権利を得ました。\n";


										##20130313 add 
										$Dvtknmsgfinish='BINGO!!!!'.$GetgpsumFmt."BP獲得";
										##20130313 add 

									}

								}elsif ($Getgpsum < 0){
									$Mailbody .= "\n";
									#$Mailbody .= "$Hname 様は 今回は $GetgpsumFmt ＧＰ失ってしまいました。\n";
									$Mailbody .= "$Hname 様は 今回は $GetgpsumFmt ＧＰです。\n";
									$Mailbody .= "\n";
									$Mailbody .= "※このメールは、上記ＧＰが減算された後に配信されています。\n";
								}else{
									$Mailbody .= "\n";
									$Mailbody .= "$Hname 様は 今回はＧＰの増減はありませんでした。\n";
									$Mailbody .= "\n";
								}
							}

							$Mailbody .= "\n";
							$Mailbody .= "$Vtextcm1\n";
							$Mailbody .= "\n";
							$Mailbody .= "このメールは、「ツクル君のメールでビンゴ」へ今回参加された方に、\n";
							$Mailbody .= "配信されています。\n";
							$Mailbody .= "※参加していない場合は、配信対象となりません。\n";
							$Mailbody .= "\n";
							$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
							$Mailbody .= "\n";
							$Mailbody .= "最後まで見てくれて、ありがとう。\n";
							$Mailbody .= "それでは、また。\n";
							$Mailbody .= "\n";
							$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
							$Mailbody .= "発行元：バーチャルコネクション\n";
							$Mailbody .= "発行責任者：鶴丸\n";
							$Mailbody .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
							$Mailbody .= "お問い合わせ:(ＰＣからのアクセス) https://www.anetm.com/m/info.htm\n";
							$Mailbody .= "(スマフォ,タブレットから) https://www.anetm.com/m/m.php?SC=dsp_qa\n";
							$Mailbody .= "\n";
							$Mailbody .= "このメールは、アイネットマコトを利用して発行しています。\n";
							$Mailbody .= "お得なサービスがいっぱい！( https://www.anetm.com/m/ )\n";
							$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

							$rr=3;

							#乱数
							$CmRandmChkID = int(rand $rr);
							if ($CmRandmChkID eq 0 ){
							##成果報酬
								$Mailbody .= "$Melmagx1\n";
							}elsif ($CmRandmChkID eq 1 ){
							##クリック広告
								$Mailbody .= "$Melmagx2\n";
							}else{
							##クリック広告
								$Mailbody .= "$Melmagx3\n";
							}


							if ($MailtypeID eq $PCEMAILTYPEID_110){
								MAIL_BATMAIL();
							}elsif ($MailtypeID eq $PCEMAILTYPEID_120){
								MAIL_HTMLBATMAIL();
							}else{
								MAIL_BATMAIL();
							}
							


							##メールの記録
							$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
							$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
							$ISN_EMMAILOGEmmelmagseq=0;
							$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
							ISN_EMMAILOG();

							print "$rrrr y:$MembID: → 今回メールを配信しました。 $TMEmail,$TMHname<br>\n";


						}







###########

						##抽選結果のみ
						#if ($Hcnt >= 15){ 
						if ($Hcnt eq 12){ 
							$Dvtknmsg = '抽選状況！';
							if ($Bingosu eq 0){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★リーチ！？";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★ビン！？";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★まさか！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★えっ！？";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★なのら！";
								}else{
									$Dvtknmsg .= "★いける！？";
								}
							}elsif ($Bingosu eq 1){
								$rr=15;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★リーチ！？";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★ビン！？";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★まさか！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★えっ！？";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★なのら！";
								}elsif ($MsgRandmChk eq 5 ){
									$Dvtknmsg .= "★やばい？";
								}elsif ($MsgRandmChk eq 6 ){
									$Dvtknmsg .= "★今日は！";
								}elsif ($MsgRandmChk eq 7 ){
									$Dvtknmsg .= "★今晩は！";
								}elsif ($MsgRandmChk eq 8 ){
									$Dvtknmsg .= "★ビビン！";
								}elsif ($MsgRandmChk eq 9 ){
									$Dvtknmsg .= "★そろった！";
								}else{
									$Dvtknmsg .= "★ビンゴ中";
								}
							}elsif ($Bingosu eq 2){
								$rr=15;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★アツい！";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★ビンビン！";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★まさか！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★えっ！？";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★なのら！";
								}elsif ($MsgRandmChk eq 5 ){
									$Dvtknmsg .= "☆＾▽＾☆！";
								}elsif ($MsgRandmChk eq 6 ){
									$Dvtknmsg .= "★(・∀・)!! ";
								}elsif ($MsgRandmChk eq 7 ){
									$Dvtknmsg .= "★ー￣）ニヤリ";
								}else{
									$Dvtknmsg .= "★ビンビン中";
								}
							}elsif ($Bingosu eq 3){
								$rr=15;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★アツい！";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★トリプル中";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★まさか！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★トリプル中";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★トリプル中";
								}else{
									$Dvtknmsg .= "★ビンビン中";
								}
							}elsif ($Bingosu eq 4){
								$rr=15;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★アツい！";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★おめでとう";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★まさか！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★おめでとう";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★おめでとう";
								}else{
									$Dvtknmsg .= "★ビンビン中";
								}
							}else{
								$Dvtknmsg .= "★うーん！";
							}
							if ($Bingosulc eq 0){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★超アツなのか？";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★アツいのか？";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★アツいのか？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★アツいのか？";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★アツいのか？";
								}else{
									$Dvtknmsg .= "★アツいのか？";
								}
							}elsif ($Bingosulc eq 1){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★アツいのか？";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★アツいのか？";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★アツい！";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★アツい！";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★アツい！";
								}else{
									$Dvtknmsg .= "★激アツ！？";
								}
							}elsif ($Bingosulc eq 2){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★激アツ！";
								}else{
									$Dvtknmsg .= "★超アツ！？";
								}
							}elsif ($Bingosulc eq 3){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★激アツ！";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★激アツ！";
								}else{
									$Dvtknmsg .= "★超アツ！？";
								}
							}elsif ($Bingosulc eq 4){
								$rr=7;

								#乱数
								$MsgRandmChk = int(rand $rr);
								if ($MsgRandmChk eq 0 ){
									$Dvtknmsg .= "★超アツ！？";
								}elsif ($MsgRandmChk eq 1 ){
									$Dvtknmsg .= "★超アツ！？";
								}elsif ($MsgRandmChk eq 2 ){
									$Dvtknmsg .= "★超アツ！？";
								}elsif ($MsgRandmChk eq 3 ){
									$Dvtknmsg .= "★超アツ！？";
								}elsif ($MsgRandmChk eq 4 ){
									$Dvtknmsg .= "★超アツ！？";
								}else{
									$Dvtknmsg .= "★超アツ！";
								}
							}else{
								$Dvtknmsg .= "★うーん！";
							}
							$Maxhcntmm =  $Maxhcnt-$Hcnt;
							if ($Maxhcntmm >0){
								##$Dvtknmsg .= " 残り $Maxhcntmm 回抽選。新ビンゴも受付中！お忘れなく！";
								$Dvtknmsg .= "★あと $Maxhcntmm 回抽選。新ビンゴも受付中！お忘れなく！";
							}else{
								$Dvtknmsg .= "★抽選が終了しました。";
							}



							## 20140107add
						       	#$Dvtkn;
						       	#$Dvtkntype;
							$Hsnflg=0;
							if ($Dvtkn eq '' or $Dvtkntype eq ''
								or length($Dvtkn)<3 ){
							}else{

								if ($Bingosu>0){
								##ビンゴしているときのみプッシュする
									$PistrDVTKNTYPE = $Dvtkntype;
									$PistrDVTKN = $Dvtkn;
									SQL_CHK_7011_DVTKNTYPEDVTKN();
									if ($intRet eq 0){
									#プッシュ通知します
										SQL_INS_7011_DVTKNTYPEDVTKN();
									}else{
									#すでにプッシュ通知処理中
			
									}
								}

							}
							## 20140107add
						}elsif ($Hcnt eq 15){ 


							## 20140107add
						       	#$Dvtkn;
						       	#$Dvtkntype;
							$Hsnflg=0;
							if ($Dvtkn eq '' or $Dvtkntype eq ''
								or length($Dvtkn)<3 ){
							}else{

								if ($Dvtknmsgfinish eq ''){
								}else{
								##ビンゴしているときのみプッシュする

									$Dvtknmsg=$Dvtknmsgfinish;
									$Dvtknmsg .= "★新ビンゴも受付中！お忘れなく！";

									$PistrDVTKNTYPE = $Dvtkntype;
									$PistrDVTKN = $Dvtkn;
									SQL_CHK_7011_DVTKNTYPEDVTKN();
									if ($intRet eq 0){
									#プッシュ通知します
										SQL_INS_7011_DVTKNTYPEDVTKN();
									}else{
									#すでにプッシュ通知処理中
			
									}
								}

							}


						}



###########


					





					}

				}

			}
		}

	}


###################

##抽選メールは、４回目、８回目、１２回目の合計３回配信する。（毎日できる）
############### 14:00 17:00 21:00  22:00～13:00 までがビンゴカードを購入できる時間帯


	if ($XZHcnt eq 8 or $XZHcnt eq 12 or $XZHcnt eq 15){ 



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


	$Mailtitle = "【MB $SankamembCnt 件参加 $BingoID 回】 $now 現在のanetm.com";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";
	&jcode'convert(*Head, "jis");
	open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
	print MAIL "Subject: $Head\n";
	print MAIL "From: $PCEMAIL_S200\n";
	print MAIL "To: $PCEMAIL_L100\n";
	#print MAIL "Cc: $PCEMAIL_X100,$PCEMAIL_X200\n";
	#print MAIL "Bcc: $PCEMAIL_V100,$PCEMAIL_V200\n";


	print MAIL "Return-Path:$PCEMAIL_S300\n";
	print MAIL "Errors-To:$PCEMAIL_S300\n";


	#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";
	#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。


	$Mailbody = "\n";
	$Mailbody .= "$now 現在のanetm.comサービスの状況。\n";
	$Mailbody .= "\n";
	$Mailbody .= "ロードアベレージ: $ld_ave \n";
	$Mailbody .= "\n";
	$Mailbody .= "ツクル君のメールでビンゴ！\n";
	$Mailbody .= "$DELBingoID 回以前のログは削除されました。\n";
	$Mailbody .= "\n";
	$Mailbody .= "以下は、詳細\n";
	$Mailbody .= "$Keibasyori\n";
	$Mailbody .= "こんにちは！「ツクル君のメールでビンゴ」ご参加、ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "さて、ツクル君から  「ツクル君のメールでビンゴ抽選結果」のお知らせです。\n";
	$Mailbody .= "\n";
	$Mailbody .= "★今回の抽選された番号\n";
	$Mailbody .= "  ┏━┓\n";
	$Mailbody .= "  ┃$FidnNow┃\n";
	$Mailbody .= "  ┗━┛\n";
	$Mailbody .= " $FidnNow 番\n";
	$Mailbody .= " \n";
	$Mailbody .= "★今回までの抽選番号一覧\n";
	$Mailbody .= " $MFidnS\n";
	$Mailbody .= " \n";
	$Mailbody .= "★今回までのビンゴ数\n";
	$Mailbody .= " $Bingosu\n";
	$Mailbody .= " \n";
	$Mailbody .= "★今回までのラッキーラインビンゴ数\n";
	$Mailbody .= " $Bingosulc\n";
	$Mailbody .= " \n";
	$Mailbody .= "★今回までのビンゴ抽選回数\n";
	$Mailbody .= " $Hcnt 回抽選されました。\n";
	$Maxhcntmm =  $Maxhcnt-$Hcnt;
	$Mailbody .= " あと $Maxhcntmm 回抽選されます。\n";
	$Mailbody .= " \n";
	$Mailbody .= " \n";
	$Mailbody .= "★今回までの獲得ビンゴオッズ\n";
	$Bingosubai=0;
	if ($Bingosu > 0){
		if ($Bingosu eq 1){
			$Bingosubai = 10;
		}elsif ($Bingosu eq 2){
			$Bingosubai = 50;
		}elsif ($Bingosu eq 3){
			$Bingosubai = 300;
		}elsif ($Bingosu eq 4){
			$Bingosubai = 1000;
		}else{
			$Bingosubai = 1;
		}
		$Mailbody .= " $Bingosubai 倍のＧＰ獲得チャンスです。\n";
	}else{
		$Mailbody .= " ノービンゴです。\n";
	}

	$Bingosuallbai = $Bingosubai * $Bingosulcbai;

	if ($Bingosulc >0){
		$Mailbody .= " さらに！ラッキーラインビンゴ により倍率が $Bingosulcbai 倍アップ！\n";
		$Mailbody .= " トータルで $Bingosuallbai 倍のＧＰ獲得チャンスです。\n";
	}

	$Mailbody .= " \n";
	$Mailbody .= "★今回までのビンゴ数の軌跡\n";
	$Mailbody .= " $Bingokiseki\n";
	$Mailbody .= " \n";
	$Mailbody .= "★あなたのオープン状況\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidnx01┃┃$Fidnx02┃┃$Fidnx03┃┃$Fidnx04┃┃$Fidnx05┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidnx06┃┃$Fidnx07┃┃$Fidnx08┃┃$Fidnx09┃┃$Fidnx10┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidnx11┃┃$Fidnx12┃┃$Fidnx13┃┃$Fidnx14┃┃$Fidnx15┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidnx16┃┃$Fidnx17┃┃$Fidnx18┃┃$Fidnx19┃┃$Fidnx20┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidnx21┃┃$Fidnx22┃┃$Fidnx23┃┃$Fidnx24┃┃$Fidnx25┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";

	$Mailbody .= " \n";

	$Mailbody .= "★あなたのビンゴカード設定状況 ■はオープン済み\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidn01┃┃$Fidn02┃┃$Fidn03┃┃$Fidn04┃┃$Fidn05┃\n";
	$Mailbody .= "    ┗$Fidnxopen01┛┗$Fidnxopen02┛┗$Fidnxopen03┛┗$Fidnxopen04┛┗$Fidnxopen05┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidn06┃┃$Fidn07┃┃$Fidn08┃┃$Fidn09┃┃$Fidn10┃\n";
	$Mailbody .= "    ┗$Fidnxopen06┛┗$Fidnxopen07┛┗$Fidnxopen08┛┗$Fidnxopen09┛┗$Fidnxopen10┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidn11┃┃$Fidn12┃┃$Fidn13┃┃$Fidn14┃┃$Fidn15┃\n";
	$Mailbody .= "    ┗$Fidnxopen11┛┗$Fidnxopen12┛┗$Fidnxopen13┛┗$Fidnxopen14┛┗$Fidnxopen15┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidn16┃┃$Fidn17┃┃$Fidn18┃┃$Fidn19┃┃$Fidn20┃\n";
	$Mailbody .= "    ┗$Fidnxopen16┛┗$Fidnxopen17┛┗$Fidnxopen18┛┗$Fidnxopen19┛┗$Fidnxopen20┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidn21┃┃$Fidn22┃┃$Fidn23┃┃$Fidn24┃┃$Fidn25┃\n";
	$Mailbody .= "    ┗$Fidnxopen21┛┗$Fidnxopen22┛┗$Fidnxopen23┛┗$Fidnxopen24┛┗$Fidnxopen25┛\n";


	$Mailbody .= " \n";

	$Mailbody .= "★あなたのビンゴカードライン状況 ■並びははラインを示します\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhx01┃┃$Fidhx02┃┃$Fidhx03┃┃$Fidhx04┃┃$Fidhx05┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhx06┃┃$Fidhx07┃┃$Fidhx08┃┃$Fidhx09┃┃$Fidhx10┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhx11┃┃$Fidhx12┃┃$Fidhx13┃┃$Fidhx14┃┃$Fidhx15┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhx16┃┃$Fidhx17┃┃$Fidhx18┃┃$Fidhx19┃┃$Fidhx20┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhx21┃┃$Fidhx22┃┃$Fidhx23┃┃$Fidhx24┃┃$Fidhx25┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= " ※ラッキービンゴラインでそろえれば、倍率が倍になります。\n";
	$Mailbody .= " \n";


	$Mailbody .= " \n";

	$Mailbody .= "★ラッキービンゴライン ■並びははラインを示します\n";
	$Mailbody .= "下記のラインで並んだ場合は、さらに配当が倍になります！\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhxlc01┃┃$Fidhxlc02┃┃$Fidhxlc03┃┃$Fidhxlc04┃┃$Fidhxlc05┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhxlc06┃┃$Fidhxlc07┃┃$Fidhxlc08┃┃$Fidhxlc09┃┃$Fidhxlc10┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhxlc11┃┃$Fidhxlc12┃┃$Fidhxlc13┃┃$Fidhxlc14┃┃$Fidhxlc15┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhxlc16┃┃$Fidhxlc17┃┃$Fidhxlc18┃┃$Fidhxlc19┃┃$Fidhxlc20┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= "    ┏━┓┏━┓┏━┓┏━┓┏━┓\n";
	$Mailbody .= "    ┃$Fidhxlc21┃┃$Fidhxlc22┃┃$Fidhxlc23┃┃$Fidhxlc24┃┃$Fidhxlc25┃\n";
	$Mailbody .= "    ┗━┛┗━┛┗━┛┗━┛┗━┛\n";
	$Mailbody .= " \n";
	$Mailbody .= "\n";
	$Mailbody .= "$OOatari\n";
	$Mailbody .= "\n";


	&jcode'convert(*Mailbody, "jis");


	print MAIL "$Mailbody\n";

	close(MAIL);

	}

	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"7\">ツクル君のメールでビンゴが完了</font></b></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</HTML>\n";

exit;


##重複しないようにチェックするためのサブルーチン
sub CHK_TYUSENBANGOLIST {

$CHK_chkflg=0;

	while(1){


		if ($CHK_Tyusenbango>0 and $CHK_Tyusenbango<26){
			if ($TyusenF1>0){
				if ($CHK_Tyusenbango eq $TyusenF1 and $tyusencnt>1){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF2>0){
				if ($CHK_Tyusenbango eq $TyusenF2 and $tyusencnt>2){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF3>0){
				if ($CHK_Tyusenbango eq $TyusenF3 and $tyusencnt>3){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF4>0){
				if ($CHK_Tyusenbango eq $TyusenF4 and $tyusencnt>4){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF5>0){
				if ($CHK_Tyusenbango eq $TyusenF5 and $tyusencnt>5){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF6>0){
				if ($CHK_Tyusenbango eq $TyusenF6 and $tyusencnt>6){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF7>0){
				if ($CHK_Tyusenbango eq $TyusenF7 and $tyusencnt>7){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF8>0){
				if ($CHK_Tyusenbango eq $TyusenF8 and $tyusencnt>8){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF9>0){
				if ($CHK_Tyusenbango eq $TyusenF9 and $tyusencnt>9){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF10>0){
				if ($CHK_Tyusenbango eq $TyusenF10 and $tyusencnt>10){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF11>0){
				if ($CHK_Tyusenbango eq $TyusenF11 and $tyusencnt>11){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF12>0){
				if ($CHK_Tyusenbango eq $TyusenF12 and $tyusencnt>12){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF13>0){
				if ($CHK_Tyusenbango eq $TyusenF13 and $tyusencnt>13){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF14>0){
				if ($CHK_Tyusenbango eq $TyusenF14 and $tyusencnt>14){
					$CHK_chkflg=0;
					last;
				}
			}
			if ($TyusenF15>0){
				if ($CHK_Tyusenbango eq $TyusenF15 and $tyusencnt>15){
					$CHK_chkflg=0;
					last;
				}
			}

			$CHK_chkflg=1;

		}



		last;
	}




}
1;
