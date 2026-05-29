#!/usr/local/bin/perl
##########################################
#  表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_SYOHINHASSOLISTTEXT {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。

$Tabsa='	';

	$Spdkuji = $in{'SPDKUJI'};
	$Dmsubject = $in{'DMSUBJECT'};


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	if (sub_p16strlength($AC) eq 0){
	}else{
		$AdcontID=$AC;

	}

	$ZMelmagx='';

	$Vmail = '';

	$PistrADCONTID=$AdcontID;
	SQL_CHK_6191_ADCONTID();
	$Kair=0;
	while($ref = $sth->fetchrow_hashref()) {

		$Kair++;
		if ($Kair eq 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref->{'MELMAGX'};
		$Vmail .= "$Melmagx";

	}

	#$PistrTAGSTR = $Vmail;
	#COV_TAGSTR();
	#$Vmail=$PistrTAGSTR;

	$Melmagx=$Vmail;

	$ZMelmagx=$Melmagx;


	$PistrADCONTID=$AdcontID;
	SQL_CHK_6190_ADCONTID();
	$sthz=$sth;
	if ($intRet eq 0){
	}
	else {
		$ref = $sthz->fetchrow_hashref();
        	$AdcontID = $ref->{'ADCONTID'};
        	$Adcontnam = $ref->{'ADCONTNAM'};
        	$Url = $ref->{'URL'};
        	$Imgurl = $ref->{'IMGURL'};
        	$AdjanruID = $ref->{'ADJANRUID'};
        	$Spdkuji = $ref->{'SPDKUJI'};
        	$Dmsubject = $ref->{'DMSUBJECT'};
	}


	$PistrTAGSTR = $Dmsubject;
	COV_TAGSTR();
	$TDmsubject=$PistrTAGSTR;
	
	print "Content-type: text/plain\n\n";



#	print "<html>\n";
#	print "<head>\n";
#
#	print "<title> 七福神賞品の発送テキスト</title>\n";
#
#	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#
#	print "<body bgcolor=\"#CCCCFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";



	$r=0;

$Syohinsoufulist ='';


	print "●七福神賞品の発送テキスト 発送するご当選の賞品 \r\n";
	$PistrMOSTS=$PCMOFLG_02;
	SQL_CHK_6970_MOSTSDESCODERID();
	$sthu = $sth;
	if ($intRet eq 0){
		#print "            <p>ご当選履歴はありません。</p>\n";
	}else{

		#print "<hr>\n";

		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$SeqID = $ref->{'SEQID'};
	        	$Vp = $ref->{'VP'};
	        	$Mosts = $ref->{'MOSTS'};
	        	$Tkrvpnam = $ref->{'TKRVPNAM'};
	        	$Trkymd = $ref->{'TRKYMD'};
	        	$Trktim = $ref->{'TRKTIM'};
	        	$MembID = $ref->{'MEMBID'};

			$PistrTAGSTR = $Tkrvpnam;
			COV_TAGSTR();
			$TTkrvpnam=$PistrTAGSTR;

			$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';


			#ここで一旦、ログインできるか確認する
			#引数に値をセット
			$PistrMEMBID = $MembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBIDALLSTS();

		    	$Loginymd = $year.$mon.$mday;
		    	$Logintim = $hour.':'.$min.':'.$sec;

			if ($intRet eq 0){
			#新規追加する


				#SQL_INS_6010_MEMBID();

			}else{
			#すでに登録済みの場合は、無視


				$ref = $sth->fetchrow_hashref();

		        	$Email = $ref->{'EMAIL'};
		        	$Hname = $ref->{'HNAME'};
		        	$Pass = $ref->{'PASS'};
		        	$Ybnno = $ref->{'YBNNO'};
		        	$AdrkenID = $ref->{'ADRKENID'};
		        	$Gp = $ref->{'GP'};
		        	$Vp = $ref->{'VP'};
		        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
		        	$MonthID = $ref->{'MONTHID'};
		        	$DayID = $ref->{'DAYID'};
		        	$SexID = $ref->{'SEXID'};
		        	$SyokuID = $ref->{'SYOKUID'};
		        	$JyusyoID = $ref->{'JYUSYOID'};
		        	$SyID = $ref->{'SYID'};
		        	$Imode = $ref->{'IMODE'};
		        	$OyamembID = $ref->{'OYAMEMBID'};

			       	$Login = $ref->{'LOGIN'};
			       	$Nkyymd = $ref->{'NKYYMD'};
			       	$Nkytim = $ref->{'NKYTIM'};

		        	$Cmpname = $ref->{'CMPNAME'};
		        	$Cmpnamef = $ref->{'CMPNAMEF'};

		        	$Simei = $ref->{'SIMEI'};
		        	$Simeif = $ref->{'SIMEIF'};
		        	$Adrsi = $ref->{'ADRSI'};
		        	$Jtelno = $ref->{'JTELNO'};
		        	$Faxno = $ref->{'FAXNO'};

			}


			##都道府県
			$Adrkennam='';
			$PistrADRKENID=$AdrkenID;
			SQL_CHK_6330_ADRKENID();
			while($ref = $sth->fetchrow_hashref()) {
        			$SAdrkenID = $ref->{'ADRKENID'};
        			$SAdrkennam = $ref->{'ADRKENNAM'};
				$Adrkennam=$SAdrkennam;
			}

			##ヘッダ
			$r++;
			$Vmail = '';

			$PistrODERID = $OderID;		  
			$PistrSEQID = $SeqID;		  
			SQL_CHK_6972_ODERIDSEQID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					#$Vmail .= "\n";
				}
		
			       	$Melmagx = $ref->{'MELMAGX'};
				$Vmail .= "$Melmagx";

			}


			$Melmagx=$Vmail;

			$PistrTAGSTR2 = $Melmagx;
			COV_TAGSTR2();
			$TMelmagx=$PistrTAGSTR2;

			$TZMelmagx=$TMelmagx;

			$PistrTAGSTR = $Adrkennam;
			COV_TAGSTR();
			$TAdrkennam=$PistrTAGSTR;



			$PistrTAGSTR = $Cmpname;
			COV_TAGSTR();
			$TCmpname=$PistrTAGSTR;

			$PistrTAGSTR = $Cmpnamef;
			COV_TAGSTR();
			$TCmpnamef=$PistrTAGSTR;

			$PistrTAGSTR = $Simeif;
			COV_TAGSTR();
			$TSimeif=$PistrTAGSTR;

			$PistrTAGSTR = $Simei;
			COV_TAGSTR();
			$TSimei=$PistrTAGSTR;

			$PistrTAGSTR = $Ybnno;
			COV_TAGSTR();
			$TYbnno=$PistrTAGSTR;

			$PistrTAGSTR = $AdrkenID;
			COV_TAGSTR();
			$TAdrkenID=$PistrTAGSTR;

			$PistrTAGSTR = $Adrsi;
			COV_TAGSTR();
			$TAdrsi=$PistrTAGSTR;

			$PistrTAGSTR = $Jtelno;
			COV_TAGSTR();
			$TJtelno=$PistrTAGSTR;

			$PistrTAGSTR = $Faxno;
			COV_TAGSTR();
			$TFaxno=$PistrTAGSTR;



		#	$PistrTAGSTR = $Ybnno;
		#	COV_TAGSTR();
		#	$TYbnno=$PistrTAGSTR;
		#
		#	$PistrTAGSTR = $AdrkenID;
		#	COV_TAGSTR();
		#	$TAdrkenID=$PistrTAGSTR;

			$PistrTAGSTR = $SyokuID;
			COV_TAGSTR();
			$TSyokuID=$PistrTAGSTR;

			$PistrTAGSTR = $Birthdaynen;
			COV_TAGSTR();
			$TBirthdaynen=$PistrTAGSTR;

			$PistrTAGSTR = $MonthID;
			COV_TAGSTR();
			$TMonthID=$PistrTAGSTR;

			$PistrTAGSTR = $DayID;
			COV_TAGSTR();
			$TDayID=$PistrTAGSTR;

			$PistrTAGSTR = $SexID;
			COV_TAGSTR();
			$TSexID=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Pass;
			COV_TAGSTR();
			$TPass=$PistrTAGSTR;

##$Syohinsoufulist .="\"$mon$r\",\"〒$TYbnno\",\"$TAdrkennam $TAdrsi\",\"\",\"$TSimei\",\"tel:$TJtelno\"<br>\r\n" ;
##$Syohinsoufulist .="$mon$r$Tabsa〒$TYbnno$Tabsa$TAdrkennam $TAdrsi$Tabsa$Tabsa$TSimei$Tabsa tel:$TJtelno<br>\r\n" ;
$Syohinsoufulist .="$mon$r\t〒$TYbnno\t$TAdrkennam $TAdrsi\t\t$TSimei 様\ttel:$TJtelno\r\n" ;



		}


	}


	print $Syohinsoufulist;

#	print "</body>\n";
#	print "</html>\n";




}
1;

