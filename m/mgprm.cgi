#!/usr/local/bin/perl
##########################################
#  Ｒｅｑｕｅｓｔｅｍ メイン　ＣＧＩ  2000.03.25
#  
#  			requestem
#  			Makoto.Tsurumaru
##########################################

##モジュールのパス
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

#$PCMOJPATH='/home/homepage/public_html/l/o';
$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';

#push(@INC, "/home/homepage/public_html/l/o");

use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	#ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=length($load_average);


	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 eq 'load average:' ){

			$Spoint=$Spoint+11;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				if ($SStr eq ',' ){
					last;
				}
				$Spoint=$Spoint+$SLength;
				$SStr=substr($load_average,$Spoint,1);
				
				$ld_ave1.= $SStr

			}

		}
	
	}	

	$ld_ave = $ld_ave1;
	$ld_ave = $ld_ave + 0;
	 
require "$PCMOJPATH/SUB/SUB.CGI";



#共通定数宣言#############################


#ＣＧＩの名称
$PCCGINAME_00='mg.cgi';

$PCTABLE_6010 = 'ANM_MEMB_KHN';	  ##ユーザー基本

$PCTABLE_6050 = 'ANM_MEMB_GPL';	  ##ＧＰログ
######$PCTABLE_6050 = 'ANM_MEMB_GPL2';	  ##最新メッセージマスタ
$PCTABLE_6060 = 'ANM_MEMB_VPL';	  ##最新メッセージマスタ

##バーチャルコネクションＧＰランキング交換テーブル
$PCTABLE_6970 = 'ANM_GPODERID_MSI';	  ##バーチャルコネクションＧＰランキング交換テーブル情報明細

##ツクル君のスピードくじ（すべてのメール発行ログ）
$PCTABLE_6968 = 'ANM_SPDMEMB_MST';	  ##スピードくじオーダーＩＤ値発行ログ
$PCTABLE_8040 = 'WEB_USRANS_LOG';	#選択問題

#紹介ＩＤ
$PCSYID_10 = '10';	#Ｏｐｔｉｎユーザー;
$PCSYID_20 = '20';	#めるＣＯＭユーザー;
$PCSYID_99 = '99';	#紹介者なし;



#Ｒｅｑ交換ログ区分
$PCLOGVPKBN_00 = '0';	#受信、オーナー
$PCLOGVPKBN_10 = '10';	#クリック
$PCLOGVPKBN_20 = '20';	#バーチャルコネクション宝くじ交換
$PCLOGVPKBN_90 = '90';	#管理者による付与、減算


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


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/m/images';

$PCIMAGFILE = './images';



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
require "jcode.pl";
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';

require "$PCMOJPATH/SUB/CON_ANMDB.CGI";

require "$PCMOJPATH/SQL/SQL6010.CGI";
require "$PCMOJPATH/SQL/SQL6050.CGI";
require "$PCMOJPATH/SQL/SQL6060.CGI";

require "$PCMOJPATH/SQL/SQL6970.CGI";

require "$PCMOJPATH/SQL/SQL6968.CGI";
require "$PCMOJPATH/SQL/SQL8040.CGI";

require "$PCMOJPATH/SQL/SQLS700.CGI";
require "$PCMOJPATH/SQL/SQLADMIN.CGI";

use Fcntl;
#ＤＢＩインターフェース
#ＭＳＱＬを利用するために使います
use DBI;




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

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<title>期間指定ＧＰログ処理</title>\n";
	print "</HEAD>\n";
	print "<body>\n";

	#いつから
	#if (length($SDaynam) eq 0){

