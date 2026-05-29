<?php

//!/usr/local/bin/perl
////////////////////////////////////////////////////////////////////////////////////
//  メニュー表\示  2000.04.10
//
//	引数 IN   なし
//	引数 OUT  $intRet
//	
//	備考  stock list.htm
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////




//ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='p.cgi';
$PCCGINAME_03='s2.cgi';
$PCCGINAME_04='p2.cgi';
$PCCGINAME_05='z2.cgi';
$PCCGINAME_06='s3.cgi';


//////マスタ関連　１０００、６２００～６６００
$PCTABLE_1000 = 'ANM_OSTS_MST';  ////オーダーステータスマスタ	


//問題集
$PCTABLE_2010 = 'VCQ_QATXT_MST';	
$PCTABLE_2020 = 'VCQ_WEBSEL_MST';	
$PCTABLE_2030 = 'VCQ_WEBSEL_TKY';	
$PCTABLE_2040 = 'VCQ_USRANS_LOG';	
$PCTABLE_2080 = 'VCQ_SQT_MST';	
$PCTABLE_2090 = 'VCQ_SST_MST';	
$PCTABLE_2100 = 'VCQ_SKT_MST';	
$PCTABLE_2105 = 'VCQ_SEC_MST';  ////セクションマスタ	


//競馬伝（３０００番台）
$PCTABLE_3000 = 'ANM_UMA_KHN';  ////馬マスタ
$PCTABLE_3010 = 'ANM_KEIBALACE_KHN';  ////競馬伝（ギャンブル大帝）レース基本テーブル（レース結果）
$PCTABLE_3020 = 'ANM_KEIBALACEID_MST';  ////競馬伝（ギャンブル大帝）次のレースIDＩＤ値情報（１レコードのみ）
$PCTABLE_3030 = 'ANM_KEIBALACE_LOG';  ////競馬伝（ギャンブル大帝）レース基本テーブル（レース結果）
$PCTABLE_3040 = 'ANM_KEIBALACE_MOZ';  ////競馬伝（ギャンブル大帝）レース基本テーブル（メンバーのかけた馬）明細
$PCTABLE_3050 = 'ANM_KEIBALACE_MSI';  ////競馬伝（ギャンブル大帝）レース結果テーブル(JavaScriptの記録）
$PCTABLE_3100 = 'ANM_WEZ_MST';  ////お天気マスタ
$PCTABLE_3110 = 'ANM_BAB_MST';  ////馬場マスタ
$PCTABLE_3120 = 'ANM_KYORI_MST';  ////距離マスタ
$PCTABLE_3200 = 'ANM_UMATYPE_MST';  ////馬タイプマスタ
$PCTABLE_3210 = 'ANM_UMALV_MST';  ////馬脚力マスタ
$PCTABLE_3220 = 'ANM_UMACON_MST';  ////馬体調マスタ
$PCTABLE_3300 = 'ANM_UMASOU_MST';  ////馬走力マスタ

//ツクル君のメールでビンゴ（３４００番台）
$PCTABLE_3410 = 'ANM_BINGO_KHN';  ////ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3420 = 'ANM_BINGOID_MST';  ////ツクル君のメールでビンゴ次のレースIDＩＤ値情報（１レコードのみ）
$PCTABLE_3430 = 'ANM_BINGO_MKH';  ////ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細
$PCTABLE_3440 = 'ANM_BINGO_MOZ';  ////ツクル君のメールでビンゴ基本テーブル（メンバーのかけた番号）明細

//システム系

//システムマスタ
$PCTABLE_5010 = 'ANM_VC_SYS';	





$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ////仮ユーザー基本


$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ////ユーザー基本
$PCTABLE_6012 = 'ANM_MEMB_LOC';	  ////ユーザー基本
$PCTABLE_6013 = 'ANM_MEMB_ADP';	  ////ユーザー基本

$PCTABLE_6017 = 'ANM_MEMB_MGZ';  //////マガジン購読マスタ
$PCTABLE_6020 = 'ANM_MEMBID_MST';  ////次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'ANM_EMAIL_MGZ';  //////マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ////ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ////最新メッセージマスタ

$PCTABLE_6066 = 'ANM_MEMBEMAIL_NGS';	  ////宛名不明ログ
$PCTABLE_6067 = 'ANM_EMAIL_NGS';	  ////宛名不明ログ（フリー）

$PCTABLE_6071 = 'ANM_ODERID_MST';	  ////ポイント変換オーダーテーブル（オーダーID採番用１レコード）

