#!/usr/local/bin/perl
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
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

#$PCMOJPATH='/home/homepage/public_html/l/a';
#$PCMOJPATH='/home/requestem/www/a';
#$PCMOJPATH='/home/sites/home/users/homepage/public_html/a';
$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

#	print "Content-type: text/html\n\n";
#	print "<HTML>\n";
#	print "<HEAD>\n";
#	print "<TITLE>バーチャルコネクション</TITLE>\n";
#	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#	print "<body>\n";
#	print "大変ご迷惑をおかけいたしております。<br>\n";
#	print "只今、サービスメンテナンス中です。<br>\n";
#	#print "只今、接続が混雑しています。<br>\n";
#	print "サービスの復旧は、2001/10/04 PM 06:00 頃です。<br>\n";
#	#print "<br>\n";
#	#print "お客様が獲得されているＧＰ等は、安全に保たれております。<br>\n";
#	#print "誠に勝手ながらですが、ゲームの停止となりました。<br>\n";
#	#print "今まで、ご愛好の皆様、ありがとうございました。<br>\n";
#	print "<br>\n";
#	print "  アイネットマコトシステム部一同。<br>\n";
#	print "</body>\n";
#	print "</HTML>\n";
#exit;

#	print "Content-type: text/html\n\n";
#	print "<HTML>\n";
#	print "<HEAD>\n";
#	print "<TITLE>バーチャルコネクション もうしばらくまてってねっ</TITLE>\n";
#	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#	print "\n";
#	print "<meta name=\"description\" content=\"お得な\">\n";
#	print "<meta name=\"keywords\" content=\"開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";
#	print "\n";
#	print "		<style media=\"screen\" type=\"text/css\">\n";
#	print "  <!--\n";
#	print "body { color: black; font-size: 12px ;}\n";
#	print "td { color: black; font-size: 12px ;}\n";
#	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
#	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
#	print "  -->\n";
#	print "</style>\n";
#	print "\n";
#	print "\n";
#	print "</head>\n";
#	print "\n";
#	print "<body   bgcolor=\"#FFFFFF\">\n";
#	print "		<font color=\"#FF0000\" size=\"5\"><b>バーチャルコネクション<br>\n";
#	print "		　ＶＣＯＮのサービス</b></font><br>\n";
#	print "		<img src=./images/yoseinerua2.gif border=0 >\n";
#	print "		<img src=./images/seityonerua1.gif border=0 >\n";
#	print "		<img src=./images/seityonerua2.gif border=0 >\n";
#	print "		<img src=./images/seityonerua3.gif border=0 >\n";
#	print "		<img src=./images/seityonerua4.gif border=0 >\n";
#	print "		<br>	\n";
#	print "		<font size=5>準備中！もうしばらくまっててねっ！</font>\n";
#	print "		<br>\n";
#	print "		<img src=./images/yoseinerua2.gif border=0 >\n";
#	print "		<img src=./images/seityonerua1.gif border=0 >\n";
#	print "		<img src=./images/seityonerua2.gif border=0 >\n";
#	print "		<img src=./images/seityonerua3.gif border=0 >\n";
#	print "		<img src=./images/seityonerua4.gif border=0 >\n";
#	print "		<br>	\n";
#	print "<br>\n";
#	print "  アイネットマコト システム部一同。<br>\n";
#	print "</body>\n";
#	print "</HTML>\n";
#exit;


#	print "Content-type: text/html\n\n";
#	print "<HTML>\n";
#	print "<HEAD>\n";
#	print "<TITLE>しばらくおまちください</TITLE>\n";
#	print "<body>\n";
#	print "<center>\n";
#	print "只今、接続が混雑しています。<br>\n";
#	print "もうしばらくして接続してください。<br>\n";
#	print "<br>\n";
#	print "<hr>\n";
#	print "<font size=2 color=#FF0000>※。</font><br>\n";
#	print "</center>\n";
#	print "</body>\n";
#	print "</HTML>\n";
#exit;

#push(@INC, "/home/homepage/public_html/l/a");