#		$SDaynam='00000000';
	#}

	#いつまで
	#if (length($EDaynam) eq 0){

	#一ヶ月前

		#$EDaynam=$Trkymd;


		$Kyear = $year;
		$Kmon = $mon;
		$Kmday = $mday;

		$Kmon--;
		if ($Kmon < 1){
			$Kmon = 12;
			$Kyear--;
		}


		$Kyear = substr($Kyear+10000,1,4);
		$Kmon = substr($Kmon+100,1,2);
		$Kmday = substr($Kmday+100,1,2);

		$SDaynam = $Kyear.$Kmon.'01';

	    	$EDaynam = $Kyear.$Kmon.'31';

	#}




	#何位まで
	#if (length($Maxseq) eq 0){

		$Maxseq=1500;

	#}

	#ソート順
	#if (length($RankID) eq 0){

		#とっぷから
		$RankID=$PCRANKID_00;

	#}


	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	#登録日付をみます。
	if (length($SDaynam) eq 0 or length($EDaynam) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= $PCTABLE_6050.".TRKYMD ";
			$Kensak .= " >= '".$SDaynam."' ";
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " <= '".$EDaynam."' ";

		}else{
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " >= '".$SDaynam."' ";
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " <= '".$EDaynam."' ";
		}
	}

	#さらに、降順か、昇順か？
	if ($VRankID eq $PCRANKID_00){
	#昇順（トップから）

		#$Kensak .= " group by  ".$PCTABLE_6050.".TRKYMD ";
		#$Kensak .= " ,  ".$PCTABLE_6050.".MEMBID ";

		#$Kensak .= " group by  ".$PCTABLE_6050.".SUMGETGP ";
		#$Kensak .= " ,  ".$PCTABLE_6050.".MEMBID ";

		$Kensak .= " group by  ".$PCTABLE_6050.".MEMBID ";
		$Kensak .= " order by  SUMGETGP desc";


	}elsif ($VRankID eq $PCRANKID_01){
	#降順（ワーストから）

		#$Kensak .= " group by  ".$PCTABLE_6050.".TRKYMD desc";
		#$Kensak .= " ,  ".$PCTABLE_6050.".MEMBID ";

		#$Kensak .= " group by  ".$PCTABLE_6050.".SUMGETGP desc";
		#$Kensak .= " ,  ".$PCTABLE_6050.".MEMBID ";

		$Kensak .= " group by  ".$PCTABLE_6050.".MEMBID ";
		$Kensak .= " order by SUMGETGP  ";

	}


	#テーブルフルのエラーが発生しているので、ディスクに書き込みます。
	SQL_ADMIN_SQL_BIG_TABLES_D();

	$PistrKENSAK = $Kensak;
	SQL_CHK_6050_SUMRANKKENSAK();

	$sthm = $sth;
	$Rnk=0;

	#print "<table width =450 border=0 >\n";

	$Step=1;