////メールフレンド系
$PCTABLE_6080 = 'ANM_MFMEMB_KHN';	  ////メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_6081 = 'ANM_MFMEMB_MSI';	  ////メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）
$PCTABLE_6082 = 'ANM_MFMEMB_TOS';	  ////メールフレンドオーダーテーブル（相手メンバー明細）
//$PCTABLE_6083 = 'ANM_MFMEMB_KEN';	  ////メールフレンドオーダーテーブル（自分の情報公開限定）
$PCTABLE_6085 = 'ANM_MFODERID_MST';	  ////メールフレンドオーダーテーブル（オーダーID採番用１レコード）

////育てゲーム（６０００番台）
$PCTABLE_6100 = 'SOG_SOG_KHN';	  ////キャラクター基本
$PCTABLE_6120 = 'SOG_SOG_EVN';	  ////イベントログ
//////////////////$PCTABLE_6130 = 'SOG_EVENT_MST';  ////イベントマスタ
$PCTABLE_6140 = 'SOG_SOG_MSG';	  ////最新メッセージマスタ
$PCTABLE_6150 = 'SOG_MEMB_MSG';	  ////最新メッセージマスタ（メンバーごと）

////デベロッパーツール系
$PCTABLE_6180 = 'ANM_DTMEMB_KHN';	  ////デベロッパーツールオーダーテーブル（自分の情報基本）
$PCTABLE_6181 = 'ANM_DTMEMB_MSI';	  ////デベロッパーツールオーダーテーブル（自分の情報基本メッセージ明細）
//$PCTABLE_6182 = 'ANM_DTMEMB_TOS';	  ////デベロッパーツールオーダーテーブル（相手メンバー明細）
//$PCTABLE_6183 = 'ANM_DTMEMB_KEN';	  ////デベロッパーツールオーダーテーブル（自分の情報公開限定）
$PCTABLE_6185 = 'ANM_DTODERID_MST';	  ////デベロッパーツールオーダーテーブル（オーダーID採番用１レコード）

//広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ////広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ////広告とメッセージマスタ（メッセージ）




//////マスタ関連　１０００、６２００～６６００
$PCTABLE_6250 = 'ANM_NENDAI_MST';  ////年代マスタ
$PCTABLE_6260 = 'ANM_KOSEI_MST';  ////個性マスタ
$PCTABLE_6310 = 'ANM_SEX_MST';  ////性別マスタ
$PCTABLE_6320 = 'ANM_BRD_MST';  ////血液型マスタ
$PCTABLE_6330 = 'ANM_ADRKEN_MST';  ////都道府県マスタ
$PCTABLE_6340 = 'ANM_AR_MST';  ////エリアマスタ
$PCTABLE_6350 = 'ANM_JYUSYO_MST';  ////市町村郡マスタ
$PCTABLE_6360 = 'ANM_ARADRKENJYUSYO_MST';  ////エリア・都道府県・市町村郡マスタ

$PCTABLE_6380 = 'ANM_MONTH_MST';  ////月マスタ
$PCTABLE_6390 = 'ANM_DAY_MST';  ////日マスタ
$PCTABLE_6400 = 'ANM_SYOKU_MST';  ////職業マスタ
$PCTABLE_6410 = 'ANM_JANRU_MST';  ////ジャンルマスタ
$PCTABLE_6411 = 'ANM_DTJANRU_MST';  ////ジャンルマスタ（デベロッパーツール）
$PCTABLE_6412 = 'ANM_ADJANRU_MST';  ////ジャンルマスタ（広告）
$PCTABLE_6470 = 'ANM_RANK_MST';  ////ＲＡＮＫマスタ
$PCTABLE_6480 = 'ANM_MAILTYPE_MST';  ////Ｅメールタイプマスタ

$PCTABLE_6540 = 'ANM_YEAR_MST';  ////西暦年マスタ


$PCTABLE_6662 = 'ANM_CLKMGZ_MST';	  ////マガジンメッセージマスタ



////メールマガジン
$PCTABLE_6910 = 'ANM_MGZ_KHN';	  ////メールマガジン基本
$PCTABLE_6914 = 'ANM_MGZ_IMG';  //////メールマガジンイメージ
$PCTABLE_6915 = 'ANM_MGZ_SET';  //////メールマガジン説明
$PCTABLE_6920 = 'ANM_MGZID_MST';  ////次のメンバーＩＤの最大値（１レコードマスタ）
$PCTABLE_6930 = 'ANM_MGZ_DMD';  //////メールマガジン配信記録（予約情報と実績情報）
$PCTABLE_6931 = 'ANM_MGZ_DMS';  //////メールマガジン内容（この情報は、毎回初期化されます）


////ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'ANM_SPDMEMB_MST';	  ////スピードくじオーダーＩＤ値発行ログ


////ＧＰランキング交換テーブル
$PCTABLE_6970 = 'ANM_GPODERID_MSI';	  ////ＧＰランキング交換テーブル情報明細






//WEB問題集
$PCTABLE_8010 = 'WEB_QATXT_MST';	//選択問題
$PCTABLE_8020 = 'WEB_WEBSEL_MST';	//選択問題
$PCTABLE_8030 = 'WEB_WEBSEL_TKY';	//選択問題
$PCTABLE_8040 = 'WEB_USRANS_LOG';	//選択問題
$PCTABLE_8080 = 'WEB_SQT_MST';	//選択問題
$PCTABLE_8090 = 'WEB_SST_MST';	//選択問題
$PCTABLE_8100 = 'WEB_SKT_MST';	//選択問題

//WEBメールマガジン
$PCTABLE_9020 = 'WEB_MGTEST_MST';	//選択問題




//////スピードプロモーションから
$PCTABLE_ADP6010 = 'ADP_MEMB_KHN';  ////スピードプロモーションメンバー基本
$PCTABLE_ADP6019 = 'ADP_MEMB_SVS';  //////サービス利用マスタ
//広告とメッセージマスタ
$PCTABLE_ADP6190 = 'ADP_ADCONT_MST';  ////広告とメッセージマスタ
$PCTABLE_ADP6191 = 'ADP_ADCONT_MSI';  ////広告とメッセージマスタ（メッセージ）






$PCMAKWEBTEST_SEL='21333777';  //WEB選択問題のオーナー番号は、固定

//マガジンＩＤ
$PCMGZID_01 = '1';	//厳選サンプルツール集
$PCMGZID_02 = '2';	//ツクル君の独り言

$PCMGZID_03 = '3';	//VCON NEWS バーチャルコネクション会報誌（必須）
$PCMGZID_04 = '4';	//VCON NEWS バーチャルコネクション会報誌i-mode（必須）

//ウェブテスト
$PCWEB_SAN = 2000000;	//参加;
$PCWEB_SEI = 8000000;	//正解;


//スーパードメイン共通
//アクセスログ
$PCTABLE_S700 = 'PUB_ACS_LOG';	

////ドロップダウン入力項目
$PCASBTYPE_100 = '100';		//未設定
$PCOPTTYPE_100 = '100';		//未設定

////性別入力項目
$PCSEXID_110 = '110';		//男性
$PCSEXID_120 = '120';		//女性



//紹介ＩＤ
$PCSYID_10 = '10';	//あそびユーザー;
$PCSYID_20 = '20';	//;
$PCSYID_99 = '99';	//紹介者なし;


//媒体ＩＤ
$PCNETID_01 = '1';	//サイト
$PCNETID_02 = '2';	//めるまが


//ＤＭ許諾ＩＤ
$PCDMNOTID_00 = '0';	//しない
$PCDMNOTID_01 = '1';	//する




//新型メールアドレス設定////送信者、BCCは、logへ
$PCEMAIL_L100 = 'log@anetm.com';
$PCEMAIL_R100 = 'info@anetm.com';
$PCEMAIL_R110 = 'reg@anetm.com';
$PCEMAIL_R130 = 'game@anetm.com';
$PCEMAIL_R140 = 'tukuru@anetm.com';
$PCEMAIL_R510 = 'netcon@anetm.com';
$PCEMAIL_S100 = 'system@anetm.com';
$PCEMAIL_S200 = 'sysman@anetm.com';
$PCEMAIL_S300 = 'syserr@anetm.com';

$PCEMAIL_V100 = 'makorindev@docomo.ne.jp';

$PCEMAIL_X100 = 'makorin@anetm.com';



//環境(IMODE)
$PCKANKYO_00 = '0';	//ＰＣ環境(HTML)
$PCKANKYO_10 = '10';	//i-mode(HTML)
$PCKANKYO_20 = '20';	//J-skyweb(MML)
$PCKANKYO_40 = '40';	//Ezweb→au,kddi,(HDML)

