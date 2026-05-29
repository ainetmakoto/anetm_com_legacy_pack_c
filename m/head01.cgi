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
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='p.cgi';
$PCCGINAME_03='s2.cgi';
$PCCGINAME_04='p2.cgi';
$PCCGINAME_05='z2.cgi';
$PCCGINAME_06='s3.cgi';
$PCCGINAME_07='j.cgi';
$PCCGINAME_08='y.cgi';
$PCCGINAME_09='bb.cgi';
$PCCGINAME_10='s4.cgi';
$PCCGINAME_11='p3.cgi';


###マスタ関連　１０００、６２００～６６００
$PCTABLE_1000 = 'ANM_OSTS_MST';  ##オーダーステータスマスタ	


#問題集
$PCTABLE_2010 = 'VCQ_QATXT_MST';	
$PCTABLE_2020 = 'VCQ_WEBSEL_MST';	
$PCTABLE_2030 = 'VCQ_WEBSEL_TKY';	
$PCTABLE_2040 = 'VCQ_USRANS_LOG';	
$PCTABLE_2080 = 'VCQ_SQT_MST';	
$PCTABLE_2090 = 'VCQ_SST_MST';	
$PCTABLE_2100 = 'VCQ_SKT_MST';	
$PCTABLE_2105 = 'VCQ_SEC_MST';  ##セクションマスタ	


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

#システム系

#システムマスタ
$PCTABLE_5010 = 'ANM_VC_SYS';	

$PCTABLE_5020 = 'ANI_EMAIL_LOG';	




$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ##仮ユーザー基本


$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6012 = 'ANM_MEMB_LOC';	  ##ユーザー基本
$PCTABLE_6013 = 'ANM_MEMB_ADP';	  ##ユーザー基本

$PCTABLE_6017 = 'ANM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_6020 = 'ANM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'ANM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

#$PCTABLE_6040 = 'ANM_MEMB_ADR';	  ##住所
$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ
$PCTABLE_6052 = 'ANM_MEMB_CIN';	  ##ＧＰログ

$PCTABLE_6066 = 'ANM_MEMBEMAIL_NGS';	  ##宛名不明ログ
$PCTABLE_6067 = 'ANM_EMAIL_NGS';	  ##宛名不明ログ（フリー）

$PCTABLE_6071 = 'ANM_ODERID_MST';	  ##ポイント変換オーダーテーブル（オーダーID採番用１レコード）

##メールフレンド系
$PCTABLE_6080 = 'ANM_MFMEMB_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_6081 = 'ANM_MFMEMB_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）
$PCTABLE_6082 = 'ANM_MFMEMB_TOS';	  ##メールフレンドオーダーテーブル（相手メンバー明細）
#$PCTABLE_6083 = 'ANM_MFMEMB_KEN';	  ##メールフレンドオーダーテーブル（自分の情報公開限定）
$PCTABLE_6085 = 'ANM_MFODERID_MST';	  ##メールフレンドオーダーテーブル（オーダーID採番用１レコード）

##育てゲーム（６０００番台）
$PCTABLE_6100 = 'SOG_SOG_KHN';	  ##キャラクター基本
$PCTABLE_6120 = 'SOG_SOG_EVN';	  ##イベントログ
#########$PCTABLE_6130 = 'SOG_EVENT_MST';  ##イベントマスタ
$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ
$PCTABLE_6150 = 'SOG_MEMB_MSG';	  ##最新メッセージマスタ（メンバーごと）

##デベロッパーツール系
$PCTABLE_6180 = 'ANM_DTMEMB_KHN';	  ##デベロッパーツールオーダーテーブル（自分の情報基本）
$PCTABLE_6181 = 'ANM_DTMEMB_MSI';	  ##デベロッパーツールオーダーテーブル（自分の情報基本メッセージ明細）
#$PCTABLE_6182 = 'ANM_DTMEMB_TOS';	  ##デベロッパーツールオーダーテーブル（相手メンバー明細）
#$PCTABLE_6183 = 'ANM_DTMEMB_KEN';	  ##デベロッパーツールオーダーテーブル（自分の情報公開限定）
$PCTABLE_6185 = 'ANM_DTODERID_MST';	  ##デベロッパーツールオーダーテーブル（オーダーID採番用１レコード）

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

