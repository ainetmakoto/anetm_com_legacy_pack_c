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

#$PCMOJPATH='/home/homepage/public_html/l/a';
#$PCMOJPATH='/home/requestem/www/a';
#$PCMOJPATH='/home/sites/home/users/homepage/public_html/a';
#$PCMOJPATH='/home/homepage/public_html/m';
$PCMOJPATH='/home/homepage/public_html/m';

#push(@INC, "/home/homepage/public_html/l/o");

require "$PCMOJPATH/SUB/SUB.CGI";


#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='m.cgi';
$PCCGINAME_01='s.cgi';

###マスタ関連　１０００、６２００～６６００
$PCTABLE_1000 = 'ASB_OSTS_MST';  ##オーダーステータスマスタ	


#システム系

#システムマスタ
$PCTABLE_5010 = 'ANM_VC_SYS';	





$PCTABLE_6000 = 'ANM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6020 = 'ANM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ

$PCTABLE_6071 = 'ANM_ODERID_MST';	  ##ポイント変換オーダーテーブル（オーダーID採番用１レコード）


##育てゲーム（６０００番台）
$PCTABLE_6100 = 'SOG_SOG_KHN';	  ##キャラクター基本
$PCTABLE_6120 = 'SOG_SOG_EVN';	  ##イベントログ
#########$PCTABLE_6130 = 'SOG_EVENT_MST';  ##イベントマスタ
$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ


###マスタ関連　１０００、６２００～６６００
$PCTABLE_6250 = 'ANM_NENDAI_MST';  ##年代マスタ
$PCTABLE_6310 = 'ANM_SEX_MST';  ##性別マスタ
$PCTABLE_6320 = 'ANM_BRD_MST';  ##血液型マスタ
$PCTABLE_6330 = 'ANM_ADRKEN_MST';  ##都道府県マスタ
$PCTABLE_6340 = 'ANM_AR_MST';  ##エリアマスタ
$PCTABLE_6350 = 'ANM_JYUSYO_MST';  ##市町村郡マスタ
$PCTABLE_6360 = 'ANM_ARADRKENJYUSYO_MST';  ##エリア・都道府県・市町村郡マスタ

$PCTABLE_6380 = 'ANM_MONTH_MST';  ##月マスタ
$PCTABLE_6390 = 'ANM_DAY_MST';  ##日マスタ
$PCTABLE_6400 = 'ANM_SYOKU_MST';  ##職業マスタ


$PCTABLE_6540 = 'ANM_YEAR_MST';  ##西暦年マスタ









#スーパードメイン共通
#アクセスログ
$PCTABLE_S700 = 'PUB_ACS_LOG';	



##メールアドレス設定
require "/home/homepage/public_html/rb/rb.cgi";
rb();


#ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	#有効
$PCMEMBSTS_30 = '30';	#解約
$PCMEMBSTS_40 = '40';	#停止

#ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	#有効
$PCUSERSTS_30 = '30';	#解約
$PCUSERSTS_40 = '40';	#停止


#フェーズ系
######$PCFSID_00 = '0';	#0:無効 
######$PCFSID_10 = '10';	#卵 
######$PCFSID_20 = '20';	#孵化
######$PCFSID_30 = '30';	#幼生期
######$PCFSID_40 = '40';	#成長期
######$PCFSID_50 = '50';	#最盛期



#ｽﾃｰﾀｽ系
######$PCSOGSTS_00 = '0';	#0:無効 
######$PCSOGSTS_10 = '10';	#卵 
######$PCSOGSTS_20 = '20';	#通常（しらふ） 
######$PCSOGSTS_30 = '30';	#かるい病気 
######$PCSOGSTS_40 = '40';	#重い病気 
######$PCSOGSTS_50 = '50';	#永眠 
######$PCSOGSTS_60 = '60';	#ねむっている
######$PCSOGSTS_70 = '70';	#おこずかい