#交換フラグ
	$Rnk_1=0;
	$Rnk_2=0;
	#$Rnk_3=0;
	$Rnk_7=0;
	$Rnk_33=0;
	$Rnk_77=0;

	$Rnk_100=0;
	$Rnk_150=0;
	$Rnk_200=0;
	$Rnk_250=0;
	$Rnk_300=0;

	$RnkVp_1=2000;
	$RnkVp_2=2000;
	#$RnkVp_3=2000;
	$RnkVp_7=2000;
	$RnkVp_33=2000;
	$RnkVp_77=2000;

	$RnkVp_100=2000;
	$RnkVp_150=2000;
	$RnkVp_200=2000;
	$RnkVp_250=2000;
	$RnkVp_300=2000;

	$GpSyori='';

	$Syohin='図書券 2,000円分';

	require "$PCMOJPATH/MAIL/MAIL_BATMAILBCC.CGI";


	if ($intRet eq 0){
		print "ＧＰ登録されておりません。 <br>\n";
	}
	else {



		$Oldsumpnt=-1;
		print "ランキング";
		print ", ハンドル名\n";
		print ", ＧＰ\n";

		print ", メールアドレス\n";
		print ", ログイン回数\n";
		print ", 入会日\n";
		print ", 最終ログイン日\n";
		print ", 現在ステータス\n";

		while($ref = $sthm->fetchrow_hashref()) {

			print "<font size=2>\n";


	        	$Sumpnt = $ref->{'SUMGETGP'};
	        	$Sumcnt = $ref->{'COUNTGETGP'};
	        	$VMembID = $ref->{'MEMBID'};


			#メンバー検索します
			#$PistrMEMBID=$VMembID;
			#SQL_CHK_6010_MEMBIDALLSTS();
			#メンバー検索します
			$PistrMEMBID=$VMembID;
			SQL_CHK_6010_MEMBID();

       			$Vp = 0;
       			$VVp = 0;

			if ($intRet eq 0){


				#次のループに入る
				print "</font >\n";
				next;


			}else{
				while($ref = $sth->fetchrow_hashref()) {

			        	$Hname = $ref->{'HNAME'};
	        			$VEmail = $ref->{'EMAIL'};
	        			$VMembsts = $ref->{'MEMBSTS'};
	        			$VLogin = $ref->{'LOGIN'};
	        			$VTrkymd = $ref->{'TRKYMD'};
	        			$VTrktim = $ref->{'TRKTIM'};
	        			$VNkyymd = $ref->{'NKYYMD'};
	        			$VNkytim = $ref->{'NKYTIM'};
	        			$VVp = $ref->{'VP'};

				}
			}


			if ($Oldsumpnt eq $Sumpnt){
				$Step=$Step+1;
			}else{

				print "<hr>\n";
				$Rnk=$Rnk+$Step;
				$Step=1;
				$Oldsumpnt = $Sumpnt;

			}

			if ($Rnk >$Maxseq){
				last;
			}

			#ハンドル名
			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;


			#print "$Rnk 位\n";
			#print " , $THname 様\n";
			#print " , $Sumpnt GP\n";


			#バーチャルコネクションの場合
			#print " , $VEmail \n";
			#print " , $VLogin 回LOGIN \n";
			#print " , $VNkyymd に入会\n";
			#print " , $VTrkymd に最終LOGIN\n";

			if ($VMembsts eq $PCMEMBSTS_10){

				#print " , <font color=#0000FF> 有効</font>\n";

				if ($Rnk_1 eq 0){
					if ($Rnk >= 1){
						#レキューを付与します。
						#

						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_1;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=1;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_1=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";




			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;

			#テスト
			#$MEmail = 'makorin@anetm.com';


						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();

					}
				}elsif ($Rnk_2 eq 0){
					if ($Rnk >= 2){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_2;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();


					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=2;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_2=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";


			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;

			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();

					}
				}elsif ($Rnk_7 eq 0){
					if ($Rnk >= 7){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_7;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=7;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_7=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";


			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";


						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();

					}
				}elsif ($Rnk_33 eq 0){
					if ($Rnk >= 33){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_33;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=33;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_33=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();

					}
				}elsif ($Rnk_77 eq 0){
					if ($Rnk >= 77){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_77;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=77;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_77=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();


					}




				}elsif ($Rnk_100 eq 0){
					if ($Rnk >= 100){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_100;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=100;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_100=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();



					}






				}elsif ($Rnk_150 eq 0){
					if ($Rnk >= 150){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_150;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=150;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_150=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();



					}


				}elsif ($Rnk_200 eq 0){
					if ($Rnk >= 200){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_200;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=200;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_200=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();


					}


				}elsif ($Rnk_250 eq 0){
					if ($Rnk >= 250){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_250;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=250;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_250=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();

					}




				}elsif ($Rnk_300 eq 0){
					if ($Rnk >= 300){
						#レキューを付与します。
						#
						$WVMembID=$MembID;
						$MembID=$VMembID;

						$Vpcov=$RnkVp_300;

						$VVp=$VVp+$Vpcov;

						$Vp=$VVp;

					#	#管理者によるＲｅｑ付与、または減算
					#	$Getvpf=$Vpcov;
					#	$Vpkbn=$PCLOGVPKBN_90;
					#	#ログに書き出します。
					#	SQL_INS_6060_GETVPVPKBN();

					#	#Ｒｅｑを更新します。
					#	SQL_UPD_6010_MEMBVP();

					#交換テーブルに追加して、能動的な交換を求めます

						#オーダーは、日付を登録
						$OderID=$SDaynam.$EDaynam;

						#順位
						$SeqID=300;

						#ステータス
						$Mosts=0;
			
						#名称
						$Tkrvpnam="$SeqID 位 $THname 様 $Sumpnt GPで $Syohin 賞品に ご当選しました。\n";

						$PistrSINGQSTR = $Tkrvpnam;
						COV_SINGQSTR();
						$Tkrvpnam=$PistrSINGQSTR;

						#交換が可能なReq
						$WWVp=$Vp;
						$Vp=$Vpcov;

						SQL_INS_6970_ODERIDSEQIDMEMBID();


						$Vp=$WWVp;

						$MembID=$WVMembID;

						$Rnk_300=1;

						#print " , $Vp Req に $Syohin 送付対象となりました\n";

						$GpSyori .= "$Rnk 位, $VEmail , $THname, $Syohin 送付対象 \n";



			##当選通知メール
						$MEmail = $VEmail;

						$Mailtitle = '全国共通図書券　２，０００円分ご当選、おめでとうございます。';
						$Mailfrom = $PCEMAIL_R100;
						
						$Vtext = "$Hname  様 \n";
						$Vtext .= "\n";
						$Vtext .= "こちらは、バーチャルコネクション運営事務局です。\n";
						$Vtext .= "\n";
						$Vtext .= "いつも、バーチャルコネクションをご利用いただきまして、\n";
						$Vtext .= "大変ありがとうございます。\n";
						$Vtext .= "\n";

						$Vtext .= "$Rnk 位 $Hname 様 $Sumpnt GPで\n";
						$Vtext .= " 図書券 2,000円分 賞品に ご当選しました。\n";
						$Vtext .= "ご当選、おめでとうございます。\n";
						$Vtext .= "\n";
						$Vtext .= "商品名\n";
						$Vtext .= "全国共通図書券  ２，０００円分\n";
						$Vtext .= "\n";
						$Vtext .= "▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼▼\n";
						$Vtext .= "バーチャルコネクションでは、\n";
						$Vtext .= "$Kyear/$Kmon/01～$Kyear/$Kmon/末日 までの 月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "１位 , ２位 , ３位 , ７位 , ７７位 の方（同順の場合は抽選です。）\n";
						$Vtext .= "さらに！ １００位 , １５０位 , ２００位 , ２５０位 , ３００位 の方も！\n";
						$Vtext .= "図書券 2,000円分 を合計１０名様にプレゼント！\n";
						$Vtext .= "※ 締切 $Kyear/$Kmon/末日。\n";
						$Vtext .= "※ 当選者へは、メールにてご連絡差し上げます 。\n";
						$Vtext .= "▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲\n";
						$Vtext .= "\n";
						$Vtext .= "つきましては、お客様への商品の発送を行いたく、\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "●ご登録ハンドル名（Virtual Connection）\n";
						$Vtext .= "●ご登録メールアドレス（Virtual Connection）\n";
						$Vtext .= "●ご氏名（本名）\n";
						$Vtext .= "●ご住所\n";
						$Vtext .= "●連絡先電話番号\n";
						$Vtext .= "●当選のコメント\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "をお知らせください。\n";
						$Vtext .= "\n";
						$Vtext .= "当選のコメントは、当ページ上にてあわせて発表\させていただきます。\n";
						$Vtext .= "ご登録ハンドル名と、ご登録メールアドレスは、\n";
						$Vtext .= "Virtual Connectionをご利用のものをお知らせください。\n";
						$Vtext .= "間違いがございますと、確認の作業が行えません。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "送付先情報は、$year/$mon/09までにお知らせください。\n";
						$Vtext .= "期日を越えますと、キャンセル扱いとなりますので、ご了\承\ください。\n";
						$Vtext .= "\n";
						$Vtext .= "月間ＧＰランキングで、\n";
						$Vtext .= "図書券 2,000円分 を５名様にプレゼント！\n";
						$Vtext .= "次回も準備しておりますので、\n";
						$Vtext .= "あわせて楽しみにしていてください。\n";
						$Vtext .= "\n";
						$Vtext .= "以上、取り急ぎご連絡いたいます。\n";
						$Vtext .= "\n";
						$Vtext .= "\n";
						$Vtext .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
						$Vtext .= "アイネットマコト ：代表\  鶴丸\n";
						$Vtext .= "(^^)>AT-LINK専用サーバ・サービス正規代理店\n";
						$Vtext .= " http://anetm.com/ATLINK/\n";
						$Vtext .= "・24時間監視付・迅速なサポート体制・高速専用WEBサーバ販売\n";
						$Vtext .= "(^^)>ソ\フト受託開発・サーバセットアップ\n";
						$Vtext .= "・IT関連開発・サポート・クライアントサーバアプリケーション開発\n";
						$Vtext .= "(^^)>Virtual Connection\n";
						$Vtext .= "・ITコミュニティサービス・ターゲットメールサービス\n";
						$Vtext .= " http://anetm.com/m/\n";
						$Vtext .= "\n";
						$Vtext .= " mailto: $PCEMAIL_R100\n";
						$Vtext .= " Tel: 0955-65-9717\n";
						$Vtext .= " Fax: 0955-65-9718\n";
						$Vtext .= "\n";
						$Vtext .= "Virtual Connection  ： Ai Net Makoto. All rights reserved.\n";
						$Vtext .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";



						$Melmagx = $Vtext;

					#さらに、最後のフッターに、メッセージを付与します。
						$Mailbody = "\n";
						$Mailbody .= "$Melmagx\n";
						$Mailbody .= "\n";

						$Retmail = $PCEMAIL_R100;
						$Errmail = $PCEMAIL_R100;
						$Repmail = $PCEMAIL_R100;
			#テスト
			#$MEmail = 'makorin@anetm.com';
						print " $Retmail , $Errmail , $Repmail , $MEmail , $Mailfrom , $Mailtitle <br>\n";
						print " $Melmagx <br>\n";

						MAIL_BATMAILBCC();


					}
				}


			}elsif ($VMembsts eq $PCMEMBSTS_30){
				print " , <font color=#FF0000> 脱会</font>\n";
			}elsif ($VMembsts eq $PCMEMBSTS_40){
				print " , <font color=#FF0000> 停止</font>\n";
			}

			#print "<input type=hidden value=$VMembID$VEmail>\n";

			print "<br>\n";

			print "</font >\n";

		}
	}



	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	#登録日付をみます。
	if (length($SDaynam) eq 0 or length($EDaynam) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= $PCTABLE_6050.".TRKYMD ";
			$Kensak .= " >= '".$SDaynam."' ";
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " <= '".$EDaynam."' ";

		}else{
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " >= '".$SDaynam."' ";
			$Kensak .= " AND ".$PCTABLE_6050.".TRKYMD ";
			$Kensak .= " <= '".$EDaynam."' ";
		}
	}


	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif width=109 height=109 ><br>\n";


	$sthm = $sth;
	$Rnk=0;

	#print "<table width =450 border=0 >\n";

	$Step=1;

	#削除を実行します。
	$PistrKENSAK = $Kensak;
