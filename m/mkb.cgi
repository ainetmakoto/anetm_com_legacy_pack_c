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
$PCCGINAME_03='mkb.cgi';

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

##ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'ANM_SPDMEMB_MST';	  ##スピードくじオーダーＩＤ値発行ログ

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

require "$PCMOJPATH/SQL/SQL6968.CGI";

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


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>競馬伝レース中です</TITLE>\n";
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


	print "<b><font size=7>競馬伝レース中！</font></b><br>\n";

##前回の競馬伝のレース結果を作成します。


	#現在行われているレースのＩＤを取得します。
	SQL_CHK_3010_KEIBALACEIDDESC1();
	if ($intRet eq 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref->{'KEIBALACEID'};

	       	$WezID = $ref->{'WEZID'};
	       	$BabID = $ref->{'BABID'};
	       	$KyoriID = $ref->{'KYORIID'};

		#そのレースＩＤで、出走した馬をすべて取り出し。
		#走力のポイントで、最終的な順位をつけます。
		#同順はありません。
		#前者とのポイントの差が、0 の場合は、「ハナ」写真判定
		#前者とのポイントの差が、1 の場合は、「クビ」写真判定
		#前者とのポイントの差が、2～3 の場合は、「アタマ」

		splice (@MAILUMANAMOderrnd,0);
		splice (@MAILUMATYPENAMOderrnd,0);
		splice (@MAILUMALVNAMOderrnd,0);
		splice (@MAILUMACONNAMOderrnd,0);
		splice (@MAILUMASUNAMOderrnd,0);
		splice (@MAILUMAKITAISUOderrnd,0);
		splice (@MAILUMAKITAIOZOderrnd,0);
		splice (@MAILUMAKITAIOZ2Oderrnd,0);
		splice (@MAILUMAKITAIOZ3Oderrnd,0);
		splice (@MAILUMAKITAIGPOderrnd,0);
		splice (@MAILUMASOUOderrnd,0);
		splice (@MAILUMAWINOderrnd,0);
		splice (@MAILUMARANDOderrnd,0);


		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_3030_KEIBALACEIDALL();
		$sthm = $sth;
		$r=0;
		$Umajyuni=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;
			$Umajyuni++;			

		       	$UmaID = $ref->{'UMAID'};
		       	$UmatypeID = $ref->{'UMATYPEID'};
		       	$UmalvID = $ref->{'UMALVID'};
		       	$UmaconID = $ref->{'UMACONID'};
		       	$Umakitaisu = $ref->{'UMAKITAISU'};
		       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
		       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umarand = $ref->{'UMARAND'};


		#順位は確定し、順位を更新します
		#順位は、走力降順

			#乱数
			$RndoderID= int(rand 2 )+2;
			$Umarand=$RndoderID;

			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			SQL_UPD_3030_KEIBALACEIDUMAID();


			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_3000_UMAID();
			if ($intRet eq 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaID = $ref->{'UMAID'};
	       			$Umanam = $ref->{'UMANAM'};
			}

			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			splice (@MAILUMANAMOderrnd ,$r,1,$Umanam);
			splice (@MAILUMATYPENAMOderrnd ,$r,1,$Umatypenam);
			splice (@MAILUMALVNAMOderrnd ,$r,1,$Umalvnam);
			splice (@MAILUMACONNAMOderrnd ,$r,1,$Umaconnam);
			splice (@MAILUMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			splice (@MAILUMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			splice (@MAILUMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			splice (@MAILUMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			splice (@MAILUMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			splice (@MAILUMASOUOderrnd ,$r,1,$Umasou);
			splice (@MAILUMAWINOderrnd ,$r,1,$Umawin);
			splice (@MAILUMARANDOderrnd ,$r,1,$Umarand);

		}

		$AllSyussouCount=$r;
		$AllSyussouCount1=$AllSyussouCount+1;

		#配列全体を空のリストにする
		#@UMANAMOderrnd = (); 
		splice (@UMANAMOderrnd,0);
		splice (@UMATYPENAMOderrnd,0);
		splice (@UMALVNAMOderrnd,0);
		splice (@UMACONNAMOderrnd,0);
		splice (@UMASUNAMOderrnd,0);
		splice (@UMAKITAISUOderrnd,0);
		splice (@UMAKITAIOZOderrnd,0);
		splice (@UMAKITAIOZ2Oderrnd,0);
		splice (@UMAKITAIOZ3Oderrnd,0);
		splice (@UMAKITAIGPOderrnd,0);
		splice (@UMASOUOderrnd,0);
		splice (@UMAWINOderrnd,0);
		splice (@UMASOU2Oderrnd,0);
		splice (@UMASOU3Oderrnd,0);
		splice (@UMARANDOderrnd,0);

		SQL_CHK_3030_KEIBALACEIDALLORDERKEIBALACEID();
		$sthm = $sth;
		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

		       	$UmaID = $ref->{'UMAID'};
		       	$UmatypeID = $ref->{'UMATYPEID'};
		       	$UmalvID = $ref->{'UMALVID'};
		       	$UmaconID = $ref->{'UMACONID'};
		       	$Umakitaisu = $ref->{'UMAKITAISU'};
		       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
		       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umajyuni = $ref->{'UMAJYUNI'};
		       	$Umarand = $ref->{'UMARAND'};

			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_3000_UMAID();
			if ($intRet eq 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaID = $ref->{'UMAID'};
	       			$Umanam = $ref->{'UMANAM'};
			}


			#出走場をタイプ名取得します。
			$PistrUMATYPEID = $UmatypeID;
			SQL_CHK_3200_UMATYPEID();
			if ($intRet eq 0){
	       			$Umatypenam = 'くせもの';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmatypeID = $ref->{'UMATYPEID'};
	       			$Umatypenam = $ref->{'UMATYPENAM'};
			}

			#出走場を脚力レベル名取得します。
			$PistrUMALVID = $UmalvID;
			SQL_CHK_3210_UMALVID();
			if ($intRet eq 0){
	       			$Umalvnam = '0';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmalvID = $ref->{'UMALVID'};
	       			$Umalvnam = $ref->{'UMALVNAM'};
			}

			#出走場を体調名取得します。
			$PistrUMACONID = $UmaconID;
			SQL_CHK_3220_UMACONID();
			if ($intRet eq 0){
	       			$Umaconnam = '絶不調';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaconID = $ref->{'UMACONID'};
	       			$Umaconnam = $ref->{'UMACONNAM'};
			}


			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			splice (@UMANAMOderrnd ,$r,1,$Umanam);
			splice (@UMATYPENAMOderrnd ,$r,1,$Umatypenam);
			splice (@UMALVNAMOderrnd ,$r,1,$Umalvnam);
			splice (@UMACONNAMOderrnd ,$r,1,$Umaconnam);
			splice (@UMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			splice (@UMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			splice (@UMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			splice (@UMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			splice (@UMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			splice (@UMASOUOderrnd ,$r,1,$Umasou);
			splice (@UMAWINOderrnd ,$r,1,$Umawin);

			#乱数
			$RndoderID= $Umarand;

			$Umasou3 = $AllSyussouCount1 - $Umajyuni ;
			if ($Umasou3 < 1){
				$Umasou3 = 1;
			}
			#$Umasou3 = $Umasou3 * 3;
			#$Umasou3 = $Umasou3 - $RndoderID;
			#if ($Umasou3 < 1){
			#	$Umasou3 = 1;
			#}

			splice (@UMASOU2Oderrnd ,$r,1, $RndoderID );
			splice (@UMASOU3Oderrnd ,$r,1, $Umasou3 );

			splice (@UMARANDOderrnd ,$r,1, $Umarand );

		}



		#天気名取得します。
		$PistrWEZID = $WezID;
		SQL_CHK_3100_WEZID();
		if ($intRet eq 0){
       			$Weznam = '大荒れ';
		}else{

			$ref = $sth->fetchrow_hashref();
       			$WezID = $ref->{'WEZID'};
       			$Weznam = $ref->{'WEZNAM'};
		}

		#馬場名取得します。
		$PistrBABID = $BabID;
		SQL_CHK_3110_BABID();
		if ($intRet eq 0){
       			$Babnam = 'アスファルト';

		}else{

			$ref = $sth->fetchrow_hashref();
       			$BabID = $ref->{'BABID'};
       			$Babnam = $ref->{'BABNAM'};
		}

		#距離名取得します。
		$PistrKYORIID = $KyoriID;
		SQL_CHK_3120_KYORIID();
		if ($intRet eq 0){

       			$Kyorinam = '1m';
		}else{
			$ref = $sth->fetchrow_hashref();
       			$KyoriID = $ref->{'KYORIID'};
       			$Kyorinam = $ref->{'KYORINAM'};
		}

		#画面上に、ビジュアルで表現するため、JavaScriptを作成します。
		#画面右から左方向へ、ツクル君が走ります。
		#イメージの移動ステップ数は、走力値となります。

		$Keibanam = "第 $KeibalaceID 回レース。 $now";



		$Vtext = "";
##########
##固定ヘッダ

	$Vtext .= "<html>\n";
	$Vtext .= "<head>\n";
	$Vtext .= "<title>バーチャルコネクション：ツクル君のかけっこ！ゲームレース結果のハイライト</title>\n";
	$Vtext .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	$Vtext .= "\n";
	$Vtext .= "<meta name=\"description\" content=\"バーチャルコネクションは、あなたの仕事や病気、人間関係の悩みを解決します。また、競馬ケイバデン,ギャンブル大帝が大人気！、フリーウェア、ツールが満載。\">\n";
	$Vtext .= "<meta name=\"keywords\" content=\"競馬,ケイバデン,ギャンブル大帝,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
	$Vtext .= "\n";
	$Vtext .= "  <style media=\"screen\" type=\"text/css\">\n";
	$Vtext .= "  <!--\n";
	$Vtext .= "body { color: black; font-size: 12px ;}\n";
	$Vtext .= "td { color: black; font-size: 12px ;}\n";
	$Vtext .= "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	$Vtext .= "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	$Vtext .= "  -->\n";
	$Vtext .= "</style>\n";
	$Vtext .= "</head>\n";
	$Vtext .= "<body  bgcolor=\"#FFFFFF\" onLoad=\"Init();\">\n";
	$Vtext .= "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	$Vtext .= "<table >\n";
	$Vtext .= "<tr>\n";
	$Vtext .= " <td>\n";
	##$Vtext .= " <img src=$PCIMAGFILE/ainetm.gif  border=0> \n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td>\n";
	##$Vtext .= "              <a name=\"TOP\"> \n";
	$Vtext .= "  <img src=$PCIMAGFILE/kakekko.gif  border=0><a href=\"http://anetm.com/m/regfad.htm\" ><img src=$PCIMAGFILE/imasuguoubo.gif  border=0></a> \n";
	##$Vtext .= "              </a> \n";
	$Vtext .= " <td>\n";
	$Vtext .= "</tr>\n";
	$Vtext .= "</table >\n";
	$Vtext .= "<table width=600>\n";
	$Vtext .= "<tr>\n";
	$Vtext .= " <td>\n";
	$Vtext .= "<center>\n";
	$Vtext .= "<font size=2 color=#0000FF><b>ツクル君のかけっこ！レース結果のハイライトです。</b></font>\n";
	$Vtext .= "<font size=2 color=#0000FF><b> $Keibanam </b></font><br>\n";
	$Vtext .= "<font size=1 color=#FF0000>※ハイライトのアニメーションは、IE 4.0以上に対応しています。</font><br>\n";
	$Vtext .= "</center>\n";
	$Vtext .= " </td>\n";
	$Vtext .= "</tr>\n";
	$Vtext .= "</table>\n";
	$Vtext .= "\n";



##固定ヘッダ


	$Vtext .= "<FORM name=Form3>\n";
	$Vtext .= "<table width=650 border=1  bgcolor=#FFFFFF bordercolor=#9999FF>\n";
	$Vtext .= "<tr>\n";
	$Vtext .= " <td bgcolor=#9999FF width=100 >\n";
	$Vtext .= "  お天気\n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td bgcolor=#9999FF width=100 >\n";
	$Vtext .= "  馬場\n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td bgcolor=#9999FF width=100 >\n";
	$Vtext .= "  全長\n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td bgcolor=#9999FF width=300 >\n";
	$Vtext .= "  レース状況\n";
	$Vtext .= " </td>\n";
	$Vtext .= "</tr>\n";
	$Vtext .= "<tr>\n";
	$Vtext .= " <td width=100  >\n";
	$Vtext .= "  $Weznam \n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td width=100  >\n";
	$Vtext .= "  $Babnam \n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td width=100  >\n";
	$Vtext .= "  $Kyorinam \n";
	$Vtext .= " </td>\n";
	$Vtext .= " <td width=350  >\n";
	$Vtext .= "  <input type=text name=umalacejyokyo size=80\n";
	$Vtext .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
	$Vtext .= "  >\n";
	$Vtext .= " </td>\n";
	$Vtext .= "</tr>\n";
	$Vtext .= "</table>\n";
	$Vtext .= "</FORM>\n";


$THeight=32*$AllSyussouCount;

	$Vtext .= "<table>\n";
	$Vtext .= "<tr>\n";
	$Vtext .= " <td width=\"710\" height=\"$THeight\">\n";


##馬の数だけループ

	$Vtext .= "<FORM name=Form1>\n";
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		$Vtext .= "\n";
		$Vtext .= "           <DIV ID=\"uma$r\" style=\"position:absolute;visibility:hidden\">\n";
		$Vtext .= "             <img src=\"$PCIMAGFILE/yoseia2.gif\" name=\"umaimg$r\" >$UMANAMOderrnd[$rd]<br>\n";
		$Vtext .= "           </DIV>\n";
		$Vtext .= " <br>\n";
		$Vtext .= " <img src=\"$PCIMAGFILE/sen1.gif\">\n";
		$Vtext .= " <br>\n";
	}
	$Vtext .= "</FORM>\n";


	$Vtext .= " </td>\n";
	$Vtext .= "</tr>\n";
	$Vtext .= "</table>\n";


##馬の数だけループする

	$Vtext .= "      <SCRIPT language=JavaScript>\n";
	$Vtext .= "<!--\n";



$Vtext .= "var ieflg=0;\n";
$Vtext .= "var nsflg=0;\n";
$Vtext .= "var foxflg=0;\n";


$Vtext .= "var ua = window.navigator.userAgent.toLowerCase();\n";
$Vtext .= "    var ver = window.navigator.appVersion.toLowerCase();\n";
$Vtext .= "    var name = 'unknown';\n";
$Vtext .= "\n";
$Vtext .= "    if (ua.indexOf(\"msie\") != -1){\n";
$Vtext .= "        if (ver.indexOf(\"msie 6.\") != -1){\n";
$Vtext .= "            name = 'ie6';\n";
$Vtext .= "        }else if (ver.indexOf(\"msie 7.\") != -1){\n";
$Vtext .= "            name = 'ie7';\n";
$Vtext .= "        }else if (ver.indexOf(\"msie 8.\") != -1){\n";
$Vtext .= "            name = 'ie8';\n";
$Vtext .= "        }else if (ver.indexOf(\"msie 9.\") != -1){\n";
$Vtext .= "            name = 'ie9';\n";
$Vtext .= "        }else if (ver.indexOf(\"msie 10.\") != -1){\n";
$Vtext .= "            name = 'ie10';\n";
$Vtext .= "        }else{\n";
$Vtext .= "            name = 'ie';\n";
$Vtext .= "        }\n";
$Vtext .= "    }else if(ua.indexOf('trident/7') != -1){\n";
$Vtext .= "        name = 'ie11';\n";
$Vtext .= "    }else if (ua.indexOf('chrome') != -1){\n";
$Vtext .= "        name = 'chrome';\n";
$Vtext .= "    }else if (ua.indexOf('safari') != -1){\n";
$Vtext .= "        name = 'safari';\n";
$Vtext .= "    }else if (ua.indexOf('opera') != -1){\n";
$Vtext .= "        name = 'opera';\n";
$Vtext .= "    }else if (ua.indexOf('firefox') != -1){\n";
$Vtext .= "        name = 'firefox';\n";

$Vtext .= "        foxflg =1;\n";

$Vtext .= "    }\n";




	$Vtext .= "umastart_x = new Array($AllSyussouCount);\n";
	$Vtext .= "umastatic_y = new Array($AllSyussouCount);\n";
	$Vtext .= "umastep = new Array($AllSyussouCount);\n";
	$Vtext .= "umalast_x = new Array($AllSyussouCount);\n";
	$Vtext .= "umaposi_x = new Array($AllSyussouCount);\n";
	$Vtext .= "umatimerID = new Array($AllSyussouCount);\n";
	$Vtext .= "\n";
	$Vtext .= "umastep2 = new Array($AllSyussouCount);\n";
	$Vtext .= "umastep3 = new Array($AllSyussouCount);\n";

	$Vtext .= "umadspname = new Array($AllSyussouCount);\n";

	$Vtext .= "\n";
	$Vtext .= "umlacemaxcount = $AllSyussouCount;\n";
	$Vtext .= "umlaceflg = new Array($AllSyussouCount);\n";
	$Vtext .= "umlacecount =0;\n";
	$Vtext .= "umalacejyokyocount =0;\n";
	$Vtext .= "umalacejyokyostanbycount =0;\n";



	$umlaceflgif='';
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		$Vtext .= " umastep2[$r]=$UMASOU2Oderrnd[$rd];\n";
		$Vtext .= " umastep3[$r]=$UMASOU3Oderrnd[$rd];\n";
		$Vtext .= " umadspname[$r]=\"$UMANAMOderrnd[$rd]\";\n";

		if (length($umlaceflgif) eq 0){
			$umlaceflgif .= "umlaceflg[$r] == 1 ";
		}else{
			$umlaceflgif .= " && umlaceflg[$r] == 1 ";
		}

	}





	$Vtext .= "function Init(){\n";
	$Vtext .= "\n";
	$Vtext .= " umastart_finish_Oldx =0;\n";
	$Vtext .= " umastart_finish_OldWrkx =0;\n";
	$Vtext .= "\n";


##馬の数でループ

	$Vtext .= " document.Form3.umalacejyokyo.value = \"まもなくレース開始です。！\";\n";

	$Vtext .= " for (i=1;i< $AllSyussouCount1 ;i++){\n";

	$Vtext .= " umastart_x[i] =600;\n";
	$Vtext .= " umastatic_y[i] = 60+32*i+150;\n";
	$Vtext .= " umastep[i]=2;\n";

	$Vtext .= " umaposi_x[i]= umastart_x[i];\n";
	$Vtext .= " umalast_x[i] = 0;\n";
	$Vtext .= " umlaceflg[i] = 0;\n";


	$Vtext .= " document.getElementsByName(\"uma\"+i+\"jyuni\"])[0].value = \"-\";\n";

	$Vtext .= "   if(document.all){\n";
	$Vtext .= "    umalast_x[i] = 16;\n";
	$Vtext .= "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	$Vtext .= "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	$Vtext .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	$Vtext .= "   }\n";
	$Vtext .= "   if(document.layers){\n";
	$Vtext .= "    umalast_x[i] = 16;\n";
	$Vtext .= "    document.layers[\"uma\"+i].left = umastart_x[i];\n";
	$Vtext .= "    document.layers[\"uma\"+i].ltop = umastatic_y[i];\n";
	$Vtext .= "    document.layers[\"uma\"+i].visibility = 'visible';\n";
	$Vtext .= "   }\n";

	$Vtext .= "   if(document.getElementById){\n";
	$Vtext .= "    umalast_x[i] = 16;\n";


	$Vtext .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	$Vtext .= "if(foxflg==1) {\n";

##// Firefox で効かない $htmlbody .= "document.getElementById(\"uma\"+i).style.visibility = \"visible\";\n";
##// Firefox で表示更新前に位置の更新をしようとすると失敗してスクリプトが停止する $htmlbody .= "document.getElementById(\"uma\"+i).style.left = umastart_x[i];\n";
##// Firefox で表示更新前に位置の更新をしようとすると失敗してスクリプトが停止する $htmlbody .= "document.getElementById(\"uma\"+i).style.top = umastart_y[i];\n";

	##$Vtext .= "document.getElementById(\"uma\"+i).style.visibility = \"visible\";\n";
	##$Vtext .= "document.getElementById(\"uma\"+i).style.left = umastart_x[i];\n";
	##$Vtext .= "document.getElementById(\"uma\"+i).style.top = umastart_y[i];\n";

	$Vtext .= "}else{\n";

	$Vtext .= "document.getElementById(\"uma\"+i).style.visibility = 'visible';\n";
	$Vtext .= "document.getElementById(\"uma\"+i).style.pixelLeft = umastart_x[i];\n";
	$Vtext .= "document.getElementById(\"uma\"+i).style.pixelTop = umastatic_y[i];\n";

	$Vtext .= "}\n";


	##$Vtext .= "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	##$Vtext .= "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	##$Vtext .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";


	$Vtext .= "   }\n";


	$Vtext .= " }\n";
	$Vtext .= " umaMainUmalaceStanby();\n";
	$Vtext .= "\n";
	$Vtext .= "}\n";









	$Vtext .= "function umaMainUmalaceStanby()\n";
	$Vtext .= "{\n";
	$Vtext .= "\n";
	$Vtext .= " umalacejyokyostanbycount++; \n";
	$Vtext .= "  if (umalacejyokyostanbycount == 20 ){\n";
	$Vtext .= "   document.Form3.umalacejyokyo.value = \"皆\様、こんにちは。実況の「ツクル君」です。\";\n";
	$Vtext .= "  }\n";
	$Vtext .= "  if (umalacejyokyostanbycount == 40 ){\n";
	$Vtext .= "   document.Form3.umalacejyokyo.value = \"いったい、どの獣が優勝を手にするのでしょうか・・・\";\n";
	$Vtext .= "  }\n";
	$Vtext .= "  if (umalacejyokyostanbycount == 60 ){\n";
	$Vtext .= "   document.Form3.umalacejyokyo.value = \"さあ、各獣スタンバイＯＫです。\";\n";
	$Vtext .= "  }\n";
	$Vtext .= "  if (umalacejyokyostanbycount == 100 ){\n";
	$Vtext .= "   document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	$Vtext .= "  }\n";
	$Vtext .= "  if (umalacejyokyostanbycount > 120 ){\n";
	$Vtext .= "                 document.Form3.umalacejyokyo.value = \"さあ、各獣一斉にスタートしました！\";\n";
	$Vtext .= "   umaMainUmalace();\n";
	$Vtext .= "  }else{\n";
	$Vtext .= "\n";
	$Vtext .= "                     setTimeout(\"umaMainUmalaceStanby()\", 30);\n";
	$Vtext .= "  }\n";
	$Vtext .= "}\n";
	$Vtext .= "\n";

	$Vtext .= "function umaMainUmalace()\n";
	$Vtext .= "{\n";
	$Vtext .= "\n";
	$Vtext .= " umalacejyokyocount++;\n";
	$Vtext .= " if (umalacejyokyocount == 20 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"\";\n";
	$Vtext .= " }\n";
	$Vtext .= " if (umalacejyokyocount == 40 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"まずは、順調なすべり出しです。\";\n";
	$Vtext .= " }\n";
	$Vtext .= " if (umalacejyokyocount == 60 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"はたして優勝を手にするのはどの獣か？\";\n";
	$Vtext .= " }\n";
	$Vtext .= " if (umalacejyokyocount == 90 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"さあ、一直線のライン上、ゴールめがけて\";\n";
	$Vtext .= " }\n";
	$Vtext .= " if (umalacejyokyocount == 110 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"各獣、賢明に突っ込んでくる！！\";\n";
	$Vtext .= " }\n";
	$Vtext .= " if (umalacejyokyocount == 140 ){\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	$Vtext .= " }\n";
	$Vtext .= "\n";



	$Vtext .= " for (i=1;i< $AllSyussouCount1 ;i++){\n";
	$Vtext .= "\n";
	$Vtext .= "  if (umaposi_x[i] > 0 ){\n";
	$Vtext .= "   if( umaposi_x[i] < 401){\n";
	$Vtext .= "    umaposi_x[i] -= umastep3[i];\n";
	$Vtext .= "   }\n";
	$Vtext .= "  }\n";
	$Vtext .= "\n";
	$Vtext .= "  if (umaposi_x[i] > 400 ){\n";
	$Vtext .= "   if( umaposi_x[i] < 441){\n";
	$Vtext .= "    umaposi_x[i] -= umastep[i];\n";
	$Vtext .= "   }\n";
	$Vtext .= "  }\n";
	$Vtext .= "\n";
	$Vtext .= "  if (umaposi_x[i] > 440){\n";
	$Vtext .= "   if (umaposi_x[i] < 491){\n";
	$Vtext .= "    umaposi_x[i] -= umastep2[i];\n";
	$Vtext .= "   }\n";
	$Vtext .= "  }\n";
	$Vtext .= "\n";
	$Vtext .= "  if (umaposi_x[i] > 490){\n";
	$Vtext .= "   if( umaposi_x[i] < 601){\n";
	$Vtext .= "    umaposi_x[i] -= umastep[i];\n";
	$Vtext .= "   }\n";
	$Vtext .= "  }\n";
	$Vtext .= "\n";
	$Vtext .= "\n";
	$Vtext .= "   if( umaposi_x[i] < umalast_x[i]){\n";
	$Vtext .= "    if (umlaceflg[i] == 0){\n";
	$Vtext .= "     umlaceflg[i] = 1;\n";
	$Vtext .= "     umlacecount++;\n";
	$Vtext .= "     if (umlacecount == 1 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseisinkaa2.gif\";\n";
	$Vtext .= "                                  document.Form3.umalacejyokyo.value = \"１着は、\" + umadspname[i] + \" だ！\";\n";
	$Vtext .= "                                  document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"優勝！！\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount == 2 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiwaraua2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount == 3 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount == 4 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount == 5 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiomoibyokia2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount > 5 ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseinerua2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     if (umlacecount == $AllSyussouCount ){\n";
	$Vtext .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseieimina2.gif\";\n";
	$Vtext .= "     }\n";
	$Vtext .= "     document.getElementsByName(\"uma\"+i+\"jyuni\")[0].value = umlacecount + \"位\";\n";
	$Vtext .= "     if (umlacecount > 1 && umlacecount < 7){\n";
	$Vtext .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 9; \n";
	$Vtext .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$Vtext .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"アタマ差\";\n";
	$Vtext .= "      }\n";
	$Vtext .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 6; \n";
	$Vtext .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$Vtext .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"クビ差\";\n";
	$Vtext .= "      }\n";
	$Vtext .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 3; \n";
	$Vtext .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$Vtext .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"ハナ差\";\n";
	$Vtext .= "      }\n";
	$Vtext .= "     }\n";
	$Vtext .= "     umastart_finish_Oldx = umalacejyokyocount;\n";
	$Vtext .= "    }\n";
	$Vtext .= "\n";
	$Vtext .= "   }\n";
	$Vtext .= "   else{\n";
	$Vtext .= "\n";
	$Vtext .= "    if(document.all){\n";
	$Vtext .= "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";
	$Vtext .= "    }\n";
	$Vtext .= "\n";
	$Vtext .= "    if(document.layers){\n";
	$Vtext .= "     document.layers[\"uma\"+i].left = umaposi_x[i];\n";
	$Vtext .= "    }\n";

	$Vtext .= "   if(document.getElementById){\n";
##	$Vtext .= "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";


	$Vtext .= "if(foxflg==1){\n";
	$Vtext .= "document.getElementById(\"uma\"+i).style.left = umaposi_x[i];\n";
	$Vtext .= "}else{\n";
	$Vtext .= "document.getElementById(\"uma\"+i).style.pixelLeft = umaposi_x[i];\n";
	$Vtext .= "}\n";


	$Vtext .= "   }\n";

	$Vtext .= "\n";
	$Vtext .= "\n";
	$Vtext .= "  }\n";
	$Vtext .= "\n";
	$Vtext .= " }\n";
	$Vtext .= "\n";

	$Vtext .= " if ($umlaceflgif ){\n";
	$Vtext .= "\n";
	$Vtext .= "  document.Form3.umalacejyokyo.value = \"各獣すべてゴールイン！１着は、まばゆい輝きをみせて喜んでいる！\";\n";
	$Vtext .= "\n";
	$Vtext .= " }else{\n";
	$Vtext .= "\n";
	$Vtext .= "  setTimeout(\"umaMainUmalace()\", 30);\n";
	$Vtext .= " }\n";
	$Vtext .= "\n";
	$Vtext .= "\n";
	$Vtext .= "\n";
	$Vtext .= "}\n";
	$Vtext .= "\n";
	$Vtext .= "//-->\n";
	$Vtext .= "</SCRIPT>\n";















	$Vtext .= "<FORM name=Form2>\n";
	$Vtext .= "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF width=600 >\n";
	$Vtext .= "        <tr> \n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  順位\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣名称\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  実績勝ち数\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣タイプ\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣体調\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣脚力\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣オッズ\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "          <td  bgcolor=#9999FF > \n";
	$Vtext .= "  獣備考\n";
	$Vtext .= "          </td>\n";
	$Vtext .= "        </tr>\n";

##馬の数でループ

	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		$Vtext .= "        <tr> \n";
		$Vtext .= "          <td  > \n";
		$Vtext .= "  <input type=text name=uma".$r."jyuni size=4\n";
		$Vtext .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		$Vtext .= "  >\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td  > \n";
		$Vtext .= "  $UMANAMOderrnd[$rd]\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td  align=right > \n";
		$Vtext .= "  $UMAWINOderrnd[$rd] 勝\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td   > \n";
		$Vtext .= "  $UMATYPENAMOderrnd[$rd]\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td   > \n";
		$Vtext .= "  $UMACONNAMOderrnd[$rd]\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td   > \n";
		$Vtext .= "  $UMALVNAMOderrnd[$rd]\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td  align=right  > \n";
		$Vtext .= "  × $UMAKITAIOZ3Oderrnd[$rd] 倍\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "          <td  > \n";
		$Vtext .= "  <input type=text name=\"uma".$r."bikou\" size=8\n";
		$Vtext .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		$Vtext .= "  >\n";
		$Vtext .= "          </td>\n";
		$Vtext .= "        </tr>\n";
	}


	$Vtext .= "      </table>\n";
	$Vtext .= "</FORM>\n";



	$Vtext .= "\n";
	$Vtext .= "<br>\n";
	#$Vtext .= "<hr color=#6633FF>\n";
	$Vtext .= "<a href=\"http://anetm.com/m/\">参加されたい場合は、ユーザールームからログインされて、次のレースへお申\し込みください。</a><br>\n";
	$Vtext .= "<a href=\"http://anetm.com/m/kakekko.htm\">詳しくは、こちらをご覧ください。</a><br>\n";
	$Vtext .= "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	$Vtext .= "<br>\n";
	$Vtext .= "</body>\n";
	$Vtext .= "</html>\n";

##########
		$Vtext2 = $Vtext;

	#発表ページの作成
		$file = "$PCMOJPATH/gyanrank.htm";
		#書きこむ
		#if (!open(OUT,">>$file")) { &error('システムエラー','ファイルを書きこみオープンできません.'); }
		open(OUT,">$file") || die "Busy! : $!\n";
		print OUT "$Vtext2";
		close(OUT);

#	#テーブルに書き込みます。
#	#HTMLデータを改行で分解取得する
#		$Melmagseq=0;
#		$Kseq=0;
#		$Spoint=0;
#
#		$Melmagx = $Vtext;
#
#		$PistrDQKSTR2=$Melmagx;
#		COV_DQKSTR2();
#		$Melmagxz=$PistrDQKSTR2;
#
#		$PistrSINGQSTR2=$Melmagxz;
#		COV_SINGQSTR2();
#		$Melmagxz=$PistrSINGQSTR2;
#
#
#		#&jcode'convert(*Melmagxz, "sjis");
#
#		$TLength=length($Melmagxz);
#
#		$Melmagx="";
#		$EFlg=0;
#		while(1) {
#			$Kseq++;
#			$SStr=substr($Melmagxz,$Spoint,1);
#			$SStr2=substr($Melmagxz,$Spoint,16);
#			$SLength=length($SStr);
#
#			if ($Spoint >= $TLength  ){
#
#				#最期に改行がなければ、改行とみなしレコード追加をする
#				if ($Spoint >= 16){
#					$SStr2=substr($Melmagxz,$Spoint-15,16);
#
#					if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
#					}else{
#						$Melmagseq++;
#
#						#chomp($Melmagx);
#
#						#メールマガジン明細をインサート
#						SQL_INS_3050_KEIBALACEID();
#
#
#						$Melmagx="";
#						$EFlg=1;
#						$Spoint=$Spoint+15;
#
#					}
#
#				}
#
#				last;
#			}
#			$Spoint=$Spoint+$SLength;
#
#
#			if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
#
#				$Melmagseq++;
#
#				#chomp($Melmagx);
#
#				#明細をインサート
#				SQL_INS_3050_KEIBALACEID();
#
#
#				$Melmagx="";
#				$EFlg=1;
#				$Spoint=$Spoint+15;
#
#			}
#
#			if ($EFlg eq 0){
#
#				$Melmagx=$Melmagx.$SStr;
#
#			}
#			$EFlg=0;	
#		
#		}	
		



	##レース結果の更新
	##馬の実績を更新
		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_3030_KEIBALACEIDALL();
		$sthm = $sth;
		$r=0;
		$Umajyuni=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;
			$Umajyuni++;			

		       	$UmaID = $ref->{'UMAID'};
		       	$UmatypeID = $ref->{'UMATYPEID'};
		       	$UmalvID = $ref->{'UMALVID'};
		       	$UmaconID = $ref->{'UMACONID'};
		       	$Umakitaisu = $ref->{'UMAKITAISU'};
		       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
		       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umarand = $ref->{'UMARAND'};

			if ($Umajyuni eq 1){
			#１位の時は、勝ち数がアップ！
				$Umawin++;

				$UmaID1=$UmaID;

				$PistrUMAID = $UmaID;
				SQL_UPD_3000_UMAIDUMAWIN();

			}

			if ($Umajyuni eq 2){
			#２位の時
				$UmaID2=$UmaID;
			}

			##ビリを更新します
			$UmaIDBiri=$UmaID;

			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			SQL_UPD_3030_KEIBALACEIDUMAID();

		}
	#レース結果を更新
	#１位、２位の馬IDをセット
		$UmaID=$UmaID1;
		$UmaID2=$UmaID2;
		$UmaIDBiri=$UmaIDBiri;
		$PistrKEIBALACEID = $KeibalaceID;
		SQL_UPD_3010_KEIBALACEID();


		$Keibasyori = "$Keibanam\n";

		$PistrNUMTOANGO=$KeibalaceID;
		COV_NUMTOANGO();
		$AKEIBAOderID=$PistrNUMTOANGO;


		$MailtypeID = $PCEMAILTYPEID_110;

		$Msubject = "【VCON】ツクル君のかけっこ！結果のお知らせ";
		$Mfrom = $PCEMAIL_R140;


		#自分がかけた馬が当たっているときは、GPをプラス
		#自分がかけた馬がはずれているときは、GPをマイナスします。
		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_3040_KEIBALACEIDALLGROUPKEIBALACEIDMEMBID();
		$sthm = $sth;

		#参加メンバー数
		$SankamembCnt=0;


		while($ref = $sthm->fetchrow_hashref()) {

		#メンバーでグループ化されている

		       	$MembID = $ref->{'MEMBID'};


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

				$Ksanmsg='';

				$BnsKsanmsg='';
				$BnsTopKsanmsg='';
				$Bns2Ksanmsg='';
				$BnsBiriKsanmsg='';
				$BnsCanceKsanmsg='';
				$BnsKeiKsanmsg='';
				$BnsMinusKsanmsg='';

				#さらに、このメンバーIDで、再度抽出します。
				$PistrKEIBALACEID = $KeibalaceID;
				$PistrMEMBID = $MembID;		  
				SQL_CHK_3040_KEIBALACEIDMEMBID();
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
					$GENZANGetgp=0;

					splice (@MAILUMAKITAIGPMEMBOderrnd,0);

					#splice (@MAILUMAKITAIGPMEMBOderrnd,0,1,0);
					#splice (@MAILUMAKITAIGPMEMBOderrnd,1,1,0);
					#splice (@MAILUMAKITAIGPMEMBOderrnd,2,1,0);
					#splice (@MAILUMAKITAIGPMEMBOderrnd,3,1,0);
					#splice (@MAILUMAKITAIGPMEMBOderrnd,4,1,0);
					#splice (@MAILUMAKITAIGPMEMBOderrnd,5,1,0);

					$rUMA=0;
					while(1){

						$rUMA++;
						$rdUMA=$rUMA-1;

						if ($rUMA > $AllSyussouCount){
							last;
						}
						$MAILUMAKITAIGPMEMBOderrnd[$rdUMA] =0;
					}

					$Kenkai='';
##一番人気は？
					#$Kenkai .= "一番人気は $MAILUMANAMOderrnd[0] 。\n";


##本命か？人気の裏をついたのか？
					$Kenkai .= "今回のレースでは、果たして本命がきたのか・・・？\n";
					$Kenkai .= "\n";


					$Kenkai .= "【今回のレース結果の見解】\n";


##倍率が引きあがった！


##ざっくりと
					$Saisyo=$UMASOU2Oderrnd[0]-$UMASOU2Oderrnd[1];
					$Sekkin=$UMASOU3Oderrnd[0]-$UMASOU3Oderrnd[1];

					if ($UMASOU2Oderrnd[0] > 3){
						$Kenkai .= "今回のレースでは、 $MAILUMANAMOderrnd[0] の持ち味が出た結果となった\n";
					}else{
						$Kenkai .= "今回のレースでは、 $MAILUMANAMOderrnd[0] のパフォーマンスに歓声が上がった！\n";
					}

##接近戦か一人勝ちか？
					if ($Saisyo < -2){
						$Kenkai .= "序盤は手間取ったが、";
					}elsif ($Saisyo eq -2){
						$Kenkai .= "立ち上がりではどうかと思われたが、";
					}elsif ($Saisyo eq -1){
						$Kenkai .= "立ち上がりはまずまずと思われたが、";
					}elsif ($Saisyo eq 0){
						$Kenkai .= "上々の立ち上がりで、";
					}elsif ($Saisyo eq 1){
						$Kenkai .= "最高の立ち上がりで、";
					}else{
						$Kenkai .= "無難な立ち上がりで、";
					}

					if ($Sekkin eq 0){
						$Kenkai .= "最高のパフォーマンスをみせつけた。\n";
					}elsif ($Sekkin eq 1){
						$Kenkai .= "最高のパフォーマンスをみせてくれた。\n";
					}elsif ($Sekkin eq 2){
						$Kenkai .= "最高のパフォーマンスだった。\n";
					}elsif ($Sekkin eq 3){
						$Kenkai .= "見事な脚をみせてくれた。\n";
					}elsif ($Sekkin eq 4){
						$Kenkai .= "一人勝ちのレースだった。\n";
					}else{
						$Kenkai .= "接近戦を制した。\n";
					}


					#さらに通知メールの作成をし、配信します。

					
					#ここからは、同じメンバーのみでループ
					##$rmemb=0;
					$sthz = $sth;
					while($ref = $sthz->fetchrow_hashref()) {

					       	$UmaID = $ref->{'UMAID'};
					       	$Umakitaigp = $ref->{'UMAKITAIGP'};

						##$rmemb++;
						##splice (@MAILUMAKITAIGPMEMBOderrnd ,$rmemb,1,$Umakitaigp);

						#レース結果をもとに、かけたメンバーのＧＰが変動します。
						#一旦、自分がかけたＧＰを復元します。

						$PistrKEIBALACEID = $KeibalaceID;
						$PistrUMAID = $UmaID;
						$PistrMEMBID = $MembID;
						SQL_CHK_3040_KEIBALACEIDMEMBIDUMAID();
						if ($intRet eq 0){
						#かけていない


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

							$PistrKEIBALACEID = $KeibalaceID;
							$PistrUMAID = $UmaID;
							SQL_CHK_3030_KEIBALACEIDUMAID();
							if ($intRet eq 0){
							#かけていない

							}elsif ($intRet eq -2){

								print  "$ls_sql1\n";

							}else{

								#レース結果の作成を行います。
								#最終オッズを取得します。
								$ref = $sth->fetchrow_hashref();
								#最大シーケンス番号を取得します。
							       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
							       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
							       	$Umajyuni = $ref->{'UMAJYUNI'};

								$MAILUMAKITAIGPMEMBOderrnd[$Umajyuni-1] = $Umakitaigp;

								#１位か？
								if ($UmaID1 eq $UmaID){

									#$Getgp = $Getgp + $Umakitaigp * $Umakitaioz;
									$Getgp = $Getgp + $Umakitaigp * $Umakitaioz * $Umakitaioz2;

									$Getgp1=$Umakitaigp * $Umakitaioz * $Umakitaioz2;

									$Getgp1Fmt=$Getgp1;
									$Getgp1Fmt=COV_NUMCONMA($Getgp1Fmt);

									$BnsTopKsanmsg .= "★1 位獲得ボーナス計算 \n";
									$BnsTopKsanmsg .= "$Umakitaigp × ".($Umakitaioz * $Umakitaioz2)."\n";
									$BnsTopKsanmsg .= " ＝ ".$Getgp1Fmt."ＧＰ加算\n";


								}else{

									$Bonusflg=0;
##２着でもボーナスがあるか？
									#２位か？
									if ($UmaID2 eq $UmaID){

										$PistrMEMBID=$MembID;
										$PistrGETCOINID=$PCCOINID_2001;
										SQL_CHK_6052_MEMBIDGETCOINID();
										if ($intRet eq 0){
											$Getcoinzannow=0;
										}else{
											$ref = $sth->fetchrow_hashref();
											$Getcoinzannow = $ref->{'GETCOINZANNOW'};
										}

										if ($Getcoinzannow > 0){

	
											$Getgp = $Getgp + $Umakitaigp * $Umakitaioz * $Umakitaioz2;

											$Getgp2=$Umakitaigp * $Umakitaioz * $Umakitaioz2;
			
											##$Coingp=$Umakitaigp * $Umakitaioz * $Umakitaioz2;
											####$Getgp=$Getgp+$Coingp;
	
											##$CoingpFmt=$Getgp2;
											##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

											##$Ksanmsg .= "コイン発動 $CoingpFmt ＧＰ（ 2 着でもボーナス発動）\n";
											##$Ksanmsg .= "かけっこ 2 着でもボーナスチャンスコインで".$CoingpFmt."ＧＰ加算\n";
											$Ksanmsg .= "かけっこ 2 着でもボーナスチャンスコイン発動\n";
		
											$Bns2Ksanmsg .= "●かけっこ 2 着でもボーナスチャンスコイン発動\n";

											$Getgp2Fmt=$Getgp2;
											$Getgp2Fmt=COV_NUMCONMA($Getgp2Fmt);

											$Bns2Ksanmsg .= "★2 位獲得ボーナス計算 \n";
											$Bns2Ksanmsg .= "$Umakitaigp × ".($Umakitaioz * $Umakitaioz2)."\n";
											$Bns2Ksanmsg .= " ＝ ".$Getgp2Fmt."ＧＰ加算\n";



											##コインの残を減らします。
											$PistrMEMBID=$MembID;
											$PistrGETCOINID=$PCCOINID_2001;
											SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW();
		
											$Bonusflg=1;
										}

									}
	

##ビリでもボーナスがあるか？
									#ビリか？
									if ($UmaIDBiri eq $UmaID){

										$PistrMEMBID=$MembID;
										$PistrGETCOINID=$PCCOINID_2002;
										SQL_CHK_6052_MEMBIDGETCOINID();
										if ($intRet eq 0){
											$Getcoinzannow=0;
										}else{
											$ref = $sth->fetchrow_hashref();
											$Getcoinzannow = $ref->{'GETCOINZANNOW'};
										}

										if ($Getcoinzannow > 0){
	


											$Getgp = $Getgp + $Umakitaigp * $Umakitaioz * $Umakitaioz2;


											$GetgpBiri=$Umakitaigp * $Umakitaioz * $Umakitaioz2;
			

											##$Coingp=$Umakitaigp * $Umakitaioz * $Umakitaioz2;
											####$Getgp=$Getgp+$Coingp;
	
											##$CoingpFmt=$Coingp;
											##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

											##$Ksanmsg .= "コイン発動 $CoingpFmt ＧＰ（ビリでもボーナス発動）\n";
											##$Ksanmsg .= "かけっこビリでもボーナスチャンスコインで".$CoingpFmt."ＧＰ加算\n";
											$Ksanmsg .= "かけっこビリでもボーナスチャンスコイン発動\n";

											$BnsBiriKsanmsg .= "●かけっこビリでもボーナスチャンスコイン発動\n";

											$GetgpBiriFmt=$GetgpBiri;
											$GetgpBiriFmt=COV_NUMCONMA($GetgpBiriFmt);

											$BnsBiriKsanmsg .= "★ビリ獲得ボーナス計算 \n";
											$BnsBiriKsanmsg .= "$Umakitaigp × ".($Umakitaioz * $Umakitaioz2)."\n";
											$BnsBiriKsanmsg .= " ＝ ".$GetgpBiriFmt."ＧＰ加算\n";

											##コインの残を減らします。
											$PistrMEMBID=$MembID;
											$PistrGETCOINID=$PCCOINID_2002;
											SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW();
		
											$Bonusflg=1;
										}

									}
	


									if ($Bonusflg eq 0){

										##$Getgp = $Getgp - $Umakitaigp ;
										$GENZANGetgp = $GENZANGetgp - $Umakitaigp ;
										
										if ($Umakitaigp > 0){

											$GetgpMinusFmt=$Umakitaigp;
											$GetgpMinusFmt=COV_NUMCONMA($GetgpMinusFmt);

											$BnsMinusKsanmsg .= " － ".$GetgpMinusFmt."ＧＰ(消費減算)\n";
										}

									}

								}


							}


						}
					}


###さらに、ツクル君のコインを持っていると、発動します！

					if ($Getgp > 0){


						$Ccoin1=0;
						$PistrMEMBID=$MembID;
						$PistrGETCOINID=$PCCOINID_2000;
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
						$PistrGETCOINID=$PCCOINID_2003;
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
						$PistrGETCOINID=$PCCOINID_2004;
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
						$PistrGETCOINID=$PCCOINID_2005;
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

						$PistrMEMBID=$MembID;
						$PistrGETCOINID=$PCCOINID_2006;
						SQL_CHK_6052_MEMBIDGETCOINID();
						if ($intRet eq 0){
							$Getcoinzannow=0;
						}else{
							$ref = $sth->fetchrow_hashref();
							$Getcoinzannow = $ref->{'GETCOINZANNOW'};
						}
						if ($Getcoinzannow > 0){
							$Ccoin1=100;
							$SIYOUGetcoinID=$PistrGETCOINID;
						}

						if ($Ccoin1 > 0){

							##コインの残を減らします。
							$PistrMEMBID=$MembID;
							$PistrGETCOINID=$SIYOUGetcoinID;
							SQL_UPD_6052_GETCOINIDMEMBIDGETCOINZANNOW();


							$GetgpKeiFmt=$Getgp;
							$GetgpKeiFmt=COV_NUMCONMA($GetgpKeiFmt);

							$BnsKeiKsanmsg .= "＋）".$GetgpKeiFmt."ＧＰ獲得\n";


							##$Coingp=$Getgp;
							##$Getgp=$Getgp+$Coingp;
							##$Getgp=$Getgp*$Ccoin1;

							##$GetgpBiri=$Umakitaigp * $Umakitaioz * $Umakitaioz2;
	
							##$CoingpFmt=$Coingp;
							##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

							##$Ksanmsg .= "コイン発動でさらに $CoingpFmt ＧＰ（かけっこ配当".$Ccoin1."倍発動）\n";
							##$Ksanmsg .= "かけっこ配当 ".$Ccoin1." 倍チャンスコインで".$Ccoin1."倍\n";
							$Ksanmsg .= "かけっこ配当 ".$Ccoin1." 倍チャンスコイン発動\n";


							$GetgpCance=$Getgp*$Ccoin1;

							$BnsCanceKsanmsg .= "●かけっこ配当 ".$Ccoin1." 倍チャンスコイン発動\n";

							$GetgpCanceFmt=$GetgpCance;
							$GetgpCanceFmt=COV_NUMCONMA($GetgpCanceFmt);

							$BnsCanceKsanmsg .= "★ボーナス計算 \n";
							$BnsCanceKsanmsg .= "$Getgp GP × $Ccoin1 倍 \n";
							$BnsCanceKsanmsg .= " ＝ ".$GetgpCanceFmt."ＧＰ獲得\n";


							$Getgp=$GetgpCance;


						}else{

							$GetgpKeiFmt=$Getgp;
							$GetgpKeiFmt=COV_NUMCONMA($GetgpKeiFmt);

							$BnsKeiKsanmsg .= "＋）".$GetgpKeiFmt."ＧＰ獲得\n";
						}
					}


					##減算するＧＰをさらに加えます。
					$Getgp=$Getgp+$GENZANGetgp;



$Gpkbn=$PCGPKBNID_03;

					#####$Getgpsum = $Getgp;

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


					#$Vtextcm1=$Vtext;
					#$Vtextcm2=$Vtext2;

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



					$Getgpsum=$Getgpf;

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
						$Mailbody .= "$Hname 様\n";
						#$Mailbody .= "$Kenkai\n";
						#$Mailbody .= "\n";

						#$rUMA=0;
						#while(1){

						#	$rUMA++;
						#	$rdUMA=$rUMA-1;

						#	if ($rUMA > $AllSyussouCount){
						#		last;
						#	}
						#	$Mailbody .= "$rUMA 位 $MAILUMANAMOderrnd[$rdUMA]  × $MAILUMAKITAIOZ3Oderrnd[$rdUMA] 倍\n";
						#}


						$Mailbody .= "\n";

						$rUMA=0;
						while(1){

							$rUMA++;
							$rdUMA=$rUMA-1;

							if ($rUMA > $AllSyussouCount){
								last;
							}
							if ($MAILUMAKITAIGPMEMBOderrnd[$rdUMA] >0 or $rUMA eq 1){
								$Mailbody .= "$rUMA 位 $MAILUMANAMOderrnd[$rdUMA] × $MAILUMAKITAIOZ3Oderrnd[$rdUMA] に $MAILUMAKITAIGPMEMBOderrnd[$rdUMA] GP BET\n";
							}
						}


						$Mailbody .= "\n";
						$Mailbody .= "\n";

						if (length($Ksanmsg) eq 0){
						}else{

							$Mailbody .= "$Ksanmsg\n";
						}



						$GetgpsumFmt=$Getgpsum;
						$GetgpsumFmt=COV_NUMCONMA($GetgpsumFmt);


						if ($Getgpsum > 0){
							$Mailbody .= "\n";
							$Mailbody .= "$GetgpsumFmt GP獲得！\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "※このメールは、上記ＧＰが加算された後に配信されています。\n";
						}elsif ($Getgpsum < 0){
							$Mailbody .= "\n";
							#$Mailbody .= "$GetgpsumFmt GP失った！\n";
							$Mailbody .= "$GetgpsumFmt GPです！\n";
							#$Mailbody .= "\n";
							#$Mailbody .= "※このメールは、上記ＧＰが減算された後に配信されています。\n";
						}else{
							$Mailbody .= "\n";
							$Mailbody .= "GPの増減なし\n";
							#$Mailbody .= "\n";
						}
						$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
						$Mailbody .= "\n";
						$Mailbody .= "$Keibanam 速報！\n";
						$Mailbody .= "バーチャルコネクション\n";
						$Mailbody .= "http://anetm.com/m/i/ \n";

						$TAIHIMailtitle = $Mailtitle;
						$Mailtitle = "VCON ツクル君のかけっこ！";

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

						$Ksanmsg ='';



						$Ksanmsg .= $BnsTopKsanmsg."\n";
						if (length($Bns2Ksanmsg)>0){
							$Ksanmsg .= $Bns2Ksanmsg."\n";
						}
						if (length($BnsBiriKsanmsg)>0){
							$Ksanmsg .= $BnsBiriKsanmsg."\n";
						}

						$Ksanmsg .= $BnsKeiKsanmsg."\n";

						if (length($BnsCanceKsanmsg)>0){
							$Ksanmsg .= $BnsCanceKsanmsg."\n";
						}

						if (length($BnsMinusKsanmsg)>0){
							$Ksanmsg .= "★消費分計算 \n";
							$Ksanmsg .= "はずれた分だけが対象です。 \n";
							$Ksanmsg .= $BnsMinusKsanmsg."\n";
						}

						$Mailbody ='';

						$Mailbody .= "\n";
						$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
						$Mailbody .= "バーチャルコネクション  の「ツクル君のかけっこ！」のお知らせです。\n";
						$Mailbody .= "   ∧       $Keibanam\n";
						$Mailbody .= " < ●))彡    \n";
						$Mailbody .= " mm====     Home:   http://anetm.com/m/gyan.htm \n";
						$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」 \n";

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
						$Mailbody .= "こんにちは！「ツクル君のかけっこ！」ご参加、ありがとうございます。\n";
						$Mailbody .= "さて、ツクル君から 「レース結果」のお知らせです。\n";
						$Mailbody .= "\n";
						$Mailbody .= "下記のURLをクリックしてください。（レース結果のハイライトがみれます。）\n";
						$Mailbody .= "※レース結果のハイライトアニメーションは、 IE 4.0以上 に対応しています。\n";
						$Mailbody .= "ご了承ください。\n";
						$Mailbody .= "\n";
						$Mailbody .= "$PCSSL_20/$PCCGINAME_00?yID=$sec$mon&o=$AKEIBAOderID&SC=GN&x=$sec \n";




						$Mailbody .= "$Kenkai\n";
						$Mailbody .= "\n";
						$Mailbody .= "今回のレース $Keibanam の\n";
						$Mailbody .= "着順と、獣名称、獣オッズは、以下のとおりです。\n";
						$Mailbody .= "\n";

						$rUMA=0;
						while(1){

							$rUMA++;
							$rdUMA=$rUMA-1;

							if ($rUMA > $AllSyussouCount){
								last;
							}
							$Mailbody .= "$rUMA 位 $MAILUMANAMOderrnd[$rdUMA]  × $MAILUMAKITAIOZ3Oderrnd[$rdUMA] 倍\n";
						}


						$Mailbody .= "\n";
						$Mailbody .= "\n";
						$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
						$Mailbody .= "● $Hname 様 は、\n";
						$Mailbody .= "   以下の獣名称に、かけられていました。\n";
						$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Mailbody .= "\n";

						$rUMA=0;
						while(1){

							$rUMA++;
							$rdUMA=$rUMA-1;

							if ($rUMA > $AllSyussouCount){
								last;
							}
							$Mailbody .= "$rUMA 位 $MAILUMANAMOderrnd[$rdUMA] に $MAILUMAKITAIGPMEMBOderrnd[$rdUMA] ＧＰかけていました。\n";
						}


						$Mailbody .= "\n";
						$Mailbody .= "\n";

						if (length($Ksanmsg) eq 0){
						}else{

							$Mailbody .= "$Ksanmsg\n";
						}

						$GetgpsumFmt=$Getgpsum;
						$GetgpsumFmt=COV_NUMCONMA($GetgpsumFmt);

						if ($Getgpsum > 0){
							$Mailbody .= "\n";
							$Mailbody .= "$Hname 様は 合計で $GetgpsumFmt ＧＰ獲得なされました。\n";
							$Mailbody .= "\n";
							$Mailbody .= "※このメールは、上記ＧＰが加算された後に配信されています。\n";
						}elsif ($Getgpsum < 0){
							$Mailbody .= "\n";
							##$Mailbody .= "$Hname 様は 合計で $GetgpsumFmt ＧＰ失ってしまいました。\n";
							$Mailbody .= "$Hname 様は 合計で $GetgpsumFmt ＧＰです。\n";
							$Mailbody .= "\n";
							$Mailbody .= "※このメールは、上記ＧＰが減算された後に配信されています。\n";
						}else{
							$Mailbody .= "\n";
							$Mailbody .= "$Hname 様は 合計でＧＰの増減はありませんでした。\n";
							$Mailbody .= "\n";
						}
						$Mailbody .= "\n";
						$Mailbody .= "$Vtextcm1\n";
						$Mailbody .= "\n";
						$Mailbody .= "このメールは、ツクル君のかけっこ！へ今回参加された方に、\n";
						$Mailbody .= "配信されています。\n";
						$Mailbody .= "※参加していない場合は、配信対象となりません。\n";
						$Mailbody .= "\n";
						$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
						$Mailbody .= "\n";
						$Mailbody .= "最後までみてくれて、ありがとう。\n";
						$Mailbody .= "それでは、また。\n";
						$Mailbody .= "\n";
						$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
						$Mailbody .= "発行元：バーチャルコネクション\n";
						$Mailbody .= "発行責任者：鶴丸\n";
						$Mailbody .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
						$Mailbody .= "お問い合わせ: http://anetm.com/m/info.htm\n";
						$Mailbody .= "\n";
						$Mailbody .= "このメールは、アイネットマコトを利用して発行しています。\n";
						$Mailbody .= "お得なサービスがいっぱい！( http://anetm.com/m/ )\n";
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



				}


			}
		}
	}







##次回の競馬伝の準備を行います。



	#まず、レースIDを採番します。
	#採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
	SQL_CHK_3020_ALL();


	if ($intRet eq 0){

		$KeibalaceID = 1;
		#すばやく更新
		SQL_INS_3020_KEIBALACEID();

	}
	else {


		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$MaxkeibalaceID = $ref->{'KEIBALACEID'};
		$MaxkeibalaceID = $MaxkeibalaceID + 1;

		$KeibalaceID = $MaxkeibalaceID;
		#すばやく更新
		SQL_UPD_3020_KEIBALACEID();

	}	
	

	#レースのオーダーを追加します。
	$PistrKEIBALACEID = $KeibalaceID;
	if ($intRet eq 0){
	#レースのオーダーを追加します。

		#デフォルト
		$UmaID=0;
		$UmaID2=0;

		#配列全体を空のリストにする
		#@WEZOderrnd = (); 
		splice (@WEZOderrnd,0);

		$WEZsthkeisairr=0;

		SQL_CHK_3100_WEZIDALLORDERWEZID();
		$sthkeisai = $sth;


		while($ref = $sthkeisai->fetchrow_hashref()) {

		       	$VWezID = $ref->{'WEZID'};
			
			$WEZsthkeisairr++;
			splice (@WEZOderrnd ,$WEZsthkeisairr,1,$VWezID);


		}


		#馬場
		#配列全体を空のリストにする
		#@BABOderrnd = (); 
		splice (@BABOderrnd,0);

		$BABsthkeisairr=0;

		SQL_CHK_3110_BABIDALLORDERBABID();
		$sthkeisai = $sth;


		while($ref = $sthkeisai->fetchrow_hashref()) {

		       	$VBabID = $ref->{'BABID'};
			
			$BABsthkeisairr++;
			splice (@BABOderrnd ,$BABsthkeisairr,1,$VBabID);


		}

		#距離
		#配列全体を空のリストにする
		#@KYORIOderrnd = (); 
		splice (@KYORIOderrnd,0);

		$KYORIsthkeisairr=0;

		SQL_CHK_3120_KYORIIDALLORDERKYORIID();
		$sthkeisai = $sth;


		while($ref = $sthkeisai->fetchrow_hashref()) {

		       	$VKyoriID = $ref->{'KYORIID'};

			$KYORIsthkeisairr++;
			splice (@KYORIOderrnd ,$KYORIsthkeisairr,1,$VKyoriID);


		}


		#乱数
		$RndoderID= int(rand $WEZsthkeisairr);
		$WezID=$WEZOderrnd[$RndoderID];

		#乱数
		$RndoderID= int(rand $BABsthkeisairr);
		$BabID=$BABOderrnd[$RndoderID];

		#乱数
		$RndoderID= int(rand $KYORIsthkeisairr);
		$KyoriID=$KYORIOderrnd[$RndoderID];


		$Keibanam = "第 $KeibalaceID 回レース($now)";


		SQL_INS_3010_KEIBALACEID();


	}else{
	#ありえないエラー

		$InputErrMsg1 = "レースのオーダーを追加できません。";
		DSP_INPUTERRMSG();

	}

	#馬の体調
	#配列全体を空のリストにする
	#@UMACONOderrnd = (); 
	splice (@UMACONOderrnd,0);

	$UMACONsthkeisairr=0;
	SQL_CHK_3220_UMACONIDALLORDERUMACONID();
	$sthkeisai = $sth;


	while($ref = $sthkeisai->fetchrow_hashref()) {

	       	$VUmaconID = $ref->{'UMACONID'};
		
		$UMACONsthkeisairr++;
		splice (@UMACONOderrnd ,$UMACONsthkeisairr,1,$VUmaconID);


	}



	#出走場を取得します。
	#さらに、出走場も追加します。（６頭まで）
	#ビッグレースのときは、（１２頭まで）
	#配列全体を空のリストにする
	#@UMAOderrnd = (); 
	splice (@UMAOderrnd,0);

	$UMAsthkeisairr=0;

	SQL_CHK_3000_UMAIDALLORDERUMAID();
	$sthkeisai = $sth;


	while($ref = $sthkeisai->fetchrow_hashref()) {

	       	$VUmaID = $ref->{'UMAID'};
		
		$UMAsthkeisairr++;
		splice (@UMAOderrnd ,$UMAsthkeisairr,1,$VUmaID);


	}


#MAX

	if ($hour eq '21' or $hour eq '12' ){
		$MaxUmasu=8;
	}else{
		$MaxUmasu=6;
	}



	$r=0;
	$roopr=0;
	while(1){

		#乱数
		$RndoderID= int(rand $UMAsthkeisairr);
		$UmaID=$UMAOderrnd[$RndoderID];

		$PistrKEIBALACEID = $KeibalaceID;
		$PistrUMAID = $UmaID;
		SQL_CHK_3030_KEIBALACEIDUMAID();
		if ($intRet eq 0){

			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_3000_UMAID();
			if ($intRet eq 0){

			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaID = $ref->{'UMAID'};
	       			$Umanam = $ref->{'UMANAM'};
	       			$Umawin = $ref->{'UMAWIN'};
	       			$UmatypeID = $ref->{'UMATYPEID'};
	       			$UmalvID = $ref->{'UMALVID'};

				#乱数（馬の体調）
				$RndoderID= int(rand $UMACONsthkeisairr);
				$UmaconID = $UMACONOderrnd[$RndoderID];

				#デフォルト
				$Umajyuni=0;
				$Umakitaisu=0;
				$Umakitaioz=1;
				$Umakitaioz2=1;
				$Umakitaigp=0;
				$Umasou=1;

				#走力を算出します。

				$PistrWEZID = $WezID;
				$PistrBABID = $BabID;
				$PistrKYORIID = $KyoriID;
				$PistrUMATYPEID = $UmatypeID;
				$PistrUMALVID = $UmalvID;
				$PistrUMACONID = $UmaconID;
				SQL_CHK_3300_WEZIDBABIDKYORIIDUMATYPEIDUMALVIDUMACONID();
				if ($intRet eq 0){

					#乱数（馬の走力のプラス乱数値）
					$UmasouRand = int(rand 3);
					$Umasouplus = 1;

					$Umasou = $Umasou + $Umasouplus + $UmasouRand;

					$Umakitaioz = $Umakitaioz + (3 - $UmasouRand) ;

					#$Umaoz2Rand = int(rand 2);
					#$Umaoz2Rand = int(rand 64);
					#$Umaoz2Rand = int(rand 3);
					$Umaoz2Rand = int(rand 4);
					if ($Umaoz2Rand eq 1){
					#６４分の１の確率で、ビッグボーナスチャンス！

						$Umakitaioz2Rand = int(rand $MaxUmasu);
						$Umakitaioz2Rand++;
						$Umakitaioz2 = $Umakitaioz2Rand;
					}

					#出走場を追加します。
					SQL_INS_3030_KEIBALACEIDUMAID();

					print "エラー  $query<br>\n";

					$r++;
					if ($r >= $MaxUmasu){
					#出走場の上限を超えたら、抜けます。

						last;
					}
				}elsif ($intRet eq -2){

					print "エラー  $ls_sql1<br>\n";

				}else{


				#走力を取得して、設定
				#さらに、走力のポイントに丸秘ポイントをランダムにつけます。
				#乱数値は、1～5

					#乱数（馬の走力のプラス乱数値）
					$UmasouRand = int(rand 3);

					$ref = $sth->fetchrow_hashref();
		       			$Umasouplus = $ref->{'UMASOUPLUS'};

					$Umasou = $Umasou + $Umasouplus + $UmasouRand;

					$Umakitaioz = $Umakitaioz + (3 - $UmasouRand) ;

					#$Umaoz2Rand = int(rand 2);
					#$Umaoz2Rand = int(rand 64);
					#$Umaoz2Rand = int(rand 3);
					$Umaoz2Rand = int(rand 4);
					if ($Umaoz2Rand eq 1){
					#６４分の１の確率で、ビッグボーナスチャンス！

						$Umakitaioz2Rand = int(rand $MaxUmasu);
						$Umakitaioz2Rand++;
						$Umakitaioz2 = $Umakitaioz2Rand;
					}


					#出走場を追加します。
					SQL_INS_3030_KEIBALACEIDUMAID();

					$r++;
					#if ($r > 5){
					if ($r >= $MaxUmasu){
					#出走場の上限を超えたら、抜けます。

						last;
					}

				}

			}

		}else{

			print "エラー  $ls_sql1<br>\n";

		}

		#無限ループに陥らないようにする
		$roopr++;
		if ($roopr >500){
			last;
		}

	}

	#過去１０回前のログを削除します
	$DELKeibalaceID = $KeibalaceID-10;
	#削除を実行します。
	$PistrKEIBALACEID = $DELKeibalaceID;
	SQL_DEL_3040_KEIBALACEIDOLD();
	print "実行ＳＱＬ文：<br>$query<br>\n";
	print "$DELKeibalaceID 回以前 ログの物理削除実行 完了！ <br>\n";

###################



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


	$Mailtitle = "【MK $SankamembCnt 件参加】 $now 現在のanetm.com";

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
	$Mailbody .= "$DELKeibalaceID 回以前のログは削除されました。\n";
	$Mailbody .= "\n";
	$Mailbody .= "ツクル君の獣競争ゲームレース処理を実施しました。\n";
	$Mailbody .= "以下は、詳細\n";
	$Mailbody .= "$Keibasyori\n";
	$Mailbody .= "こんにちは！「ツクル君の獣競争ゲーム」ご参加、ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "さて、ツクル君から 「ツクル君の獣競争ゲーム結果」のお知らせです。\n";
	$Mailbody .= "\n";
	$Mailbody .= "下記のURLをクリックしてください。（レース結果のハイライトがみれます。）\n";
	$Mailbody .= "※レース結果のハイライトアニメーションは、 IE 4.0以上 に対応しています。\n";
	$Mailbody .= "ご了承ください。\n";
	$Mailbody .= "\n";
	$Mailbody .= "$PCSSL_20/$PCCGINAME_00?yID=$sec$mon&o=$AKEIBAOderID&SC=GN&x=$sec \n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "今回のレース $Keibanam の\n";
	$Mailbody .= "着順と、獣名称、獣オッズは、以下のとおりです。\n";
	$Mailbody .= "\n";

	$rUMA=0;
	while(1){

		$rUMA++;
		$rdUMA=$rUMA-1;

		if ($rUMA > $AllSyussouCount){
			last;
		}
		$Mailbody .= "$rUMA 位 $MAILUMANAMOderrnd[$rdUMA]  × $MAILUMAKITAIOZOderrnd[$rdUMA] 倍 × $MAILUMAKITAIOZ2Oderrnd[$rdUMA] 倍\n";

	}

	$Mailbody .= "\n";
	$Mailbody .= "\n";


	&jcode'convert(*Mailbody, "jis");


	print MAIL "$Mailbody\n";

	close(MAIL);

	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"7\">競馬伝レースが完了</font></b></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</HTML>\n";

exit;