#イベント系
######$PCSOGEVN_1000 = '1000';	#0:卵の品定め
######$PCSOGEVN_1010 = '1010';	#0:赤卵を買う （コマンド） 
######$PCSOGEVN_1020 = '1020';	#0:青卵を買う （コマンド） 
######$PCSOGEVN_1030 = '1030';	#0:黄卵を買う （コマンド） 
######$PCSOGEVN_1040 = '1040';	#0:金卵を買う （コマンド） 
######$PCSOGEVN_1100 = '1100';	#0:卵回転 
######$PCSOGEVN_1110 = '1110';	#0:さする（コマンド） 
######$PCSOGEVN_1111 = '1111';	#0:つつく（コマンド） 
######$PCSOGEVN_1112 = '1112';	#0:あたためる（コマンド） 
######$PCSOGEVN_1200 = '1200';	#0:ひびわれ 
######$PCSOGEVN_1210 = '1210';	#0:光を放つ 
######$PCSOGEVN_1220 = '1220';	#0:たたく（コマンド） 
######$PCSOGEVN_1230 = '1230';	#0:あたためる（コマンド） 
######$PCSOGEVN_1240 = '1240';	#0:なでる（コマンド） 
######$PCSOGEVN_1300 = '1300';	#0:誕生 
######$PCSOGEVN_1310 = '1310';	#0:誕生（名前確定） 
######$PCSOGEVN_1400 = '1400';	#0:幼生準備（あたなの名前の確定） 
######$PCSOGEVN_1401 = '1401';	#0:幼生期獣Ａ
######$PCSOGEVN_1402 = '1402';	#0:幼生期獣Ｂ
######$PCSOGEVN_1405 = '1405';	#0:幼生期突入（ボーナス）
######$PCSOGEVN_1410 = '1410';	#0:えさ 
######$PCSOGEVN_1420 = '1420';	#0:くすり 
######$PCSOGEVN_1430 = '1430';	#0:かるい病気 
######$PCSOGEVN_1440 = '1440';	#0:おもい病気 
######$PCSOGEVN_1450 = '1450';	#0:永眠
######$PCSOGEVN_1460 = '1460';	#0:しらふ
######$PCSOGEVN_1470 = '1470';	#0:よろこぶ
######$PCSOGEVN_1480 = '1480';	#0:よろこぶ（なでる）
######$PCSOGEVN_1490 = '1490';	#0:教育（コマンド） 
######$PCSOGEVN_1500 = '1500';	#0:（散歩）（コマンド） 
######$PCSOGEVN_1510 = '1510';	#0:日光浴ができた（散歩）
######$PCSOGEVN_1520 = '1520';	#0:こけてしまった（散歩）
######$PCSOGEVN_1530 = '1530';	#0:（ねる）（コマンド） 
######$PCSOGEVN_1535 = '1535';	#0:（ねる おこす）（コマンド） 
######$PCSOGEVN_1540 = '1540';	#0:いい夢をみた（ねる おこす）
######$PCSOGEVN_1550 = '1550';	#0:悪夢でうなされた（ねる おこす）
######$PCSOGEVN_1560 = '1560';	#0:アイネットマコトからのメッセージ（活動指示）
######$PCSOGEVN_1570 = '1570';	#0:おやつ（コマンド） 
######$PCSOGEVN_1580 = '1580';	#0:幼生獣はなしかける（コマンド） 
######$PCSOGEVN_1590 = '1590';	#0:幼生獣つつく（コマンド） 
######$PCSOGEVN_1600 = '1600';	#0:幼生獣蘇生たたきおこす（コマンド） 



##ドロップダウン入力項目
$PCOPTTYPE_100 = '100';		#未設定


#大項目のお得情報は必須
#インターネットお得情報は、必須。
$PCHIISUADATID_7000 = '7000';		#お得情報
$PCHIISUBDATID_7008 = '7008';		#インターネットお得情報



#オブジェクト系
$PCOBJTYPE_1 = '1';	#テキストボックス
$PCOBJTYPE_2 = '2';	#テキストエリア
$PCOBJTYPE_3 = '3';	#ドロップダウンリスト
$PCOBJTYPE_4 = '4';	#オプションボタン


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


#懸賞ｽﾃｰﾀｽ系
$PCKENMEMBSTS_10 = '10';	#問い合わせ中（アイネットマコトチェック中）
$PCKENMEMBSTS_20 = '20';	#掲載中（ホームページ上）正式登録
$PCKENMEMBSTS_30 = '30';	#解約（アイネットマコトチェック中にダメと判断したもの）キャンセル
$PCKENMEMBSTS_40 = '40';	#停止　一時的なサービス停止状態
$PCKENMEMBSTS_50 = '50';	#完了 アイネットマコト（懸賞が終了した）




#紹介ＩＤ
$PCSYID_10 = '10';	#Ｏｐｔｉｎユーザー;
$PCSYID_20 = '20';	#めるＣＯＭユーザー;
$PCSYID_99 = '99';	#紹介者なし;