require "$PCMOJPATH/SUB/SUB.CGI";
	#ロードアベレージを取得します
	GET_LOADAVE();

#	if ($ld_ave > 9){
#
#		DSP_CONNECT();
#		exit;
#	}



#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';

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


#システム系

#システムマスタ
$PCTABLE_5010 = 'ANM_VC_SYS';	





$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6017 = 'ANM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_6020 = 'ANM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'ANM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ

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






$PCTABLE_R6000 = 'RGM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_R6010 = 'RGM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_R6017 = 'RGM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_R6037 = 'RGM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）
$PCTABLE_R6050 = 'RGM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_R6060 = 'RGM_MEMB_VPL';	  ##最新メッセージマスタ
$PCTABLE_R6066 = 'RGM_MEMBEMAIL_NGS';	  ##宛名不明ログ
$PCTABLE_R6067 = 'RGM_EMAIL_NGS';	  ##宛名不明ログ（フリー）






#マガジンＩＤ
$PCMGZID_01 = '1';	#厳選サンプルツール集
$PCMGZID_02 = '2';	#ツクル君の独り言

$PCMGZID_03 = '3';	#VCON NEWS バーチャルコネクション会報誌（必須）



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


#メールアドレス設定
#$PCEMAIL_10 = 'info@requestem.com';
#$PCEMAIL_20 = 'tech@requestem.com';


#新型メールアドレス設定##送信者、BCCは、logへ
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

require "$PCMOJPATH/SQL/SQL5010.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6017.CGI";
require "$PCMOJPATH/SQL/SQL6020.CGI";

require "$PCMOJPATH/SQL/SQL6037.CGI";

require "$PCMOJPATH/SQL/SQL6050.CGI";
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

require "$PCMOJPATH/SQL/SQL6100.CGI";
require "$PCMOJPATH/SQL/SQL6120.CGI";
###require "$PCMOJPATH/SQL/SQL6130.CGI";
######require "$PCMOJPATH/SQL/SQL6140.CGI";
require "$PCMOJPATH/SQL/SQL6150.CGI";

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
require "$PCMOJPATH/SQL/SQL6412.CGI";
require "$PCMOJPATH/SQL/SQL6470.CGI";
require "$PCMOJPATH/SQL/SQL6480.CGI";

require "$PCMOJPATH/SQL/SQL6540.CGI";

require "$PCMOJPATH/SQL/SQL6910.CGI";
require "$PCMOJPATH/SQL/SQL6914.CGI";
require "$PCMOJPATH/SQL/SQL6915.CGI";
require "$PCMOJPATH/SQL/SQL6920.CGI";
require "$PCMOJPATH/SQL/SQL6930.CGI";
require "$PCMOJPATH/SQL/SQL6931.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";

require "$PCMOJPATH/SQL/SQL6970.CGI";


require "$PCMOJPATH/SQL/SQLR6000.CGI";
require "$PCMOJPATH/SQL/SQLR6010.CGI";
require "$PCMOJPATH/SQL/SQLR6017.CGI";
require "$PCMOJPATH/SQL/SQLR6037.CGI";
require "$PCMOJPATH/SQL/SQLR6050.CGI";
require "$PCMOJPATH/SQL/SQLR6060.CGI";
require "$PCMOJPATH/SQL/SQLR6066.CGI";
require "$PCMOJPATH/SQL/SQLR6067.CGI";


require "$PCMOJPATH/ANM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_ANMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";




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



$GET_POP3_DOMAIN = 'anetm.com';
$GET_POP3_USER = 'emailerr@anetm.com';
$GET_POP3_PASS = 'emailerr4881';

##GET_POP3();


$mailnota='';
$mailnotb='';


##バーチャルコネクション

#	require "$PCMOJPATH/DSP/DSP_SYSMF.CGI";
#	DSP_SYSMF();

##バーチャルコネクション代理配信

#	require "$PCMOJPATH/DSP/DSP_SYSFREEMF.CGI";
#	DSP_SYSFREEMF();