$PCTABLE_6195 = 'ANM_INFOMSG_MST';  ##広告とメッセージマスタ
$PCTABLE_6196 = 'ANM_INFOMSG_MSI';  ##広告とメッセージマスタ（メッセージ）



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
$PCTABLE_6412 = 'ANM_ADJANRU_MST';  ##ジャンルマスタ（広告）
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


##ＧＰランキング交換テーブル
$PCTABLE_6970 = 'ANM_GPODERID_MSI';	  ##ＧＰランキング交換テーブル情報明細
$PCTABLE_6972 = 'ANM_GPODERID_DMS';	  ##ＧＰランキング交換テーブル情報明細






#WEB問題集
$PCTABLE_8010 = 'WEB_QATXT_MST';	#選択問題
$PCTABLE_8020 = 'WEB_WEBSEL_MST';	#選択問題
$PCTABLE_8030 = 'WEB_WEBSEL_TKY';	#選択問題
$PCTABLE_8040 = 'WEB_USRANS_LOG';	#選択問題
$PCTABLE_8080 = 'WEB_SQT_MST';	#選択問題
$PCTABLE_8090 = 'WEB_SST_MST';	#選択問題
$PCTABLE_8100 = 'WEB_SKT_MST';	#選択問題
$PCTABLE_8120 = 'WEB_NEXT_MST';	#選択問題

#WEBメールマガジン
$PCTABLE_9020 = 'WEB_MGTEST_MST';	#選択問題




###スピードプロモーションから
$PCTABLE_ADP6010 = 'ADP_MEMB_KHN';  ##スピードプロモーションメンバー基本
$PCTABLE_ADP6019 = 'ADP_MEMB_SVS';  ###サービス利用マスタ
#広告とメッセージマスタ
$PCTABLE_ADP6190 = 'ADP_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_ADP6191 = 'ADP_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）


$PCTABLE_IM6019 = 'ANM_EMUMEMB_MST';	  ##ユーザー基本

$PCTABLE_PGM3510 = 'PGM_PGM_KHN';  ##めくりっこ（レース結果）
$PCTABLE_PGM3530 = 'PGM_PGM_MKH';  ##めくりっこ（レース結果）

$PCTABLE_PG33510 = 'PG3_PGM_KHN';  ##めくりっこ（レース結果）
$PCTABLE_PG33530 = 'PG3_PGM_MKH';  ##めくりっこ（レース結果）

$PCTABLE_YGM3510 = 'YGM_PGM_KHN';  ##さぐりっこ（レース結果）
$PCTABLE_YGM3530 = 'YGM_PGM_MKH';  ##さぐりっこ（レース結果）
$PCTABLE_BGM3510 = 'BGM_PGM_KHN';  ##さぐりっこ（レース結果）
$PCTABLE_BGM3530 = 'BGM_PGM_MKH';  ##さぐりっこ（レース結果）
$PCTABLE_ZGM3610 = 'ZGM_PGM_KHN';  ##めくりっこ（レース結果）
$PCTABLE_ZGM3630 = 'ZGM_PGM_MKH';  ##めくりっこ（レース結果）
$PCTABLE_JGM3510 = 'JGM_PGM_KHN';  ##さぐりっこ（レース結果）
$PCTABLE_JGM3530 = 'JGM_PGM_MKH';  ##さぐりっこ（レース結果）
$PCTABLE_NS36100 = 'NS3_SOG_KHN';	  ##キャラクター基本
$PCTABLE_NS46100 = 'NS4_SOG_KHN';	  ##キャラクター基本