##	SQL_DEL_6050_KENSAK();
	print "実行ＳＱＬ文：<br>$query<br>\n";

	print "        <hr color=#00FF00 size=15>\n";
	print "$SDaynam から $EDaynam までＧＰログの物理削除実行 完了！ <br>\n";



	#スピードくじの定期コンプレス
	$PistrTRKYMD = $SDaynam;
	SQL_DEL_6968_TRKYMD();
	print "実行ＳＱＬ文：<br>$query<br>\n";

	print "        <hr color=#00FF00 size=15>\n";
	print "$SDaynam  までスピードくじログの物理削除実行 完了！ <br>\n";


	#カルトクイズの定期コンプレス
	$PistrTRKYMD = $EDaynam;
	SQL_DEL_8040_TRKYMD();
	print "実行ＳＱＬ文：<br>$query<br>\n";

	print "        <hr color=#00FF00 size=15>\n";
	print "$EDaynam  までカルトクイズの物理削除実行 完了！ <br>\n";




#発表ページの作成
	$file = "$PCMOJPATH/gprank.htm";
	#書きこむ
	#if (!open(OUT,">>$file")) { &error('システムエラー','ファイルを書きこみオープンできません.'); }
	open(OUT,">$file") || die "Busy! : $!\n";
	#print "エラー $file<br>\n";
	$rr=8;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID < 4 ){
	#わらう
		$YImagefile='warau';
	#}elsif ($RndmsgID eq 1 ){
	##ごきげんななめ
	#	$YImagefile='karuibyoki';
	#}elsif ($RndmsgID eq 2 ){
	##超ごきげんななめ
	#	$YImagefile='omoibyoki';
	#}elsif ($RndmsgID eq 3 ){
	##ショック
	#	$YImagefile='syock';
	}else{
	#しらふ
		$YImagefile='';
	}


	$PistrODERID=$OderID;
	SQL_CHK_6970_ODERID();
	if ($intRet eq 0){

		#現在、ＧＰランキングは開催されておりません。

		print OUT "<HTML>\n";
		print OUT "<HEAD>\n";
		print OUT "<TITLE>バーチャルコネクション $OderID </TITLE>\n";
		print OUT "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print OUT "</HEAD>\n";
		print OUT "<body>\n";
		print OUT "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";

		print OUT "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif width=109 height=109 ><br>\n";
		print OUT "<h3>$Trkymd $Trktim現在<font color=#0000FF>ＧＰランキング賞品は開催されておりません。</font></h3><br>\n";


		print OUT "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
		print OUT "</body>\n";
		print OUT "</HTML>\n";
		
	}
	else {



		$YMOderID=substr($OderID,8,6);

		$YMOderIDYEAR=substr($OderID,8,4);
		$YMOderIDMON=substr($OderID,12,2);

		print OUT "<HTML>\n";
		print OUT "<HEAD>\n";
		print OUT "<TITLE>バーチャルコネクション $YMOderIDYEAR年 $YMOderIDMON月  月間ＧＰランキング当選者の発表\ </TITLE>\n";
		print OUT "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print OUT "</HEAD>\n";
		print OUT "<body>\n";
		print OUT "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";


		print OUT "<br>\n";

		#print OUT "<a href=\"index.htm\">\n";
		#print OUT "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
		#print OUT "</a>\n";
		#print OUT "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><br>\n";
		print OUT "<font color=#9966FF size=3>バーチャルコネクション $YMOderIDYEAR年 $YMOderIDMON月 月度 月間ＧＰランキング当選者の発表\ </font><br>\n";

		#print OUT "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif >\n";
		#print OUT "「引き換えするには、ユーザールームにログインしてねっ。」<br>\n";



		$sthm = $sth;
		#$Rnk=0;

		print OUT "<br>\n";

		#$Step=1;

		if ($intRet eq 0){
			print OUT "今回の月間ＧＰランキングはありません。 <br>\n";
		}
		else {



			#$Oldsumpnt=-1;
			print OUT "<b>等賞 当選者 当選者のコメント</b>";
			print OUT "<hr color=#6633FF>\n";
			while($ref = $sthm->fetchrow_hashref()) {


		        	$Vp = $ref->{'VP'};
		        	$SeqID = $ref->{'SEQID'};
		        	$Tkrvpnam = $ref->{'TKRVPNAM'};


				$PistrTAGSTR = $Tkrvpnam;
				COV_TAGSTR();
				$TTkrvpnam=$PistrTAGSTR;

				print OUT "$TTkrvpnam";
				print OUT "<br>\n";
				print OUT "おめでとうございます。<br>\n";
				print OUT "<br>\n";
				print OUT "<font size=2 color=#FF0000>メールにて確認中。</font>\n";
				print OUT "<hr color=#6633FF>\n";


				#print OUT "$Rnk 位\n";
				#print OUT " , $THname 様\n";
				#print OUT " , $Sumpnt Ｒｅｑ\n";

				#print OUT "<input type=hidden value=$VMembID$VEmail>\n";

				#print OUT "<br>\n";

			}
		}

		print OUT "\n";
		#print OUT "<hr color=#6633FF>\n";
		print OUT "<a href=\"index.htm\">\n";
		print OUT "詳しくは、こちらをご覧ください。\n";
		print OUT "</a>\n";
		print OUT "<br>\n";
		print OUT "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
		print OUT "</body>\n";
		print OUT "</HTML>\n";




	}

	close(OUT);


	$Mailtitle = "【MG】 $now 現在のanetm.com";

	$recipient = $PCEMAIL_S200;
	$Head = "$Mailtitle";
	&jcode'convert(*Head, "jis");
	open MAIL , "|$sendmail -t " or die "メール送信処理失敗\n";
	print MAIL "Subject: $Head\n";
	print MAIL "From: $PCEMAIL_S200\n";
	print MAIL "To: $PCEMAIL_L100\n";
	print MAIL "Cc: $PCEMAIL_X100,$PCEMAIL_X200\n";
	print MAIL "Bcc: $PCEMAIL_V100,$PCEMAIL_V200\n";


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
	$Mailbody .= "ＧＰランキング処理を実施しました。\n";
	$Mailbody .= "以下は、詳細\n";
	$Mailbody .= "$GpSyori\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "$SDaynam から $EDaynam までＧＰログの物理削除実行 完了！ \n";
	$Mailbody .= "$SDaynam  までスピードくじログの物理削除実行 完了！ \n";


	&jcode'convert(*Mailbody, "jis");


	print MAIL "$Mailbody\n";

	close(MAIL);


	#print "Content-type: text/html\n\n";
	#print "<HTML>\n";
	#print "<HEAD>\n";
	#print "<TITLE>メッセージ</TITLE>\n";
	#print "</HEAD>\n";
	#print "<body>\n";
	print "サービスの状況配信　$now <br>\n";
	print "完了しました。<br> \n";
	print "</body>\n";
	print "</HTML>\n";


exit;