##七福神のメールでビンゴ！

	require "$PCMOJPATH/DSP/DSP_SYSRMF.CGI";
	DSP_SYSRMF();


##七福神のメールでビンゴ！代理配信

	require "$PCMOJPATH/DSP/DSP_SYSRFREEMF.CGI";
	DSP_SYSRFREEMF();





#宛名不明アドレス
	$ls_sql1 = "select EMAIL from WRK_EMAIL_NGS ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;

	#件数の獲得
	$reccount1 = $sth->rows;

#	while($ref = $sth->fetchrow_hashref()) {
#		$Email = $ref->{'EMAIL'};
#		chomp $Email;
#		$mailnota.="$Email\n";
#	}



#削除したメールアドレスのすべてをメールでお届けします。
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";

	$Mailfrom=$PCEMAIL_S300;
	$Mailtitle="【MFD】$now  現在、「宛名不明通知」からのメールです・・・ ";

	$Mailbody = "\n";
	$Mailbody .= "anetm.com のスタッフ一同様。\n";
	$Mailbody .= " $now  現在、「宛名不明通知」からのメールです・・・ \n";
	$Mailbody .= "今回の宛名不明の対象となったメールアドレスの一覧をお知らせいたします。 \n";
	$Mailbody .= "※検索結果、対象外になったものも含まれます。 \n";
	$Mailbody .= "※また、この処理と同時に該当メールアイテムは削除されています。\n";


	$Mailbody .= "$reccount1 件の宛名不明メールを処理しました。\n";
	$Mailbody .= "\n";
	#$Mailbody .= "$mailnota\n";
	#$Mailbody .= "$mailnotb\n";
	$Mailbody .= "\n";
	$Mailbody .= "ここまでです。\n";

	$MEmail = $PCEMAIL_L100.",".$PCEMAIL_X100;

	MAIL_BATMAIL();




exit;


