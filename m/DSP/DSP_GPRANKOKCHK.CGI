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
sub DSP_GPRANKOKCHK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	if ($AC eq 'end') {
	#完了ボタン


		#ＤＵＰメニュー印字
		$InputErrMsg1 = "ありがとうございました。メッセージ登録が完了しました。";
		$InputErrMsg2 = "";
		require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
		DSP_ANMMAINMENU();
	}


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
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>ＧＰ$VRanknam</TITLE>\n";
	print "<body>\n";


	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif  ><br>\n";

	print "<font size=3 color=#6633FF>$SDaynam から $EDaynam まで現在のランキング！</font><br>\n";
	print "<font size=3 color=#6633FF>$VRanknam！$Maxseq位まで</font><br>\n";


	print "<font size=2 color=#6633FF>これは月間のランキングです。１ヶ月間に獲得したGPによる\n";
	print "ランキングとなっております。<br>\n";
	print "ユーザルームや、メールでお知らせするGPは累積（ご入会から現在まで）\n";
	print "でこの月間ランキングとは異なりますのでご注意下さい。<br>\n";
	print "</font>\n";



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
	#SQL_ADMIN_SQL_BIG_TABLES_D();



	$PistrKENSAK = $Kensak;
	SQL_CHK_6050_SUMRANKKENSAK();

	$sthm = $sth;
	$Rnk=0;

	#print "<table width =450 border=0 >\n";

	$Step=1;

	if ($intRet eq 0){
		print "ＧＰ登録されておりません。 <br>\n";
	}
	else {



		$Oldsumpnt=-1;
		print "ランキング";
		print ", ハンドル名\n";
		print ", ＧＰ\n";

		#バーチャルコネクションの場合
		if ($MembID eq '000000000M'){
			print ", メールアドレス\n";
			print ", ログイン回数\n";
			print ", 入会日\n";
			print ", 最終ログイン日\n";
			print ", 現在ステータス\n";
		}

		while($ref = $sthm->fetchrow_hashref()) {

			print "<font size=2>\n";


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

					print "</font >\n";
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

				print "<font color=#0000FF> $Rnk 位\n";
				print " , $THname 様\n";
				print " , $Sumpnt GP </font> \n";
			}else{
				print "$Rnk 位\n";
				print " , $THname 様\n";
				print " , $Sumpnt GP\n";
			}

			#管理者の場合
			if ($MembID eq '000000000M'){
				print " , $VEmail \n";
				print " , $VLogin 回LOGIN \n";
				print " , $VNkyymd に入会\n";
				print " , $VTrkymd に最終LOGIN\n";

				if ($VMembsts eq $PCMEMBSTS_10){
					print " , <font color=#0000FF> 有効</font>\n";
				}elsif ($VMembsts eq $PCMEMBSTS_30){
					print " , <font color=#FF0000> 脱会</font>\n";
				}elsif ($VMembsts eq $PCMEMBSTS_40){
					print " , <font color=#FF0000> 停止</font>\n";
				}

			}

			#print "<input type=hidden value=$VMembID$VEmail>\n";

			print "<br>\n";

			print "</font >\n";

		}
	}

	#管理の場合
	if ($MembID eq '000000000M'){
		print "<p align=center><input type=button value=戻る name=B1  onClick=history.go(-1)>\n";
	}
	print "<hr color=#6633FF>\n";
	print "Copyright(c)2001-2002 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";
	print "</body>\n";
	print "</HTML>\n";


}
1;

