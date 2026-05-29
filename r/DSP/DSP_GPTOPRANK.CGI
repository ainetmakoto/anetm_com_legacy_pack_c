#!/usr/local/bin/perl
##########################################
#  ユーザーＧＰＲｅｑランキング表示  2000.04.23
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_GPTOPRANK {



#	$rr=8;
#
#	#乱数
#	$RndmsgID = int(rand $rr);
#	if ($RndmsgID < 4 ){
#	#わらう
#		$YImagefile='warau';
#	#}elsif ($RndmsgID eq 1 ){
#	##ごきげんななめ
#	#	$YImagefile='karuibyoki';
#	#}elsif ($RndmsgID eq 2 ){
#	##超ごきげんななめ
#	#	$YImagefile='omoibyoki';
#	#}elsif ($RndmsgID eq 3 ){
#	##ショック
#	#	$YImagefile='syock';
#	}else{
#	#しらふ
#		$YImagefile='';
#	}


	 $| = 1;

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>ＢＰ累積ＴＯＰランキング</TITLE>\n";
	print "<body>\n";



	#

	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";

#	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
#	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a1.gif  ><br>\n";

	print "<h3>$Trkymd $Trktim現在の<font color=#0000FF>累積</font>ランキングトップ１００！</h3><br>\n";

	SQL_CHK_6010_ALLGPTOPODER();

	$sthm = $sth;
	$Rnk=0;

	#print "<table width =450 border=0 >\n";

	$Step=1;

	if ($intRet eq 0){
		print "ＢＰ登録されておりません。 <br>\n";
	}
	else {



		$Oldsumpnt=-1;
		#print "<TR>\n";
		#print "<TD>\n";
		print "ランキング";
		#print "</TD>\n";
		#print "<TD>\n";
		print ", ハンドル名\n";
		#print "</TD>\n";
		#print "<TD>\n";
		print ", ＢＰ\n";
		#print "</TD>\n";
		#print "</TR>\n";
		while($ref = $sthm->fetchrow_hashref()) {


	        	$Sumpnt = $ref->{'GP'};
	        	$VMembID = $ref->{'MEMBID'};

	        	$Hname = $ref->{'HNAME'};
	        	$VEmail = $ref->{'EMAIL'};

			if ($Oldsumpnt eq $Sumpnt){
				$Step=$Step+1;
			}else{

				print "<hr color=#6633FF>\n";
				$Rnk=$Rnk+$Step;
				$Step=1;
				$Oldsumpnt = $Sumpnt;

			}

			if ($Rnk >100){
				last;
			}

			#ハンドル名
			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;


			print "$Rnk 位\n";
			print " , $THname 様\n";
			print " , $Sumpnt BP\n";


			#print "<input type=hidden value=$VMembID$VEmail>\n";

			print "<br>\n";

		}
	}
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "<br>\n";

	print "</body>\n";
	print "</HTML>\n";


}
1;