##ユーザー向けメール記録
$PCTABLE_UEM6080 = 'ANM_USERMAIL_KHN';	  ##メールフレンドオーダーテーブル（自分の情報基本）
$PCTABLE_UEM6081 = 'ANM_USERMAIL_MSI';	  ##メールフレンドオーダーテーブル（自分の情報基本メッセージ明細）

##お天気情報
$PCTABLE_WEZ6060 = 'ANM_TENKIURL_MST';  ##天気マスタ
$PCTABLE_WEZ6070 = 'ANM_TENKI_MST';  ##天気マスタ


$PCMAKWEBTEST_SEL='21333777';  #WEB選択問題のオーナー番号は、固定

#マガジンＩＤ
$PCMGZID_01 = '1';	#厳選サンプルツール集
$PCMGZID_02 = '2';	#ツクル君の独り言

$PCMGZID_03 = '3';	#VCON NEWS バーチャルコネクション会報誌（必須）
$PCMGZID_04 = '4';	#VCON NEWS バーチャルコネクション会報誌i-mode（必須）

$PCMGZID_05 = '5';	#予告

#ウェブテスト
$PCWEB_SAN = 2000000;	#参加;
$PCWEB_SEI = 8000000;	#正解;


#スーパードメイン共通
#アクセスログ
$PCTABLE_S700 = 'PUB_ACS_LOG';	

##ドロップダウン入力項目
$PCASBTYPE_100 = '100';		#未設定
$PCOPTTYPE_100 = '100';		#未設定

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

$PCCOINID_91001 = '91001';	#14育てゲームＧＰ獲得２倍チャンス（アプリ内有料、複合）購入から３日間
$PCCOINID_91002 = '91002';	#15めくりっこＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91003 = '91003';	#16めくりっこすーぱーＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91004 = '91004';	#17クイズＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91005 = '91005';	#18パネラーＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91006 = '91006';	#19かけこＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91007 = '91007';	#20世直し旅ＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91008 = '91008';	#21ビンゴＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回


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



##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();


##Bodyカラー
$Formbgcolor=' bgcolor="#9966FF" ';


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

#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
use DBI;




require "$PCMOJPATH/SUB/CON_ANMDB.CGI";

require "$PCMOJPATH/SQL/SQL1000.CGI";

#require "$PCMOJPATH/SQL/SQL2010.CGI";
#require "$PCMOJPATH/SQL/SQL2020.CGI";
#require "$PCMOJPATH/SQL/SQL2030.CGI";
#require "$PCMOJPATH/SQL/SQL2040.CGI";
#require "$PCMOJPATH/SQL/SQL2080.CGI";
#require "$PCMOJPATH/SQL/SQL2090.CGI";
#require "$PCMOJPATH/SQL/SQL2100.CGI";
#require "$PCMOJPATH/SQL/SQL2105.CGI";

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

require "$PCMOJPATH/SQL/SQL6080.CGI";
require "$PCMOJPATH/SQL/SQL6081.CGI";
require "$PCMOJPATH/SQL/SQL6082.CGI";
#require "$PCMOJPATH/SQL/SQL6083.CGI";

require "$PCMOJPATH/SQL/SQL6085.CGI";

require "$PCMOJPATH/SQL/SQL6180.CGI";
require "$PCMOJPATH/SQL/SQL6181.CGI";
#require "$PCMOJPATH/SQL/SQL6182.CGI";
#require "$PCMOJPATH/SQL/SQL6183.CGI";

require "$PCMOJPATH/SQL/SQL6185.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";

require "$PCMOJPATH/SQL/SQL6195.CGI";
require "$PCMOJPATH/SQL/SQL6196.CGI";

require "$PCMOJPATH/SQL/SQL6100.CGI";
require "$PCMOJPATH/SQL/SQL6120.CGI";
###require "$PCMOJPATH/SQL/SQL6130.CGI";
require "$PCMOJPATH/SQL/SQL6140.CGI";
require "$PCMOJPATH/SQL/SQL6150.CGI";

