#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_TENKI {

	require "$PCMOJPATH/DSP/DSP_GETWAZ.CGI";

	$htmltenkitags='';

	$PistrADRKENID=$AdrkenID;
	SQL_CHK_WEZ6060_ADRKENID();
	if ($intRet eq 0){
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$TenkiurlID = $ref->{'TENKIURLID'};
		$Tenkiurlnam = $ref->{'TENKIURLNAM'};

		$PistrTAGSTR = $Tenkiurlnam;
		COV_TAGSTR();
		$TTenkiurlnam=$PistrTAGSTR;

		#$htmltenkitags .="<font size=\"1\">\n";
		#$htmltenkitags .="$TTenkiurlnam\n";
		#$htmltenkitags .="</font>\n";
		#$htmltenkitags .="<br />\n";

		$PistrLIMIT="";
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Trkymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMDIJYO();
		$sthm=$sth;

		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;


	        	$YasumiID = $ref->{'YASUMIID'};

			##最初の天気を表示します
	        	$WatID = $ref->{'WATID'};
	        	$Other = $ref->{'OTHER'};


	        	$Hare = $ref->{'HARE'};
	        	$Kumo = $ref->{'KUMO'};
	        	$Ame = $ref->{'AME'};
	        	$Yuki = $ref->{'YUKI'};
	        	$Kion = $ref->{'KION'};
	        	$Kosui = $ref->{'KOSUI'};

			if ($r eq 1){
				$Wazimgsize=" height=\"20\" ";
				$Wazimgsize=" ";
			}else{
				$Wazimgsize=" height=\"30\" ";
			}


			DSP_GETWAZ();


			#if ($r eq 1){
				$htmltenkitags .= $Wazimgs."<br />\n";
			#}

			#$htmltenkitags .="<font size=\"1\">\n";
			#$htmltenkitags .="$Other\n";
			#$htmltenkitags .="</font>\n";
			#$htmltenkitags .="<br />\n";

			last;

		}

	}




}
1;