##########################################
#  メインルーチン  2001.06.01
#
#	引数 IN   $PST_HTTPDPOST_DOMAIN ホストドメイン ( www.anetm.com など）
#                 $PST_HTTPDPOST_URL URLパス(/m/index.htm /m/m.cgiなど)
#	引数 OUT  なし
#	
#	備考  環境変数を返す
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################
sub GET_POP3 {


	# $Id: pop3-client.pl,v 1.1 2001/04/21 18:56:44 68user Exp $

	               # POP3サーバ名、ユーザ名、パスワード
	#$connect_host = 'pop3.'.$GET_POP3_DOMAIN;
	$connect_host = $GET_POP3_DOMAIN;
	$username = $GET_POP3_USER;
	$passwd = $GET_POP3_PASS;

	use Socket;    # Socket モジュールを使う

	               # プロトコルは POP3 を使う
	$port = getservbyname('pop3','tcp') || 110;

	               # ホスト名を、IPアドレスの構造体に変換
	$iaddr = inet_aton($connect_host)
	        || die "Content-type: text/html\n\n $connect_hostは存在しないホストです。\n";

	               # port と IP アドレスをまとめて構造体に変換
	$sock_addr = pack_sockaddr_in($port,$iaddr);

	               # ソケット生成
	socket(SOCKET,PF_INET,SOCK_STREAM,0)
	        || die "Content-type: text/html\n\n ソケットを生成できません。\n";

	connect(SOCKET,$sock_addr)
	        || die "Content-type: text/html\n\n $connect_host のポート $port に接続できません。\n";

	               # ファイルハンドルSOCKETをバッファリングしない
	select(SOCKET); 
        $|=1; 
        select(STDOUT);


	               # POP3サーバにユーザ名とパスワードを送る
	print SOCKET "USER $username\r\n";
	print SOCKET "PASS $passwd\r\n";

	               # メールの一覧を取得
	print SOCKET "LIST\r\n";

	while (<SOCKET>){
	               # 「.」のみの行が送られてきたらループを抜ける
	    m/^\.\r\n$/ && last;

	               # 「メール番号 バイト数」という行なら
	    if ( m/^(\d+) (\d+)\r\n$/ ){
	        $num=$1;
	        $size=$2;
	               # メール番号を @mails に push
	        push(@mails,$num);
	    }
	}


	#発表ページの作成
	$file = "$PCMOJPATH/MF.TAB1";
	#$file = "./MF.TAB1";
	#書きこむ
	#if (!open(OUT,">>$file")) { &error('システムエラー','ファイルを書きこみオープンできません.'); }
	open(OUT,">$file") || die "Busy! : $!\n";


	$r=0;
	               # 各メールについて
	foreach ( @mails ){
	               # メールの内容を送信するようリクエストを送る

	    $mailnom = $_;

	    #print SOCKET "RETR $_\r\n";

	    $r++;
	    #print SOCKET "RETR $mails[$r]\r\n";
	    print SOCKET "RETR $mailnom\r\n";

	    $strGetEmail='';
            $intErrFlg=-1;

	    $BodyFlg=0;
	    $maillen2=0;

#	    print "-- maill no $r  -- \n";
#	    print OUT "-- maill no $r  -- \n";

	    while (<SOCKET>){
	               # 「.」のみの行が送られてきたらメールの終り。

	        m/^\.\r\n$/ && last;

		$WPOP = $_;
		$WPOP2 = $WPOP;

                if ($BodyFlg eq 0 ){
			
			$maillen=length($WPOP);
			#２以下の文字数が、２回以上連続したら、本文だ！
			if ($maillen <= 2){
				$maillen2++;			

				if ($maillen2 eq 1){
					$BodyFlg=1;
				}
			}else{
				$maillen2=0;
			}

		}

#		print OUT $maillen.$WPOP;

                if ($BodyFlg eq 1 ){
		#本文
#			print OUT "■■■本文の開始■■■<br>\n";

#日本語の解析
			$WPOP =~ s/%([A-Fa-f0-9][A-Fa-f0-9])/pack("c", hex($1))/ge;
			$WPOP =~ s/\r\n/\n/g;
			jcode'convert(*WPOP, 'sjis') if ('sjis');

			#print $WPOP;
#			print OUT $maillen.$WPOP;

			#データの中にメールアドレスが存在するかをチェックします。
			$PistrGET_EMAIL = $WPOP;
			$PostrGET_EMAIL_ERR = -1;
			GET_EMAIL();

			if ($intErrFlg eq 0){

			    #メールアドレスを出力
		            if ($intErrFlg eq 0 and length($strGetEmail) >1 ){
				print OUT "$strGetEmail\n";
			    }

#				last;
			}
		}

	    }
	    #メールアドレスを出力
#            if ($intErrFlg eq 0 and length($strGetEmail) >1 ){
#		print OUT "$strGetEmail\n";
#	    }

#メール削除
	    print SOCKET "DELE $mailnom\r\n";

	}
	               # サーバとの接続を切る
	print SOCKET "QUIT\r\n";


	close(OUT);
	close(SOCKET);


}
1;

