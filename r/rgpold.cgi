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

$PCMOJPATH='/home/homepage/public_html/r';
#$PCMOJPATH='/home/homepage/public_html/test/r';


use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	#ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=sub_p16strlength($load_average);


	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=sub_p16strlength($SStr);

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


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/r';	#通常
$PCSSL_50 = 'http://anetm.com/s';	#ＳＳＬ
$PCSSL_60 = 'http://anetm.com/s';	#通常
$PCSSL_250 = 'http://anetm.com/p';	#ＳＳＬ
$PCSSL_260 = 'http://anetm.com/p';	#通常
$PCSSL_S60 = 'http://anetm.com/s2';	#ＳＳＬ
$PCSSL_S60 = 'http://anetm.com/s2';	#通常
$PCSSL_S250 = 'http://anetm.com/p2';	#ＳＳＬ
$PCSSL_S260 = 'http://anetm.com/p2';	#通常
$PCSSL_S350 = 'http://anetm.com/z2';	#ＳＳＬ
$PCSSL_S360 = 'http://anetm.com/z2';	#通常
$PCSSL_S560 = 'http://anetm.com/s3';	#ＳＳＬ
$PCSSL_S560 = 'http://anetm.com/s3';	#通常


##イメージファイルの格納場所
#$PCIMAGFILE = 'http://anetm.com/r/images';

$PCIMAGFILE = './images';

#日本語
require "jcode.pl";
require "mimew.pl";
#ユーティリティ
require 'UTIL.PL';
#use Fcntl;

#共通定数宣言#############################