#マガジンＩＤ
$PCMGZID_01 = '1';	#ジーン先生の英会話講座
$PCMGZID_02 = '2';	#ＲＯＣＫＮＥＷＳ




#媒体ＩＤ
$PCNETID_01 = '1';	#サイト
$PCNETID_02 = '2';	#めるまが


#懸賞の区分ＩＤ
$PCKID_00 = '0';	#一般の大公開懸賞。ＯＰＴユーザーでなくてＯＫ！
$PCKID_01 = '1';	#オリジナル懸賞。ＯＰＴユーザーである必要がある。（ラジオボタンあり）
$PCKID_02 = '2';	#アイネットマコト独自懸賞。ＯＰＴユーザーである必要がある。（ラジオボタンなし）


#ＤＭ送付区分ＩＤ
$PCDMFLG_00 = '0';	#ＤＭの送付は、いいえ
$PCDMFLG_01 = '1';	#ＤＭの送付は、はい。（送ってもよい）


#ランキングソートＩＤ  
$PCRANKID_00 = '0';	#ＴＯＰ（トップ）
$PCRANKID_01 = '1';	#ＷＲＳ（ワースト）



#Ｅメール形式区分ＩＤ
$PCEMAILTYPEID_110 = '110';	#テキスト形式
$PCEMAILTYPEID_120 = '120';	#ＨＴＭＬ形式


#ＤＭクリック区分ＩＤ
$PCDMFLG_00 = '0';	#ＤＭのＵＲＬ、未クリック
$PCDMFLG_01 = '1';	#ＤＭのＵＲＬ、クリック済み


#懸賞評価ＩＤ
$PCPZCHKID_110 = '110';	#応募方法
$PCPZCHKID_210 = '210';	#応募形式
$PCPZCHKID_220 = '220';	#応募のしやすさ
$PCPZCHKID_230 = '230';	#当選者の合計
$PCPZCHKID_310 = '310';	#選考方法
$PCPZCHKID_320 = '320';	#豪華度
$PCPZCHKID_330 = '330';	#事務局評価



#管理者ユーザーＩＤ
$PCSYSTEMUSER_10 = '0000000S';  #サンプル
#$PCSYSTEMUSER_20 = '0000000J';  #ジーン
#$PCSYSTEMUSER_30 = '0000000L';  #メールログ
$PCSYSTEMUSER_99 = 'ZZZZZZZZZZ';  #新規登録（ゲスト）



#乗せ変えＵＲＬ
$PCNOSEKAEURL = 'http://d-up2000.com/M/MM.CGI/SC=R&U=URL&M=MLM';
$PCNOSEKAEURL2 = 'http://d-up2000.com/O/om.cgi/SC=K&u=URL&n=l&m=MLM';



##################テストと本番で切り替えるここから##############




##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/m';	#通常
#$PCSSL_30 = 'http://anetm.com/test/d';	#ＳＳＬ
#$PCSSL_40 = 'http://anetm.com/test/d';	#通常
#$PCSSL_50 = 'http://anetm.com/test/s';	#ＳＳＬ
#$PCSSL_60 = 'http://anetm.com/test/s';	#通常
#$PCSSL_70 = 'http://anetm.com/test/o';	#ＳＳＬ
#$PCSSL_80 = 'http://anetm.com/test/o';	#通常


##新型スーパードメイン
#本番環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/l/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/l/m';	#通常
#$PCSSL_30 = 'http://anetm.com/l/d';	#ＳＳＬ
#$PCSSL_40 = 'http://anetm.com/l/d';	#通常
#$PCSSL_50 = 'http://anetm.com/l/s';	#ＳＳＬ
#$PCSSL_60 = 'http://anetm.com/l/s';	#通常
#$PCSSL_70 = 'http://anetm.com/l/o';	#ＳＳＬ
#$PCSSL_80 = 'http://anetm.com/l/o';	#通常

$PCSSL_10 = 'http://anetm.com/m';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/m';	#通常
$PCSSL_30 = 'http://anetm.com/d';	#ＳＳＬ
$PCSSL_40 = 'http://anetm.com/d';	#通常
$PCSSL_50 = 'http://anetm.com/s';	#ＳＳＬ
$PCSSL_60 = 'http://anetm.com/s';	#通常
$PCSSL_70 = 'http://anetm.com/o';	#ＳＳＬ
$PCSSL_80 = 'http://anetm.com/o';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/o/images';