##########################################
#  メインルーチン  2001.06.01
#
#	引数 IN   $PistrGET_EMAIL メール情報
#                 $PostrGET_EMAIL_ERR -1
#	引数 OUT  なし
#	
#	備考  環境変数を返す
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################
sub GET_EMAIL {

$PblngRet=0;
$lngStrLenCntS=0;
$lngStrLen=0;
$lngStrLenCntE=0;
$intErrFlg=$PostrGET_EMAIL_ERR;
$lngEPOINT=0;

$strEMAIL='';
$str1REC='';
$strBody=$PistrGET_EMAIL;

$strGetEmail='';


$lngStrLen = length($strBody);

	while(1) {
            
                    if ($lngStrLenCntS > $lngStrLen) {
                            $strEMAIL = '';
                            $intErrFlg = -1;
                            last;
                        last;
                    }
                    if ($lngStrLen eq 0) {
                            $strEMAIL = '';
                            $intErrFlg = -1;
                            last;
                        last;
                    }
            
                    if ($lngStrLenCntE >= 0 ) {

                        #'@を検索する
			#全角スペースも@検索でヒットすることが、判明
			#全角スペースを含んでいる場合は、処理の対象外とする
                        $PblngRet2 = index ($strBody, '　' ,$lngStrLenCntE);
                                                                
                        #'@を検索する
                        $PblngRet = index ($strBody, '@' ,$lngStrLenCntE);
                        if ($PblngRet eq -1 or $PblngRet2 >= 0) {

                            $strEMAIL = '';
                            $intErrFlg = -1;
                            last;

                        }else{

			#print OUT '＠検索ＯＫ'.$strBody;

                            $lngEPOINT = $PblngRet;
                            #'@を中心にまず、先頭のスペースまでを検索する
                            $strEMAIL = '@';
                            $lngStrLenCntS = $lngEPOINT;

			while(1) {
                            
                                $lngStrLenCntS = $lngStrLenCntS - 1;
                                if ($lngStrLenCntS < 0 ){
                                    last;
                                }
                            
                                #'次のスペースまでの文字列の検索を開始
                                #'スペースの文字列が出現したら、このループを抜けます
                                $str1REC = substr($strBody, $lngStrLenCntS, 1);
                                if ($str1REC eq '&' or $str1REC eq ';' or $str1REC eq '：' or $str1REC eq ':' or $str1REC eq ' ' or $str1REC eq '　' or $str1REC eq '<' or $str1REC eq '>'){
                                    last;
                                }

                            
                                #''全角だったら抜ける
                                #'PblngRet = CHK_HANKAKU(str1REC)
                                #'If PblngRet = False Then
                                #'    last;
                                #'End If
				if($str1REC =~ /[^a-zA-Z0-9\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\/\^\_\~ ]/) {
				#}else{
					last;
				}
                                $strEMAIL = $str1REC.$strEMAIL;
                            
                            }
                        
                            #'@を中心にまず、語尾のスペースまでを検索する
                            $lngStrLenCntS = $lngEPOINT;
			while(1) {
                            
                                $lngStrLenCntS = $lngStrLenCntS + 1;
                                if ($lngStrLenCntS > $lngStrLen) {
                                    last;
                                }
                            
                                #'次のスペースまでの文字列の検索を開始
                                #'スペースの文字列が出現したら、このループを抜けます
                                $str1REC = substr($strBody, $lngStrLenCntS, 1);
                                if ($str1REC eq '&' or $str1REC eq ';' or $str1REC eq '：' or $str1REC eq ':' or $str1REC eq ' ' or $str1REC eq '　' or $str1REC eq '<' or $str1REC eq '>'){
                                    last;
                                }
                                
                                #'全角だったら抜ける
                                #'PblngRet = CHK_HANKAKU(str1REC)
                                #'If PblngRet = False Then
                                #'    last;
                                #'End If
				if($str1REC =~ /[^a-zA-Z0-9\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\/\^\_\~ ]/) {
				#}else{
					last;
				}
                            
                                $strEMAIL = $strEMAIL.$str1REC;
                            
                            }

#print "strEMAIL = $strEMAIL";
                            
			    #$NotDomain = '@'.$GET_POP3_DOMAIN;
			    $NotDomain = $GET_POP3_DOMAIN;

                            #'自分のドメインの場合は、やめる
	                    $PblngRet = index ($strEMAIL, $NotDomain);
                            if ($PblngRet eq -1 ){
                            #}else{
                            #'自分のドメインじゃない場合は、決定して、ループを抜ける
                            
                                $strGetEmail = $strEMAIL;
                                $intErrFlg = 0;
                                last;
                            
                            }
                            
                        
                        }
                    }else{
                        $strEMAIL = '';
                        $intErrFlg = -1;
                    
                    }
    
                    $lngStrLenCntE = $lngStrLenCntS;

	}

        #frmMFMAIN.Lbl_Email.Caption = strGetEmail
        
        $strEMAIL = $strGetEmail;
        #strTAB_EMAIL = strGetEmail

}
1;