$PCKANKYONAM_00 = 'ＰＣ';	//ＰＣ環境(HTML)
$PCKANKYONAM_10 = 'i-mode';	//i-mode(HTML)
$PCKANKYONAM_20 = 'J-sky';	//J-skyweb(MML)
$PCKANKYONAM_40 = 'Ezweb';	//Ezweb→au,kddi,(HDML)

//ポイント減算(マスタに情報を持つようになりました）
//////////$PCOVP_10 = '10';	//掲示板への書き込み減算
//////////$PCOVP_20 = '1';	//メッセージを読む減算
//////////$PCOVP_30 = '5';	//メッセージへの減算

//ランキングソートＩＤ  
$PCRANKID_00 = '0';	//ＴＯＰ（トップ）
$PCRANKID_01 = '1';	//ＷＲＳ（ワースト）


//ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	//有効
$PCMEMBSTS_30 = '30';	//解約
$PCMEMBSTS_40 = '40';	//停止

//ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	//有効
$PCUSERSTS_30 = '30';	//解約
$PCUSERSTS_40 = '40';	//停止


//オーダーステータス
$PCODERSTS_10 = '10';	//問い合わせ
$PCODERSTS_31 = '31';	//入金確認待ち
$PCODERSTS_32 = '32';	//入金確認完了
$PCODERSTS_50 = '50';	//掲載準備中
$PCODERSTS_52 = '52';	//限定掲載準備中
$PCODERSTS_60 = '60';	//掲載中
$PCODERSTS_62 = '62';	//限定掲載中
$PCODERSTS_80 = '80';	//完了
$PCODERSTS_91 = '91';	//キャンセル

//Ｅメール形式区分ＩＤ
$PCEMAILTYPEID_110 = '110';	//テキスト形式
$PCEMAILTYPEID_120 = '120';	//ＨＴＭＬ形式

////実績テーブル専用（MOSTS)・・・テーブルは CMS_CLK_MST , MCL_ODER_KHN
//請求フラグ
$PCMOFLG_01 = '1';	//未払い分、未払い金額
$PCMOFLG_02 = '2';	//請求中
////////////////////////////////$PCMOFLG_03 = '3';	//請求手続き
$PCMOFLG_04 = '4';	//支払い済み
$PCMOFLG_05 = '5';	//キャンセル


//管理者ユーザーＩＤ
$PCSYSTEMUSER_10 = '0000000S';  //サンプル
//$PCSYSTEMUSER_20 = '0000000J';  //ジーン
//$PCSYSTEMUSER_30 = '0000000L';  //メールログ
$PCSYSTEMUSER_99 = 'ZZZZZZZZZZ';  //新規登録（ゲスト）


//乗せ変えＵＲＬ
$PCNOSEKAEURL = 'http://anetm.com/a/a.cgi/SC=R&U=URL&M=MLM';
$PCNOSEKAEURL2 = 'http://anetm.com/a/a.cgi/SC=K&u=URL&n=l&m=MLM';

//載せ変え宝くじID
$PCNOSEKAEURL3 = 'RSMK-MKMS-K-SKS-MSMSS';


//////////////////////重要なキーワード////////////////////////
//////////////////////暗号化と複合化////////////////////////////

////ここでは、数字を暗号化します。

//$PC_ANGO_00='~7E';
$PC_ANGO_00='~';
$PC_ANGO_00='3';
$PC_ANGO_01='/';
$PC_ANGO_02='O';
$PC_ANGO_03='l';

//$PC_ANGO_04='%25';
//$PC_ANGO_04='%';

$PC_ANGO_04='7';
$PC_ANGO_05='e';
$PC_ANGO_06='m';
$PC_ANGO_07='u';
$PC_ANGO_08='V';
$PC_ANGO_09='w';









////////////////////////////////////////////////////////////////////////////////////

//共通変数宣言//////////////////////////////////////////////////////////
$strDatabase = '';                //データーベース名
$strUser = '';                    //ユーザー名
$strPassword = '';                //パスワード
$objDbh	='';			  //データベース
$intRet = 0;			  //リターンコード 0=:正常 0<>:異常
$sth = 0;

$MembID = '';		//メンバーＩＤ
$Email = '';		//EMAILアドレス
$Hname = '';		//ハンドル名
$Pass = '';		//パスワード
$year = '';		//西暦
$mon = '';		//月
$mday = '';		//日
$hour = '';		//時
$min = '';		//分
$sec = '';		//秒
$Trkymd = '';		//登録日
$Trktim = '';		//登録時刻


////////////////////////////////////////////////////////////////////////////////////

