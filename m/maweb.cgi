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

$PCMOJPATH='/home/homepage/public_html/m';
#$PCMOJPATH='/home/homepage/public_html/test/m';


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


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/m';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/m';	#通常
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
#$PCIMAGFILE = 'http://anetm.com/m/images';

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

$Htmlda="";
$Htmlda1="";


##２回前のツクル君の独り言を放映します
	$strc=0;
$MgzID=2;

#指定したメールマガジンの予約・作成履歴すべてを表示します。
	$PistrKENSAK='';
	$PistrMGZID=$MgzID;
	SQL_CHK_6930_MGZID();
	$sthm = $sth;

##件数を取得し、最大２件まで表示します。

	if ($intRet eq 0){
	}else{

		$MgzseqLimit = $intRet-3;
		if ($MgzseqLimit < 1){
			$MgzseqLimit = 0;
		}

		$PistrKENSAK = $PCTABLE_6930.".MGZSEQ >= '".$MgzseqLimit."'";
		$PistrMGZID=$MgzID;
		SQL_CHK_6930_MGZID();
		$sthm = $sth;

	}


	$VMgzseq='';

	if ($intRet eq 0){
	#ＮＧ

		##print "配信したメールマガジン履歴はありません。<br>\n";
	}
	else {


		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

			#オーダー情報を取得
	        	$MgzID = $ref->{'MGZID'};
	        	$Mgzseq = $ref->{'MGZSEQ'};
	        	$Mgzcnt = $ref->{'MGZCNT'};
	        	$Msubject = $ref->{'MSUBJECT'};
		       	$Strymd = $ref->{'STRYMD'};
		       	$Strtim = $ref->{'STRTIM'};
		       	$Endymd = $ref->{'ENDYMD'};
		       	$Endtim = $ref->{'ENDTIM'};

		       	$Odersts = $ref->{'ODERSTS'};

			if ($Odersts eq $PCODERSTS_80){
				if ($r>2){









		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6930_MGZIDMGZSEQ();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;


			$Mgzcnt=0;
	
		       	$Strymd = '';
		       	$Strtim = '';

		       	$Endymd = '';
		       	$Endtim = '';

			$MailtypeID = '';

			$Msubject='';

			$Odersts='';

		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

		       	$Strymd = $ref->{'STRYMD'};
		       	$Strtim = $ref->{'STRTIM'};

		       	$Endymd = $ref->{'ENDYMD'};
		       	$Endtim = $ref->{'ENDTIM'};

			$MailtypeID = $ref->{'MAILTYPEID'};

			$Msubject = $ref->{'MSUBJECT'};

			$Odersts = $ref->{'ODERSTS'};

		}

#		$PistrMAILTYPEID=$MailtypeID;
#		SQL_CHK_6480_MAILTYPEID();
#		while($ref = $sth->fetchrow_hashref()) {
#	        	$Mailtypenam = $ref->{'MAILTYPENAM'};
#		}


		$PistrTAGSTR = $Msubject;
		COV_TAGSTR();
		$TMsubject=$PistrTAGSTR;

		$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君の独り言！過去の放送 ON AIR！ \";\n";
		$strc++;
		$Htmlda1 .= "aweb_msg[$strc]=\"$Msubject \";\n";
		$strc++;

		#前回のメールマガジンの内容をい取得（メールマガジン配信予\約の内容）

		$Vmail = '';

		$PistrMGZID=$MgzID;
		$PistrMGZSEQ=$Mgzseq;
		SQL_CHK_6931_MGZIDMGZSEQ();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx";

			if ($Kair >15){

				if (length($Melmagx) eq 0){
				}else{

				##ただし、☆★マークが現れたら終了
					if (substr($Melmagx,0,4) eq '☆★'){

						last;
					}


				##メッセージを記載します
					$Htmlda1 .= "aweb_msg[$strc]=\"$Melmagx \";\n";
					$strc++;

				}
			}


		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;










					last;
				}

			}

		}
	}


$Htmlda1 .= "aweb_msg[$strc]=\"今後も面白い内容や役に立つ裏情報を放送！ \";\n";
$strc++;
$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君の独り言がラジオステーションとして開局！？ \";\n";
$strc++;
#$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君のタロット占い！ \";\n";
#$strc++;
#$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君の世直し旅！ \";\n";
#$strc++;
#$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君のチャット！ \";\n";
#$strc++;
#$Htmlda1 .= "aweb_msg[$strc]=\"ツクル君「 待ち遠しいねっ 」\";\n";
#$strc++;
$Htmlda1 .= "aweb_msg[$strc]=\"バーチャルコネクション\";\n";
$strc++;

$Htmlda .= "var aweb_sccnt=0;\n";
$Htmlda .= "var aweb_sccntmax=$strc - 1;\n";
$Htmlda .= "var aweb_timeval=25;\n";
$Htmlda .= "var aweb_ccountr=0;\n";
$Htmlda .= "var aweb_ccountg=0;\n";
$Htmlda .= "var aweb_ccountb=0;\n";
$Htmlda .= "var aweb_ccountradd=16;\n";
$Htmlda .= "var aweb_ccountgadd=16;\n";
$Htmlda .= "var aweb_ccountbadd=16;\n";
$Htmlda .= "\n";
$Htmlda .= "var aweb_msg = new Array(aweb_sccntmax);\n";

