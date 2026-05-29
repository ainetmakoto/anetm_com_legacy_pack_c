#!/usr/local/bin/perl
##########################################
#  ユーザーＧＰＲｅｑランキング表示  2000.04.23
#  期間指定版
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub ISD_GPRANKOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();


#	#引数に値をセット
#	$PistrMEMBID = $MembID;		  
#	$PistrNKYYMD = $XNkyymd;		  
#	$PistrNKYTIM = $XNkytim;		  
#	#DUPユーザーのﾁｪｯｸ
#	CHK_RGMMEMB();




	 $| = 1;

	$PistrRANKID=$RankID;
	SQL_CHK_6470_RANKID();
	if ($intRet eq 0){

	}else{

		$ref = $sth->fetchrow_hashref();
        	$VRankID = $ref->{'RANKID'};
        	$VRanknam = $ref->{'RANKNAM'};

	}

	print "Content-type: text/html\n\n";
	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<HEAD>\n";
	print "<TITLE>ＧＰ$VRanknam</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</HEAD>\n";
	print "<body>\n";


	##print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	##print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif  ><br />\n";

	print "<font size=\"3\" color=\"#6633FF\">$SDaynam から $EDaynam まで現在のランキング！</font><br />\n";
	print "<font size=\"3\" color=\"#6633FF\">$VRanknam！$Maxseq位まで</font><br />\n";


	print "<font size=\"2\" color=\"#6633FF\">これは月間のランキングです。１ヶ月間に獲得したBPによる\n";
	print "ランキングとなっております。<br />\n";
	print "ユーザルームや、メールでお知らせするBPは累積（ご入会から現在まで）\n";
	print "でこの月間ランキングとは異なりますのでご注意下さい。<br />\n";
	print "</font>\n";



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



	$PistrKENSAK = $Kensak;
	SQL_CHK_6050_SUMRANKKENSAK();

	$sthm = $sth;
	$Rnk=0;

	#print "<table width =450 border=0 >\n";

	$Step=1;

	if ($intRet eq 0){
		print "ＢＰ登録されておりません。 <br />\n";
	}
	else {



		$Oldsumpnt=-1;
		print "ランキング";
		print ", ハンドル名\n";
		print ", ＢＰ\n";


		while($ref = $sthm->fetchrow_hashref()) {

			print "<font size=\"2\">\n";


	        	$Sumpnt = $ref->{'SUMGETGP'};
	        	$Sumcnt = $ref->{'COUNTGETGP'};
	        	$VMembID = $ref->{'MEMBID'};

			#管理者の場合
			if ($MembID eq '000000000M'){

				#メンバー検索します
				$PistrMEMBID=$VMembID;
				SQL_CHK_6010_MEMBIDALLSTS();
			}else{
				#メンバー検索します
				$PistrMEMBID=$VMembID;
				SQL_CHK_6010_MEMBID();
			}

			if ($intRet eq 0){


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

				}
			}


			if ($Oldsumpnt eq $Sumpnt){
				$Step=$Step+1;
			}else{

				print "<hr color=#6633FF>\n";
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

			if ($MembID eq $VMembID){

				print "<font color=\"#0000FF\"> $Rnk 位\n";
				print " , $THname 様\n";
				print " , $Sumpnt BP </font> \n";
			}else{
				print "$Rnk 位\n";
				print " , $THname 様\n";
				print " , $Sumpnt BP\n";
			}


			print "<br />\n";

			print "</font >\n";

		}
	}

	print "<hr color=#6633FF />\n";
	#print "Copyright(c)2001-2003 Ai Net Makoto. All rights reserved.\n";
	#print "<br />\n";
	print "</body>\n";
	print "</HTML>\n";


}
1;