$MailbodyHEAD='';

	//$MailbodyHEAD = "お世話になっております、わらしべネット事務局です。\n";
	//$MailbodyHEAD .= "                    わらしべネット：  $PCHOME_10/\n";
	//$MailbodyHEAD .= "\n";

$MailbodyFUTTA='';

	//$MailbodyFUTTA = "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	//$MailbodyFUTTA .= "発行元：わらしべネット事務局（リクエステム） \n";
	//$MailbodyFUTTA .= "Home Pages： $PCHOME_10/  \n";
	//$MailbodyFUTTA .= "お問い合わせは： mailto:$PCEMAIL_R100\n";
	//$MailbodyFUTTA .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";


////////////////////////////////////////////////////////////////////////////////////
//  共通処理  1999.10.16
//
//	引数 IN   なし
//	引数 OUT  なし
//	
//	備考
//  			i2create
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
//
$Title = 'ＤＵＰＣＧＩ０１';

//メール設定
//$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';
$nkfpath = '/usr/bin/nkf';

//日本語
//require_once('jcode.pl';
//require_once("mimew.pl";
//ユーティリティ
//require_once('UTIL.PL';
//use Fcntl;
//ＤＢＩインターフェース
//ＭＳＱＬを利用するために使います
//use DBI;




require_once("$PCMOJPATH/SUBPHP/CON_ANMDB.php");

require_once("$PCMOJPATH/SQLPHP/SQL1000.php");



require_once("$PCMOJPATH/SQLPHP/SQL3000.php");
require_once("$PCMOJPATH/SQLPHP/SQL3010.php");
require_once("$PCMOJPATH/SQLPHP/SQL3020.php");
require_once("$PCMOJPATH/SQLPHP/SQL3030.php");
require_once("$PCMOJPATH/SQLPHP/SQL3040.php");
require_once("$PCMOJPATH/SQLPHP/SQL3050.php");
require_once("$PCMOJPATH/SQLPHP/SQL3100.php");
require_once("$PCMOJPATH/SQLPHP/SQL3110.php");
require_once("$PCMOJPATH/SQLPHP/SQL3120.php");
require_once("$PCMOJPATH/SQLPHP/SQL3200.php");
require_once("$PCMOJPATH/SQLPHP/SQL3210.php");
require_once("$PCMOJPATH/SQLPHP/SQL3220.php");
require_once("$PCMOJPATH/SQLPHP/SQL3300.php");

require_once("$PCMOJPATH/SQLPHP/SQL3410.php");
require_once("$PCMOJPATH/SQLPHP/SQL3420.php");
require_once("$PCMOJPATH/SQLPHP/SQL3430.php");
require_once("$PCMOJPATH/SQLPHP/SQL3440.php");

require_once("$PCMOJPATH/SQLPHP/SQL5010.php");

require_once("$PCMOJPATH/SQLPHP/SQL6000.php");
require_once("$PCMOJPATH/SQLPHP/SQL6010.php");
require_once("$PCMOJPATH/SQLPHP/SQL6012.php");
require_once("$PCMOJPATH/SQLPHP/SQL6013.php");
require_once("$PCMOJPATH/SQLPHP/SQL6017.php");
require_once("$PCMOJPATH/SQLPHP/SQL6020.php");

require_once("$PCMOJPATH/SQLPHP/SQL6037.php");

require_once("$PCMOJPATH/SQLPHP/SQL6050.php");
require_once("$PCMOJPATH/SQLPHP/SQL6060.php");

require_once("$PCMOJPATH/SQLPHP/SQL6066.php");
require_once("$PCMOJPATH/SQLPHP/SQL6067.php");

require_once("$PCMOJPATH/SQLPHP/SQL6071.php");

require_once("$PCMOJPATH/SQLPHP/SQL6080.php");
require_once("$PCMOJPATH/SQLPHP/SQL6081.php");
require_once("$PCMOJPATH/SQLPHP/SQL6082.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6083.php");

require_once("$PCMOJPATH/SQLPHP/SQL6085.php");

require_once("$PCMOJPATH/SQLPHP/SQL6180.php");
require_once("$PCMOJPATH/SQLPHP/SQL6181.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6182.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6183.php");

require_once("$PCMOJPATH/SQLPHP/SQL6185.php");

require_once("$PCMOJPATH/SQLPHP/SQL6190.php");
require_once("$PCMOJPATH/SQLPHP/SQL6191.php");

