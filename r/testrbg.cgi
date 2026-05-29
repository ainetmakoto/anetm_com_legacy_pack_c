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

$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';

require "$PCMOJPATH/SUB/SUB.CGI";


#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='r.cgi';
$PCCGINAME_01='s.cgi';
$PCCGINAME_02='m.cgi';
$PCCGINAME_03='mbg.cgi';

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

$PCTABLE_6000 = 'RGM_KMEMB_KHN';  ##仮ユーザー基本
$PCTABLE_6010 = 'RGM_MEMB_KHN';	  ##ユーザー基本
$PCTABLE_6013 = 'RGM_MEMB_ADP';	  ##ユーザー基本
$PCTABLE_6017 = 'RGM_MEMB_MGZ';  ###マガジン購読マスタ
$PCTABLE_6020 = 'RGM_MEMBID_MST';  ##次のメンバーＩＤの最大値（１レコードマスタ）

$PCTABLE_6037 = 'RGM_EMAIL_MGZ';  ###マガジン購読マスタ（メールアドレスのみ、他の懸賞から自主配信対応用）

$PCTABLE_6050 = 'RGM_MEMB_GPL';	  ##ＧＰログ
$PCTABLE_6060 = 'RGM_MEMB_VPL';	  ##最新メッセージマスタ

$PCTABLE_6066 = 'RGM_MEMBEMAIL_NGS';	  ##宛名不明ログ
$PCTABLE_6067 = 'RGM_EMAIL_NGS';	  ##宛名不明ログ（フリー）

$PCTABLE_6071 = 'RGM_ODERID_MST';	  ##ポイント変換オーダーテーブル（オーダーID採番用１レコード）

$PCTABLE_6140 = 'SOG_SOG_MSG';	  ##最新メッセージマスタ

#広告とメッセージマスタ
$PCTABLE_6190 = 'ANM_ADCONT_MST';  ##広告とメッセージマスタ
$PCTABLE_6191 = 'ANM_ADCONT_MSI';  ##広告とメッセージマスタ（メッセージ）

###マスタ関連　１０００、６２００～６６００
$PCTABLE_6470 = 'ANM_RANK_MST';  ##ＲＡＮＫマスタ
$PCTABLE_6480 = 'ANM_MAILTYPE_MST';  ##Ｅメールタイプマスタ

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
$PCMGZID_01 = '1';	#会報誌
$PCMGZID_02 = '2';	#予\告通知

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
$PCEMAIL_R150 = 'bingo@anetm.com';
$PCEMAIL_R510 = 'netcon@anetm.com';
$PCEMAIL_S100 = 'system@anetm.com';
$PCEMAIL_S200 = 'sysman@anetm.com';
$PCEMAIL_S210 = 'bingoman@anetm.com';
$PCEMAIL_S300 = 'syserr@anetm.com';
$PCEMAIL_S400 = 'emailerr@anetm.com';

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
#$PCSSL_10 = 'http://anetm.com/test/r';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/r';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/r';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://asobomail.co.jp/a/images';

$PCIMAGFILE = './images';



#ホームテスト環境
#$PCHOME_10 = 'http://anetm.com/test/r';


#ホーム本番環境
$PCHOME_10 = 'http://anetm.com/r';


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




require "$PCMOJPATH/SUB/CON_RGMDB.CGI";

require "$PCMOJPATH/SQL/SQL1000.CGI";


require "$PCMOJPATH/SQL/SQL3410.CGI";
require "$PCMOJPATH/SQL/SQL3412.CGI";
require "$PCMOJPATH/SQL/SQL3420.CGI";
require "$PCMOJPATH/SQL/SQL3430.CGI";
require "$PCMOJPATH/SQL/SQL3440.CGI";

require "$PCMOJPATH/SQL/SQL5010.CGI";

require "$PCMOJPATH/SQL/SQL6000.CGI";
require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6013.CGI";
require "$PCMOJPATH/SQL/SQL6017.CGI";
require "$PCMOJPATH/SQL/SQL6020.CGI";

require "$PCMOJPATH/SQL/SQL6037.CGI";

require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6066.CGI";
require "$PCMOJPATH/SQL/SQL6067.CGI";

require "$PCMOJPATH/SQL/SQL6071.CGI";

require "$PCMOJPATH/SQL/SQL6140.CGI";

require "$PCMOJPATH/SQL/SQL6190.CGI";
require "$PCMOJPATH/SQL/SQL6191.CGI";

require "$PCMOJPATH/SQL/SQL6470.CGI";
require "$PCMOJPATH/SQL/SQL6480.CGI";

require "$PCMOJPATH/SQL/SQL6910.CGI";
require "$PCMOJPATH/SQL/SQL6914.CGI";
require "$PCMOJPATH/SQL/SQL6915.CGI";
require "$PCMOJPATH/SQL/SQL6920.CGI";
require "$PCMOJPATH/SQL/SQL6930.CGI";
require "$PCMOJPATH/SQL/SQL6931.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";

require "$PCMOJPATH/SQL/SQL6970.CGI";

require "$PCMOJPATH/RGM_SELECT.CGI";
#require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
#require "$PCMOJPATH/DSP/DSP_RGMADMINMAINMENU.CGI";


require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

require "$PCMOJPATH/SQL/SQLADP6010.CGI";
require "$PCMOJPATH/SQL/SQLADP6019.CGI";