$Htmlda .= $Htmlda1;


$Htmlda .= "\n";
$Htmlda .= "function aweb_umaMainUmalace()\n";
$Htmlda .= "{\n";
$Htmlda .= "\n";
$Htmlda .= "    aweb_ccountr=aweb_ccountr+aweb_ccountradd;\n";
$Htmlda .= "    aweb_ccountg=aweb_ccountg+aweb_ccountgadd;\n";
$Htmlda .= "    aweb_ccountb=aweb_ccountb+aweb_ccountbadd;\n";
$Htmlda .= "\n";
$Htmlda .= "    if (aweb_ccountr >255){\n";
$Htmlda .= "     aweb_ccountr=255;\n";
$Htmlda .= "     aweb_ccountradd=-16;\n";
$Htmlda .= "    }\n";
$Htmlda .= "    if (aweb_ccountg >255){\n";
$Htmlda .= "     aweb_ccountg=255;\n";
$Htmlda .= "     aweb_ccountgadd=-16;\n";
$Htmlda .= "    }\n";
$Htmlda .= "    if (aweb_ccountb >255){\n";
$Htmlda .= "     aweb_ccountb=255;\n";
$Htmlda .= "     aweb_ccountbadd=-16;\n";
$Htmlda .= "     aweb_timeval=1000;\n";
$Htmlda .= "     aweb_sccnt++;\n";
$Htmlda .= "     if (aweb_sccnt > aweb_sccntmax){\n";
$Htmlda .= "      aweb_sccnt=0;\n";
$Htmlda .= "     }\n";
$Htmlda .= "    }\n";
$Htmlda .= "\n";
$Htmlda .= "    if (aweb_ccountr <0){\n";
$Htmlda .= "     aweb_ccountr=0;\n";
$Htmlda .= "     aweb_ccountradd=16;\n";
$Htmlda .= "    }\n";
$Htmlda .= "    if (aweb_ccountg <0){\n";
$Htmlda .= "     aweb_ccountg=0;\n";
$Htmlda .= "     aweb_ccountgadd=16;\n";
$Htmlda .= "    }\n";
$Htmlda .= "    if (aweb_ccountb <0){\n";
$Htmlda .= "     aweb_ccountb=0;\n";
$Htmlda .= "     aweb_ccountbadd=16;\n";
$Htmlda .= "     aweb_timeval=5000;\n";
$Htmlda .= "    }\n";
$Htmlda .= "\n";
$Htmlda .= "    if(document.all){\n";
$Htmlda .= "     document.all[\"aweb_win\"].style.color=\"rgb(\" + aweb_ccountr + \",\" + aweb_ccountg + \",\" + aweb_ccountb +\" )\";\n";
$Htmlda .= "     document.all[\"aweb_win\"].value=aweb_msg[aweb_sccnt];\n";
$Htmlda .= "    }\n";
$Htmlda .= "    if(document.layers){\n";
$Htmlda .= "     document.layers[\"aweb_win\"].color = \"rgb(\" + aweb_ccountr + \",\" + aweb_ccountg + \",\" + aweb_ccountb +\" )\";\n";
$Htmlda .= "     document.layers[\"aweb_win\"].value = aweb_msg[aweb_sccnt];\n";
$Htmlda .= "    }\n";
$Htmlda .= "\n";
$Htmlda .= "    setTimeout(\"aweb_umaMainUmalace()\", aweb_timeval);\n";
$Htmlda .= "    aweb_timeval=25;\n";
$Htmlda .= "\n";
$Htmlda .= "\n";
$Htmlda .= "}\n";
$Htmlda .= "\n";
$Htmlda .= "document.write ('<DIV id=\\\"aweb_1\\\" style=\\\"position: absolute; left : 450px; top : 180px; width : 400px; height : 80px; clip: rect(0px 400px 36px 0px)}\\\">\\n');\n";
$Htmlda .= "document.write ('           <DIV ID=\\\"aweb_uma2\\\" style=\\\"position:absolute;visibility:visible\\\">\\n');\n";
$Htmlda .= "\n";
$Htmlda .= "document.write ('          <input type=text name=aweb_win  size=80 \\n');\n";
$Htmlda .= "document.write ('style=\\\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #FFFFFF; background-color:#FFFFFF;\\\"\\n');\n";
$Htmlda .= "document.write (' value=\"ツクル君の独り言！過去の放送 ON AIR！\"\\n');\n";
$Htmlda .= "document.write (' >\\n');\n";
$Htmlda .= "\n";
$Htmlda .= "document.write ('<br>\\n');\n";
$Htmlda .= "document.write ('           </DIV>\\n');\n";
$Htmlda .= "document.write ('           </DIV>\\n');\n";
$Htmlda .= "setTimeout(\"aweb_umaMainUmalace()\", 25);\n";



	##商品説明ページ（商品分ループして作成します。）
	$Fnam="maweb.js";
	#$Fnam="aweb.js";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmlda;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 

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