require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();




	$RankID=$PCRANKID_00;
	#今月の懸賞対象
	$SDaynam=$year.$mon.'01';
	$EDaynam=$year.$mon.'31';
	$Maxseq=1000;

	#一ヶ月前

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


	if ( sub_p16strlength($MembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (sub_p16strlength($MembID) eq 0){
		}else{


			$PistrANGOTONUM=$MembID;
			COV_ANGOTONUM();
			$AMembID=$PistrANGOTONUM;


			#さらに、めるCOMメンバーIDの先頭に、０ずめして８桁にします。
			$KENSAKMcmmembID=$AMembID;
			$KENSAKMcmmembID = substr($KENSAKMcmmembID + 10000000000,1,10);

		}

	}

$MembID=$KENSAKMcmmembID;

	 $| = 1;

	$PistrRANKID=$RankID;
	SQL_CHK_6470_RANKID();
	if ($intRet eq 0){

	}else{

		$ref = $sth->fetchrow_hashref();
        	$VRankID = $ref->{'RANKID'};
        	$VRanknam = $ref->{'RANKNAM'};

	}


	##前月ランキングを一旦クリア
	#SQL_UPD_6010_MEMBZENGPCOV();
	SQL_UPD_6010_MEMBZENGPCOV2();


	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	#登録日付をみます。
	if (sub_p16strlength($SDaynam) eq 0 or sub_p16strlength($EDaynam) eq 0  ) {
	}else{
		if (sub_p16strlength($Kensak) eq 0 ) {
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
	#SQL_ADMIN_SQL_BIG_TABLES_D();


	$Html .= '';

	$Html .= "function doWrite(fmyO){\n";


#	$Html .= "document.write ( '<HTML>');\n";
#	$Html .= "document.write ( '<HEAD>');\n";
#	$Html .= "document.write ( '<TITLE>ＧＰ$VRanknam</TITLE>');\n";
#	$Html .= "document.write ( '<body>');\n";
#
#	$Html .= "document.write ( '<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> ');\n";
#	$Html .= "document.write ( '<br> ');\n";


	$Html .= "document.write ( '<font size=3 color=#6633FF>$SDaynam から $EDaynam までのランキング！</font><br>');\n";
	##$Html .= "document.write ( '<font size=3 color=#6633FF>$VRanknam！$Maxseq位まで</font><br>');\n";
	$Html .= "document.write ( '<font size=3 color=#6633FF>$VRanknam！300位まで</font><br>');\n";


	$Html .= "document.write ( '<font size=2 color=#6633FF>これは月間のランキングです。１ヶ月間に獲得したBPによる');\n";
	$Html .= "document.write ( 'ランキングとなっております。<br>');\n";
	$Html .= "document.write ( '</font>');\n";


	$Html .= "document.write ( '<font size=2 color=#6633FF>このランキングは、システムで $Kmon 月締め 23:59 に自動集計されたものです。<br>');\n";
#	$Html .= "document.write ( '<a href=gprank.htm >当選の確定発表\は、毎月2日の日に行われますこちらをご確認ください。</a><br>');\n";
	$Html .= "document.write ( '<a href=\"/r/m.php?SC=dsp_rgmhappyou\" >当選の確定発表\は、毎月2日の日に行われますこちらをご確認ください。</a><br>');\n";
	$Html .= "document.write ( '厳正なる審査のために、1日の日はチェック日となっております。不正な遊戯や他の利用者を阻害するような行為、<br>');\n";
	$Html .= "document.write ( 'また、本サービスを解約されました方など当選対象外とされました場合は、当選確定となりません。<br>');\n";
	$Html .= "document.write ( '</font>');\n";




	$PistrKENSAK = $Kensak;
	SQL_CHK_6050_SUMRANKKENSAK();

	$sthm = $sth;
	$Rnk=0;


	$Step=1;

	if ($intRet eq 0){
		$Html .= "	document.write ( 'しばらくお待ちください。集計中です。 <br>');\n";
	}
	else {



		$Oldsumpnt=-1;
		$Html .= "	document.write ( 'ランキング'); \n";
		$Html .= "	document.write ( ', ハンドル名'); \n";
		$Html .= "	document.write ( ', ＢＰ'); \n";

		while($ref = $sthm->fetchrow_hashref()) {

			##ページにするのは300位以内
			if ($Rnk >300){
			}else{
				$Html .= "	document.write ( '<font size=2>');\n";
			}


	        	$Sumpnt = $ref->{'SUMGETGP'};
	        	$Sumcnt = $ref->{'COUNTGETGP'};
	        	$VMembID = $ref->{'MEMBID'};

			#管理者の場合
			if ($MembID eq '000000000M'){

				#メンバー検索します
				$PistrMEMBID=$VMembID;
				SQL_CHK_6010_MEMBIDALLSTS();
			}else{

###脱会であってもランキングに入れておく
				#メンバー検索します
				$PistrMEMBID=$VMembID;
				SQL_CHK_6010_MEMBIDALLSTS();

				##メンバー検索します
				#$PistrMEMBID=$VMembID;
				#SQL_CHK_6010_MEMBID();
			}

			if ($intRet eq 0){

				#管理者の場合
				if ($MembID eq '000000000M'){

			        	$Hname = '不明';
	        			$VEmail = '不明';
	        			$VMembsts = $PCMEMBSTS_30;
	        			$VLogin = $ref->{'LOGIN'};
	        			$VTrkymd = '不明';
	        			$VTrktim = '不明';
	        			$VNkyymd = '不明';
	        			$VNkytim = '不明';
				}else{
				#次のループに入る

					##ページにするのは300位以内
					if ($Rnk >300){
					}else{
						$Html .= "	document.write ( '</font >');\n";
					}
					next;

				}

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

				}
			}


			if ($Oldsumpnt eq $Sumpnt){
				$Step=$Step+1;
			}else{

				##ページにするのは300位以内
				if ($Rnk >300){
				}else{
					$Html .= "	document.write ( '<hr color=#6633FF>');\n";
				}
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
#
#			$McmmembID=$VMembID;
#
#			#さらに、めるCOMメンバーIDの先頭０をカットします。
#			$McmmembID=$McmmembID+0;
#
#			$PistrNUMTOANGO=$McmmembID;
#			COV_NUMTOANGO();
#			$AMcmmembID=$PistrNUMTOANGO;

			##ページにするのは300位以内
			if ($Rnk >300){
			}else{

				##JavaScript用
				$THname=~ s/\'/\\\'/ig;

				#$Html .= "if ( fmyO == \"$AMcmmembID\" ){\n";
				#$Html .= "	document.write ( '<font color=#0000FF size=3><b> $Rnk 位' );\n";
				#$Html .= "	document.write ( ' , $THname 様' );\n";
				#$Html .= "	document.write ( ' , $Sumpnt ＢＰ あなたはここ！</b></font> ' );\n";
				#$Html .= "}else{\n";
				$Html .= "	document.write ( '$Rnk 位' );\n";
				$Html .= "	document.write ( ' , $THname 様' );\n";
				$Html .= "	document.write ( ' , $Sumpnt ＢＰ' );\n";
				#$Html .= "}\n";

				$Html .= "	document.write ( '<br>' );\n";

				$Html .= "	document.write ( '</font >' );\n";
			}

			$Zengp=$Sumpnt;
			$Zenrank=$Rnk;
			$PistrMEMBID=$VMembID;
			SQL_UPD_6010_MEMBZENGP();

		}
	}


#	$Html .= "document.write ( '<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> ');\n";
#	$Html .= "document.write ( '<br>');\n";
#	$Html .= "document.write ( '</body>');\n";
#	$Html .= "document.write ( '</HTML>');\n";

	$Html .= "}\n";


	##商品説明ページ（商品分ループして作成します。）
	$Fnam="jgpold.js";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Html;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 

	SQL_UPD_6010_MEMBZENGPCOV();


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メッセージ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "サービスの状況配信　$now <br>\n";
	print "完了しました。<br> \n";
	print "</body>\n";
	print "</HTML>\n";

exit;

sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;