$PCIMAGFILE = './images';



#ホームテスト環境
#$PCHOME_10 = 'http://www.anetm.com/test/o';
#$PCHOME_20 = 'http://www.anetm.com/test/d';
#$PCHOME_30 = 'http://www.anetm.com/test/o';   #オプトイン
#$PCHOME_40 = 'http://www.anetm.com/test/o/presentbank';   #懸賞サイト


#ホーム本番環境
$PCHOME_10 = 'http://www.anetm.com/o';
$PCHOME_20 = 'http://www.anetm.com/d';
$PCHOME_30 = 'http://www.anetm.com/o';   #オプトイン
$PCHOME_40 = 'http://www.anetm.com/o/presentbank';   #懸賞サイト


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

require "$PCMOJPATH/SQL/SQL5010.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6020.CGI";

require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6071.CGI";


require "$PCMOJPATH/SQL/SQL6100.CGI";
require "$PCMOJPATH/SQL/SQL6120.CGI";
require "$PCMOJPATH/SQL/SQL6140.CGI";

require "$PCMOJPATH/SQL/SQL6250.CGI";

require "$PCMOJPATH/SQL/SQL6310.CGI";
require "$PCMOJPATH/SQL/SQL6320.CGI";
require "$PCMOJPATH/SQL/SQL6330.CGI";
require "$PCMOJPATH/SQL/SQL6340.CGI";
require "$PCMOJPATH/SQL/SQL6350.CGI";
require "$PCMOJPATH/SQL/SQL6360.CGI";
require "$PCMOJPATH/SQL/SQL6380.CGI";
require "$PCMOJPATH/SQL/SQL6390.CGI";
require "$PCMOJPATH/SQL/SQL6400.CGI";

require "$PCMOJPATH/SQL/SQL6540.CGI";

require "$PCMOJPATH/SQL/SQLS700.CGI";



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