require "$PCMOJPATH/SQL/SQLADP6190.CGI";
require "$PCMOJPATH/SQL/SQLADP6191.CGI";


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
	CON_RGMDB();



##開始位置
$Maxseq='0000000010';


##開始日付（配信ログは、この日付で更新していきます）
$Maxseq3=$Trkymd;




#$Msgnam="┌─────────────────────────────┐\n│いつもご愛読頂きまして誠に有難うございます。\n│この度名称が\n│\n│「My Present Bank」から「メールマガジン」\n│\n│へと変更となりました。リニューアルに伴いまして今まで以上に\n│貴方好みの情報をお送りできるようになりました。\n│ご期待ください。\n└─────────────────────────────┘\n";

$Msgnam="";

	 $| = 1;


	###########require "$PCMOJPATH/MAIL/MAIL_SUB_CHOICECLICK.CGI";
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
#	require "$PCMOJPATH/MAIL/MAIL_HTMLBATMAIL.CGI";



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


	       	$TyusenF1 = $ref->{'F1'};
	       	$TyusenF2 = $ref->{'F2'};
	       	$TyusenF3 = $ref->{'F3'};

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






###退避

		#最大シーケンス番号を取得します。
	       	$KONBingoID = $BingoID;
	       	$KONHcnt = $Hcnt;
	       	$KONMaxhcnt = $Maxhcnt;
	       	$KONFidn = $Fidn;

	       	$KONLcline1 = $Lcline1;
	       	$KONLcline2 = $Lcline2;


	       	$KONTyusenF1 = $TyusenF1;
	       	$KONTyusenF2 = $TyusenF2;
	       	$KONTyusenF3 = $TyusenF3;





		$KONBingoID=$BingoID;
		$KONHcnt=$Hcnt;












##もう一度検索します
##退避した変数でカバーします




		#最大シーケンス番号を取得します。
	       	$BingoID = $KONBingoID;
	       	$Hcnt = $KONHcnt;
	       	$Maxhcnt = $KONMaxhcnt;
	       	$Fidn = $KONFidn;

	       	$Lcline1 = $KONLcline1;
	       	$Lcline2 = $KONLcline2;


	       	$TyusenF1 = $KONTyusenF1;
	       	$TyusenF2 = $KONTyusenF2;
	       	$TyusenF3 = $KONTyusenF3;















		#ビンゴの案内メールを配信します。

		$MailtypeID = $PCEMAILTYPEID_110;

		$Msubject = "【EB】七福神のメールでビンゴからのお知らせ";
		$Mfrom = $PCEMAIL_R150;


		$PistrBINGOID=$BingoID;
		SQL_CHK_3440_BINGOIDALLGROUPBINGOIDMEMBID();
		$sthm = $sth;

		#参加メンバー数
		$SankamembCnt=0;

		$XZHcnt=$Hcnt;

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

					

				##抽選メールは、４回目、８回目、１２回目の合計３回配信する。（毎日できる）
				############### 14:00 17:00 21:00  22:00～13:00 までがビンゴカードを購入できる時間帯


					if ($Hcnt eq 8 or $Hcnt eq 12 or $Hcnt >= 15){ 
						

						$SankamembCnt++;
						print "$rrrr y:$MembID: → 今回メールを配信しました。 $TMEmail,$TMHname<br>\n";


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


		$Mailtitle = "【RB $SankamembCnt 件参加】 $now 現在のanetm.com";

		#$recipient = $PCEMAIL_S200;
		$Head = "$Mailtitle";
		&jcode'convert(*Head, "jis");
		open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
		print MAIL "Subject: $Head\n";
		print MAIL "From: $PCEMAIL_S210\n";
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
		$Mailbody .= "メールでビンゴ！\n";
		$Mailbody .= "$DELBingoID 回以前のログは削除されました。\n";
		$Mailbody .= "\n";
		$Mailbody .= "以下は、詳細\n";
		$Mailbody .= "$Keibasyori\n";
		$Mailbody .= "こんにちは！「メールでビンゴ」ご参加、ありがとうございます。\n";
		$Mailbody .= "\n";
		$Mailbody .= "さて、「メールでビンゴ抽選結果」のお知らせです。\n";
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
			$Mailbody .= " $Bingosubai 倍のＢＰ獲得チャンスです。\n";
		}else{
			$Mailbody .= " ノービンゴです。\n";
		}

		$Bingosuallbai = $Bingosubai * $Bingosulcbai;

		if ($Bingosulc >0){
			$Mailbody .= " さらに！ラッキーラインビンゴ により倍率が $Bingosulcbai 倍アップ！\n";
			$Mailbody .= " トータルで $Bingosuallbai 倍のＢＰ獲得チャンスです。\n";
		}

		$Mailbody .= " \n";
		$Mailbody .= "★今回までのビンゴ数の奇跡\n";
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
		$Mailbody .= "\n";
		$Mailbody .= "$OOatari\n";
		$Mailbody .= "\n";


		&jcode'convert(*Mailbody, "jis");


		print MAIL "$Mailbody\n";

		close(MAIL);

	}



	print "            <p align=\"center\"><b><font size=\"7\">抽選番号一覧</font></b></p>\n";
	print "            <b><font size=\"7\">$MFidnS</font></b>\n";


	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"7\">メールでビンゴが完了</font></b></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";

	print "</FORM>\n";
	print "</body>\n";
	print "</HTML>\n";

exit;