require_once("$PCMOJPATH/SQLPHP/SQL6100.php");
require_once("$PCMOJPATH/SQLPHP/SQL6120.php");
//////require_once("$PCMOJPATH/SQLPHP/SQL6130.php");
require_once("$PCMOJPATH/SQLPHP/SQL6140.php");
require_once("$PCMOJPATH/SQLPHP/SQL6150.php");

require_once("$PCMOJPATH/SQLPHP/SQL6250.php");
require_once("$PCMOJPATH/SQLPHP/SQL6260.php");

require_once("$PCMOJPATH/SQLPHP/SQL6310.php");
require_once("$PCMOJPATH/SQLPHP/SQL6320.php");
require_once("$PCMOJPATH/SQLPHP/SQL6330.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6340.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6350.php");
//require_once("$PCMOJPATH/SQLPHP/SQL6360.php");
require_once("$PCMOJPATH/SQLPHP/SQL6380.php");
require_once("$PCMOJPATH/SQLPHP/SQL6390.php");
require_once("$PCMOJPATH/SQLPHP/SQL6400.php");
require_once("$PCMOJPATH/SQLPHP/SQL6410.php");
require_once("$PCMOJPATH/SQLPHP/SQL6411.php");
require_once("$PCMOJPATH/SQLPHP/SQL6412.php");
require_once("$PCMOJPATH/SQLPHP/SQL6470.php");
require_once("$PCMOJPATH/SQLPHP/SQL6480.php");

require_once("$PCMOJPATH/SQLPHP/SQL6540.php");

require_once("$PCMOJPATH/SQLPHP/SQL6662.php");

require_once("$PCMOJPATH/SQLPHP/SQL6910.php");
require_once("$PCMOJPATH/SQLPHP/SQL6914.php");
require_once("$PCMOJPATH/SQLPHP/SQL6915.php");
require_once("$PCMOJPATH/SQLPHP/SQL6920.php");
require_once("$PCMOJPATH/SQLPHP/SQL6930.php");
require_once("$PCMOJPATH/SQLPHP/SQL6931.php");

require_once("$PCMOJPATH/SQLPHP/SQL6968.php");

require_once("$PCMOJPATH/SQLPHP/SQL6970.php");


//選択
require_once("$PCMOJPATH/SQLPHP/SQL8010.php");
require_once("$PCMOJPATH/SQLPHP/SQL8020.php");
require_once("$PCMOJPATH/SQLPHP/SQL8030.php");
require_once("$PCMOJPATH/SQLPHP/SQL8040.php");
require_once("$PCMOJPATH/SQLPHP/SQL8080.php");
require_once("$PCMOJPATH/SQLPHP/SQL8090.php");
require_once("$PCMOJPATH/SQLPHP/SQL8100.php");

require_once("$PCMOJPATH/SQLPHP/SQL9020.php");


require_once("$PCMOJPATH/ANM_SELECT.php");
//require_once("$PCMOJPATH/DSPPHP/DSP_ANMMAINMENU.php");
//require_once("$PCMOJPATH/DSPPHP/DSP_ANMADMINMAINMENU.php");


require_once("$PCMOJPATH/SQLPHP/SQLS700.php");
require_once("$PCMOJPATH/SQLPHP/SQLADMIN.php");


require_once("$PCMOJPATH/DSPPHP/DSP_HEAD.php");
require_once("$PCMOJPATH/DSPPHP/DSP_FUTTA.php");

require_once("$PCMOJPATH/SQLPHP/SQLADP6010.php");
require_once("$PCMOJPATH/SQLPHP/SQLADP6019.php");

require_once("$PCMOJPATH/SQLPHP/SQLADP6190.php");
require_once("$PCMOJPATH/SQLPHP/SQLADP6191.php");


	//エンコード（シフトＪＩＳ）
	$Encoding = 'sjis';
	//キャラクタ（シフトＪＩＳ）
	$CharSet = 'Shift_JIS';


	$Hizuke = date ("H:i:s Y/m/d w");

	$year = substr($Hizuke,9,4);
	$mon = substr($Hizuke,14,2);
	$mday = substr($Hizuke,17,2);
	$hour = substr($Hizuke,0,2);
	$min = substr($Hizuke,3,2);
	$sec = substr($Hizuke,6,2);
	$wday = substr($Hizuke,20,1);
    	$Trkymd = $year.$mon.$mday;
    	$Trktim = $hour.':'.$min.':'.$sec;

	$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";
	$now = "$year/$mon/$mday($week)$hour:$min";


	//フォームから値を取得する
	GET_ANMFORM();

	//ＤＢ接続する
	CON_ANMDB();




?>