##メールアドレス登録数

	$ls_sql1 = "select trim(EMAIL) as E1 ,count(*) from ANM_MEMB_KHN ";
	$ls_sql1 .= "where DATAFLG<>30 and MEMBSTS=10 ";
	$ls_sql1 .= "group by EMAIL having count(*)>1 ";
	$sth = $objDbh->prepare($ls_sql1) or die "Can't prepare $ls_sql1: $objDbh->errstr\n";
	$rv = $sth->execute ;
	#件数の獲得
	$reccount = $sth->rows;
	$intRet = $reccount;
	$sthm=$sth;

	if ($intRet eq 0){
	#メンバー該当なし

		$Mailtitle = "【データ整合性チェックして問題ありません。】 $now ";

		$recipient = $PCEMAIL_S200;
		$Head = "$Mailtitle";

#		use MIME::Base64;
#		$mimed = encode_base64($Head);
#
#		&jcode'convert(*Head, "jis");
#
#		chomp $mimed;
#		$Head = "=?ISO-2022-JP?B?".$mimed."?=";


		open MAIL , "|$nkfpath -j | $sendmail -t " or die "メール送信処理失敗\n";
		#open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";

		print MAIL "From: $PCEMAIL_S200\n";
		print MAIL "To: $PCEMAIL_L100\n";


		#print MAIL "Cc: $PCEMAIL_X100\n";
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
		#$Mailbody .= "お疲れ様です。アイネットマコトスタッフ一同様。\n";
		$Mailbody .= "$now 現在のanetm.com\n";
		$Mailbody .= "\n";
		$Mailbody .= "データ整合性チェックして問題ありませんでした。\n";
		$Mailbody .= "==================\n";
		$Mailbody .= "以下は、データ整合性チェック内容です。\n";
		$Mailbody .= "■メールアドレスの重複チェック\n";
		$Mailbody .= "\n";
		$Mailbody .= "以上、取り急ぎご連絡いたします。\n";
		$Mailbody .= "\n";


		#&jcode'convert(*Mailbody, "jis");

		print MAIL "$Mailbody\n";

		close(MAIL);


	}else{
	#メールアドレスが重複して登録されている
	#この場合は、リカバリをしなければならない。
	#ただし、最初のを有効にして、
	#それ以降を脱会ステータスに切り替えていく


		$Mailtitle = "【重複リカバリ $intRet 件処理】 $now ";

		$recipient = $PCEMAIL_S200;
		$Head = "$Mailtitle";

#		use MIME::Base64;
#		$mimed = encode_base64($Head);
#
#		&jcode'convert(*Head, "jis");
#
#		chomp $mimed;
#		$Head = "=?ISO-2022-JP?B?".$mimed."?=";


		open MAIL , "|$nkfpath -j | $sendmail -t " or die "メール送信処理失敗\n";

		print MAIL "From: $PCEMAIL_S200\n";
		print MAIL "To: $PCEMAIL_L100\n";


		#print MAIL "Cc: $PCEMAIL_X100\n";
		print MAIL "Bcc: $PCEMAIL_V100\n";

		print MAIL "Subject: $Head\n";

		print MAIL "Return-Path: $PCEMAIL_S200\n";
		print MAIL "Errors-To: $PCEMAIL_S200\n";


		#print MAIL "X-Mailer: WEB MAKORIN Ver.1.00\n";
		print MAIL "Mime-Version: 1.0\n";
		print MAIL "Content-Transfer-Encoding: 7bit\n";
		print MAIL "Content-Type: text/plain; charset=iso-2022-jp\n\n\n";

		#$Mailbodyは、DSP_SYSBATMAILOKで作成されます。


		$Mailbody = "\n";
		#$Mailbody .= "お疲れ様です。アイネットマコトスタッフ一同様。\n";
		$Mailbody .= "$now 現在のanetm.com\n";
		$Mailbody .= "\n";
		$Mailbody .= "メールアドレスの重複しているメンバーがいましたので、\n";
		$Mailbody .= "重複している分をリカバリさせていただきました。\n";
		$Mailbody .= "該当したのは、$intRet件です。\n";
		$Mailbody .= "==================\n";
		$Mailbody .= "以下は、リカバリしたメールアドレスです。\n";
	

		while($ref = $sthm->fetchrow_hashref()) {

		#メールアドレスが重複して登録されている
		#この場合は、リカバリをしなければならない。
		#ただし、最初のを有効にして、
		#それ以降を脱会ステータスに切り替えていく

			$MEmail = $ref->{'E1'};

			$Mailbody .= "■$MEmail\n";

			$PistrSINGQSTR = $MEmail;
			COV_SINGQSTR();
			$MEmail=$PistrSINGQSTR;
			

			$PistrEMAIL=$MEmail;
			SQL_CHK_6010_EMAIL();
			$sthu = $sth;

			$r=0;
			while($ref = $sthu->fetchrow_hashref()) {

				$r++;
				#最初の１件目は、有効にするので、スキップする
				if ($r eq 1){

				}else{
				#２件目以降は、脱会ステータスにします。
				#脱会処理全般


	        			$MembID = $ref->{'MEMBID'};
	        			$Email = $ref->{'EMAIL'};


					SQL_UPD_6010_MEMBSTS();



					#さらに、ゲームも削除
					#クリアされます
					SQL_CHK_6100_MEMBID();


					#さらに、ゲームも削除
					#クリアされます
					SQL_CHK_6100_MEMBID();
					if ($intRet eq 0){
					#メンバー該当なし

						$Sogsts =0;

					}else{
					#検索ＯＫ

						$ref = $sth->fetchrow_hashref();
					       	$SogID = $ref->{'SOGID'};
					       	$SeqID = $ref->{'SEQID'};
					       	$MembID = $ref->{'MEMBID'};
					       	$Hname = $ref->{'HNAME'};
					       	$Login = $ref->{'LOGIN'};
					       	$Sogsts = $ref->{'SOGSTS'};
					       	$Hp = $ref->{'HP'};
					       	$Sp = $ref->{'SP'};
					       	$Hpmax = $ref->{'HPMAX'};
					       	$Spmax = $ref->{'SPMAX'};
					       	$Exp = $ref->{'EXP'};
					       	$Acp = $ref->{'ACP'};
					       	$Dfp = $ref->{'DFP'};



					}
					SQL_DEL_6100_MEMBID();
					SQL_DEL_6120_SOGIDSEQID();


				}

			}


		}

		$Mailbody .= "==================\n";
		$Mailbody .= "\n";
		$Mailbody .= "以上、取り急ぎご連絡いたします。\n";
		$Mailbody .= "\n";


		#&jcode'convert(*Mailbody, "jis");

		print MAIL "$Mailbody\n";

		close(MAIL);

	}


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>データ整合性チェック</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "データ整合性チェック　$now <br>\n";
	print "完了しました。<br> \n";
	print "</body>\n";
	print "</HTML>\n";

exit;