require "$PCMOJPATH/SQL/SQL6250.CGI";
require "$PCMOJPATH/SQL/SQL6260.CGI";

require "$PCMOJPATH/SQL/SQL6310.CGI";
require "$PCMOJPATH/SQL/SQL6320.CGI";
require "$PCMOJPATH/SQL/SQL6330.CGI";
#require "$PCMOJPATH/SQL/SQL6340.CGI";
#require "$PCMOJPATH/SQL/SQL6350.CGI";
#require "$PCMOJPATH/SQL/SQL6360.CGI";
require "$PCMOJPATH/SQL/SQL6380.CGI";
require "$PCMOJPATH/SQL/SQL6390.CGI";
require "$PCMOJPATH/SQL/SQL6400.CGI";
require "$PCMOJPATH/SQL/SQL6410.CGI";
require "$PCMOJPATH/SQL/SQL6411.CGI";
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


#選択
require "$PCMOJPATH/SQL/SQL8010.CGI";
require "$PCMOJPATH/SQL/SQL8020.CGI";
require "$PCMOJPATH/SQL/SQL8030.CGI";
require "$PCMOJPATH/SQL/SQL8040.CGI";
require "$PCMOJPATH/SQL/SQL8080.CGI";
require "$PCMOJPATH/SQL/SQL8090.CGI";
require "$PCMOJPATH/SQL/SQL8100.CGI";
require "$PCMOJPATH/SQL/SQL8120.CGI";

require "$PCMOJPATH/SQL/SQL9020.CGI";


require "$PCMOJPATH/ANM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";


require "$PCMOJPATH/DSP/DSP_HEAD.CGI";
require "$PCMOJPATH/DSP/DSP_FUTTA.CGI";

require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";

require "$PCMOJPATH/SQL/SQLADP6010.CGI";
require "$PCMOJPATH/SQL/SQLADP6019.CGI";

require "$PCMOJPATH/SQL/SQLADP6190.CGI";
require "$PCMOJPATH/SQL/SQLADP6191.CGI";

require "$PCMOJPATH/SQL/SQLIM6019.CGI";

require "$PCMOJPATH/SQL/SQLPGM3510.CGI";
require "$PCMOJPATH/SQL/SQLPGM3530.CGI";

require "$PCMOJPATH/SQL/SQLPG33510.CGI";
require "$PCMOJPATH/SQL/SQLPG33530.CGI";

require "$PCMOJPATH/SQL/SQLYGM3510.CGI";
require "$PCMOJPATH/SQL/SQLYGM3530.CGI";

require "$PCMOJPATH/SQL/SQLBGM3510.CGI";
require "$PCMOJPATH/SQL/SQLBGM3530.CGI";
require "$PCMOJPATH/SQL/SQLZGM3610.CGI";
require "$PCMOJPATH/SQL/SQLZGM3630.CGI";

require "$PCMOJPATH/SQL/SQLJGM3510.CGI";
require "$PCMOJPATH/SQL/SQLJGM3530.CGI";

require "$PCMOJPATH/SQL/SQLNS36100.CGI";
require "$PCMOJPATH/SQL/SQLNS46100.CGI";

require "$PCMOJPATH/SQL/SQLUEM6080.CGI";
require "$PCMOJPATH/SQL/SQLUEM6081.CGI";

require "$PCMOJPATH/SQL/SQLWEZ6060.CGI";
require "$PCMOJPATH/SQL/SQLWEZ6070.CGI";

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

	#ＤＢ接続する
	CON_ANMDB();

#スーパードメインアクセスログ
#	$Acscgi=$PCCGINAME_00;
#	$Acsnam=$in{'SC'};
#	$Ipnam = $ENV{"REMOTE_ADDR"};
#	$Fromurlnam = $ENV{"HTTP_REFERER"};
#	SQL_INS_S700_ACS();
#スーパードメインアクセスログ




}
1;
