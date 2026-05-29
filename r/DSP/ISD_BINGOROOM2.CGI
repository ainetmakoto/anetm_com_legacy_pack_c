#!/usr/local/bin/perl
##########################################
#  ギャンブル大帝ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub ISD_BINGOROOM2 {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC2();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br />";
		ISD_INPUTERRMSG();

	}else{
	#ビンゴが行われていた。

#今回のビンゴカード
		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$BingoID = $ref->{'BINGOID'};
	       	$Hcnt = $ref->{'HCNT'};
	       	$Maxhcnt = $ref->{'MAXHCNT'};
	       	$Fidn = $ref->{'FIDN'};
	       	$Lcline1 = $ref->{'LCLINE1'};
	       	$Lcline2 = $ref->{'LCLINE2'};

##ラッキーライン増設ここから
	       	$Lcline3 = $ref->{'LCLINE3'};
	       	$Lcline4 = $ref->{'LCLINE4'};
##ラッキーライン増設ここまで

#前回のビンゴカード
		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$ZENKAIBingoID = $ref->{'BINGOID'};
	       	$ZENKAIHcnt = $ref->{'HCNT'};
	       	$ZENKAIMaxhcnt = $ref->{'MAXHCNT'};
	       	$ZENKAIFidn = $ref->{'FIDN'};
	       	$ZENKAILcline1 = $ref->{'LCLINE1'};
	       	$ZENKAILcline2 = $ref->{'LCLINE2'};

##ラッキーライン増設ここから
	       	$ZENKAILcline3 = $ref->{'LCLINE3'};
	       	$ZENKAILcline4 = $ref->{'LCLINE4'};
##ラッキーライン増設ここまで

	}


	print "Content-type: text/html\n\n";


	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>ビンゴ</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body>\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;






	$KeibanamOLD = "第 $ZENKAIBingoID 回は現在抽選中<br />";


	#print "<b> $Keibanam </b>\n";
	#print "<br />\n";


#	$PistrBINGOID = $ZENKAIBingoID;
#	$PistrMEMBID = $MembID;
#	SQL_CHK_3430_BINGOIDMEMBID();
#	if ($intRet eq 0){
#	#レースは、行われていない
#		print "抽選中のビンゴは未参加手続きでした。<br />\n";
#
#		$ZENKAIFidkitaigp = 0;
#
#	}else{
#	#レースが行われていた。
#		$ref = $sth->fetchrow_hashref();
#
#	       	$ZENKAIFidkitaigp = $ref->{'FIDKITAIGP'};
#		
#	}
#
#
#
#	$PistrBINGOID = $ZENKAIBingoID;
#	$PistrMEMBID = $MembID;
#	SQL_CHK_3440_BINGOIDMEMBID();
#	if ($intRet eq 0){
#	#レースは、行われていない
#		#print "<font size=\"3\"><b>ツクル君のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br />\n";
#		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br />\n";
#
#	}else{
#	#レースが行われていた。
#
#		$Fidhx01='  ';
#		$Fidhx02='  ';
#		$Fidhx03='  ';
#		$Fidhx04='  ';
#		$Fidhx05='  ';
#		$Fidhx06='  ';
#		$Fidhx07='  ';
#		$Fidhx08='  ';
#		$Fidhx09='  ';
#		$Fidhx10='  ';
#		$Fidhx11='  ';
#		$Fidhx12='  ';
#		$Fidhx13='  ';
#		$Fidhx14='  ';
#		$Fidhx15='  ';
#		$Fidhx16='  ';
#		$Fidhx17='  ';
#		$Fidhx18='  ';
#		$Fidhx19='  ';
#		$Fidhx20='  ';
#		$Fidhx21='  ';
#		$Fidhx22='  ';
#		$Fidhx23='  ';
#		$Fidhx24='  ';
#		$Fidhx25='  ';
#
#		$Fidhxopen01='□';
#		$Fidhxopen02='□';
#		$Fidhxopen03='□';
#		$Fidhxopen04='□';
#		$Fidhxopen05='□';
#		$Fidhxopen06='□';
#		$Fidhxopen07='□';
#		$Fidhxopen08='□';
#		$Fidhxopen09='□';
#		$Fidhxopen10='□';
#		$Fidhxopen11='□';
#		$Fidhxopen12='□';
#		$Fidhxopen13='□';
#		$Fidhxopen14='□';
#		$Fidhxopen15='□';
#		$Fidhxopen16='□';
#		$Fidhxopen17='□';
#		$Fidhxopen18='□';
#		$Fidhxopen19='□';
#		$Fidhxopen20='□';
#		$Fidhxopen21='□';
#		$Fidhxopen22='□';
#		$Fidhxopen23='□';
#		$Fidhxopen24='□';
#		$Fidhxopen25='□';
#
#
#		$Fidhxlc01='□';
#		$Fidhxlc02='□';
#		$Fidhxlc03='□';
#		$Fidhxlc04='□';
#		$Fidhxlc05='□';
#		$Fidhxlc06='□';
#		$Fidhxlc07='□';
#		$Fidhxlc08='□';
#		$Fidhxlc09='□';
#		$Fidhxlc10='□';
#		$Fidhxlc11='□';
#		$Fidhxlc12='□';
#		$Fidhxlc13='□';
#		$Fidhxlc14='□';
#		$Fidhxlc15='□';
#		$Fidhxlc16='□';
#		$Fidhxlc17='□';
#		$Fidhxlc18='□';
#		$Fidhxlc19='□';
#		$Fidhxlc20='□';
#		$Fidhxlc21='□';
#		$Fidhxlc22='□';
#		$Fidhxlc23='□';
#		$Fidhxlc24='□';
#		$Fidhxlc25='□';
#
#		$Bingonolc01=0;
#		$Bingonolc02=0;
#		$Bingonolc03=0;
#		$Bingonolc04=0;
#		$Bingonolc05=0;
#		$Bingonolc06=0;
#		$Bingonolc07=0;
#		$Bingonolc08=0;
#		$Bingonolc09=0;
#		$Bingonolc10=0;
#		$Bingonolc11=0;
#		$Bingonolc12=0;
#
#		$Bingolinenam='■';
#
#		while($ref = $sth->fetchrow_hashref()) {
#
#		       	$FID = $ref->{'FID'};
#		       	$Fidn = $ref->{'FIDN'};
#		       	$Fidh = $ref->{'FIDH'};
#		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};
#
#			#２桁に調整する
#			$Fidn = substr($Fidn+100,1,2);
#
#
#			if ($Fidh eq 0){
#			#クローズ
#				$Fidnx='□'; 
#				$Fidnopenx='□'; 
#			}else{
#			#オープン
#				$Fidnx=$Fidn; 
#				$Fidnopenx='■'; 
#			}
#
#			#ビンゴカードのオープン状況を作成します。
#			if ($FID eq 1){
#				$Fidn01=$Fidn;
#				$Fidh01=$Fidh;
#				$Fidnx01=$Fidnx;
#				$Fidnxopen01=$Fidnopenx;
#			}elsif ($FID eq 2){
#				$Fidn02=$Fidn;
#				$Fidh02=$Fidh;
#				$Fidnx02=$Fidnx;
#				$Fidnxopen02=$Fidnopenx;
#			}elsif ($FID eq 3){
#				$Fidn03=$Fidn;
#				$Fidh03=$Fidh;
#				$Fidnx03=$Fidnx;
#				$Fidnxopen03=$Fidnopenx;
#			}elsif ($FID eq 4){
#				$Fidn04=$Fidn;
#				$Fidh04=$Fidh;
#				$Fidnx04=$Fidnx;
#				$Fidnxopen04=$Fidnopenx;
#			}elsif ($FID eq 5){
#				$Fidn05=$Fidn;
#				$Fidh05=$Fidh;
#				$Fidnx05=$Fidnx;
#				$Fidnxopen05=$Fidnopenx;
#			}elsif ($FID eq 6){
#				$Fidn06=$Fidn;
#				$Fidh06=$Fidh;
#				$Fidnx06=$Fidnx;
#				$Fidnxopen06=$Fidnopenx;
#			}elsif ($FID eq 7){
#				$Fidn07=$Fidn;
#				$Fidh07=$Fidh;
#				$Fidnx07=$Fidnx;
#				$Fidnxopen07=$Fidnopenx;
#			}elsif ($FID eq 8){
#				$Fidn08=$Fidn;
#				$Fidh08=$Fidh;
#				$Fidnx08=$Fidnx;
#				$Fidnxopen08=$Fidnopenx;
#			}elsif ($FID eq 9){
#				$Fidn09=$Fidn;
#				$Fidh09=$Fidh;
#				$Fidnx09=$Fidnx;
#				$Fidnxopen09=$Fidnopenx;
#			}elsif ($FID eq 10){
#				$Fidn10=$Fidn;
#				$Fidh10=$Fidh;
#				$Fidnx10=$Fidnx;
#				$Fidnxopen10=$Fidnopenx;
#			}elsif ($FID eq 11){
#				$Fidn11=$Fidn;
#				$Fidh11=$Fidh;
#				$Fidnx11=$Fidnx;
#				$Fidnxopen11=$Fidnopenx;
#			}elsif ($FID eq 12){
#				$Fidn12=$Fidn;
#				$Fidh12=$Fidh;
#				$Fidnx12=$Fidnx;
#				$Fidnxopen12=$Fidnopenx;
#			}elsif ($FID eq 13){
#				$Fidn13=$Fidn;
#				$Fidh13=$Fidh;
#				$Fidnx13=$Fidnx;
#				$Fidnxopen13=$Fidnopenx;
#			}elsif ($FID eq 14){
#				$Fidn14=$Fidn;
#				$Fidh14=$Fidh;
#				$Fidnx14=$Fidnx;
#				$Fidnxopen14=$Fidnopenx;
#			}elsif ($FID eq 15){
#				$Fidn15=$Fidn;
#				$Fidh15=$Fidh;
#				$Fidnx15=$Fidnx;
#				$Fidnxopen15=$Fidnopenx;
#			}elsif ($FID eq 16){
#				$Fidn16=$Fidn;
#				$Fidh16=$Fidh;
#				$Fidnx16=$Fidnx;
#				$Fidnxopen16=$Fidnopenx;
#			}elsif ($FID eq 17){
#				$Fidn17=$Fidn;
#				$Fidh17=$Fidh;
#				$Fidnx17=$Fidnx;
#				$Fidnxopen17=$Fidnopenx;
#			}elsif ($FID eq 18){
#				$Fidn18=$Fidn;
#				$Fidh18=$Fidh;
#				$Fidnx18=$Fidnx;
#				$Fidnxopen18=$Fidnopenx;
#			}elsif ($FID eq 19){
#				$Fidn19=$Fidn;
#				$Fidh19=$Fidh;
#				$Fidnx19=$Fidnx;
#				$Fidnxopen19=$Fidnopenx;
#			}elsif ($FID eq 20){
#				$Fidn20=$Fidn;
#				$Fidh20=$Fidh;
#				$Fidnx20=$Fidnx;
#				$Fidnxopen20=$Fidnopenx;
#			}elsif ($FID eq 21){
#				$Fidn21=$Fidn;
#				$Fidh21=$Fidh;
#				$Fidnx21=$Fidnx;
#				$Fidnxopen21=$Fidnopenx;
#			}elsif ($FID eq 22){
#				$Fidn22=$Fidn;
#				$Fidh22=$Fidh;
#				$Fidnx22=$Fidnx;
#				$Fidnxopen22=$Fidnopenx;
#			}elsif ($FID eq 23){
#				$Fidn23=$Fidn;
#				$Fidh23=$Fidh;
#				$Fidnx23=$Fidnx;
#				$Fidnxopen23=$Fidnopenx;
#			}elsif ($FID eq 24){
#				$Fidn24=$Fidn;
#				$Fidh24=$Fidh;
#				$Fidnx24=$Fidnx;
#				$Fidnxopen24=$Fidnopenx;
#			}elsif ($FID eq 25){
#				$Fidn25=$Fidn;
#				$Fidh25=$Fidh;
#				$Fidnx25=$Fidnx;
#				$Fidnxopen25=$Fidnopenx;
#			}
#		}
#
#
#		print  "★現在抽選中ビンゴカード<br />\n";
#		print "<font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
#		print "<br />\n";
#		print "$Fidn01 $Fidn02 $Fidn03 $Fidn04 $Fidn05<br />\n";
#		print "$Fidnxopen01 $Fidnxopen02 $Fidnxopen03 $Fidnxopen04 $Fidnxopen05<br />\n";
#		print "$Fidn06 $Fidn07 $Fidn08 $Fidn09 $Fidn10<br />\n";
#		print "$Fidnxopen06 $Fidnxopen07 $Fidnxopen08 $Fidnxopen09 $Fidnxopen10<br />\n";
#		print "$Fidn11 $Fidn12 $Fidn13 $Fidn14 $Fidn15<br />\n";
#		print "$Fidnxopen11 $Fidnxopen12 $Fidnxopen13 $Fidnxopen14 $Fidnxopen15<br />\n";
#		print "$Fidn16 $Fidn17 $Fidn18 $Fidn19 $Fidn20<br />\n";
#		print "$Fidnxopen16 $Fidnxopen17 $Fidnxopen18 $Fidnxopen19 $Fidnxopen20<br />\n";
#		print "$Fidn21 $Fidn22 $Fidn23 $Fidn24 $Fidn25<br />\n";
#		print "$Fidnxopen21 $Fidnxopen22 $Fidnxopen23 $Fidnxopen24 $Fidnxopen25<br />\n";
#		print "</font>\n";
#
#
#	}
#
#
#		$Fidhxopen01='□';
#		$Fidhxopen02='□';
#		$Fidhxopen03='□';
#		$Fidhxopen04='□';
#		$Fidhxopen05='□';
#		$Fidhxopen06='□';
#		$Fidhxopen07='□';
#		$Fidhxopen08='□';
#		$Fidhxopen09='□';
#		$Fidhxopen10='□';
#		$Fidhxopen11='□';
#		$Fidhxopen12='□';
#		$Fidhxopen13='□';
#		$Fidhxopen14='□';
#		$Fidhxopen15='□';
#		$Fidhxopen16='□';
#		$Fidhxopen17='□';
#		$Fidhxopen18='□';
#		$Fidhxopen19='□';
#		$Fidhxopen20='□';
#		$Fidhxopen21='□';
#		$Fidhxopen22='□';
#		$Fidhxopen23='□';
#		$Fidhxopen24='□';
#		$Fidhxopen25='□';
#
#
#		$Fidhxlc01='□';
#		$Fidhxlc02='□';
#		$Fidhxlc03='□';
#		$Fidhxlc04='□';
#		$Fidhxlc05='□';
#		$Fidhxlc06='□';
#		$Fidhxlc07='□';
#		$Fidhxlc08='□';
#		$Fidhxlc09='□';
#		$Fidhxlc10='□';
#		$Fidhxlc11='□';
#		$Fidhxlc12='□';
#		$Fidhxlc13='□';
#		$Fidhxlc14='□';
#		$Fidhxlc15='□';
#		$Fidhxlc16='□';
#		$Fidhxlc17='□';
#		$Fidhxlc18='□';
#		$Fidhxlc19='□';
#		$Fidhxlc20='□';
#		$Fidhxlc21='□';
#		$Fidhxlc22='□';
#		$Fidhxlc23='□';
#		$Fidhxlc24='□';
#		$Fidhxlc25='□';
#
#		$Bingonolc01=0;
#		$Bingonolc02=0;
#		$Bingonolc03=0;
#		$Bingonolc04=0;
#		$Bingonolc05=0;
#		$Bingonolc06=0;
#		$Bingonolc07=0;
#		$Bingonolc08=0;
#		$Bingonolc09=0;
#		$Bingonolc10=0;
#		$Bingonolc11=0;
#		$Bingonolc12=0;
#
#		$Bingolinenam='■';
#
#		#全１２ライン
#		$Bingolinenam='■';
#		if ($ZENKAILcline1 eq 1 or $ZENKAILcline2 eq 1){
#		#ビンゴ！
#			$Bingonolc01=1;
#			$Fidhxlc01=$Bingolinenam;
#			$Fidhxlc02=$Bingolinenam;
#			$Fidhxlc03=$Bingolinenam;
#			$Fidhxlc04=$Bingolinenam;
#			$Fidhxlc05=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 2 or $ZENKAILcline2 eq 2){
#		#ビンゴ！
#			$Bingonolc02=1;
#			$Fidhxlc06=$Bingolinenam;
#			$Fidhxlc07=$Bingolinenam;
#			$Fidhxlc08=$Bingolinenam;
#			$Fidhxlc09=$Bingolinenam;
#			$Fidhxlc10=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 3 or $ZENKAILcline2 eq 3){
#		#ビンゴ！
#			$Bingonolc03=1;
#			$Fidhxlc11=$Bingolinenam;
#			$Fidhxlc12=$Bingolinenam;
#			$Fidhxlc13=$Bingolinenam;
#			$Fidhxlc14=$Bingolinenam;
#			$Fidhxlc15=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 4 or $ZENKAILcline2 eq 4){
#		#ビンゴ！
#			$Bingonolc04=1;
#			$Fidhxlc16=$Bingolinenam;
#			$Fidhxlc17=$Bingolinenam;
#			$Fidhxlc18=$Bingolinenam;
#			$Fidhxlc19=$Bingolinenam;
#			$Fidhxlc20=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 5 or $ZENKAILcline2 eq 5){
#		#ビンゴ！
#			$Bingonolc05=1;
#			$Fidhxlc21=$Bingolinenam;
#			$Fidhxlc22=$Bingolinenam;
#			$Fidhxlc23=$Bingolinenam;
#			$Fidhxlc24=$Bingolinenam;
#			$Fidhxlc25=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 6 or $ZENKAILcline2 eq 6){
#		#ビンゴ！
#			$Bingonolc06=1;
#			$Fidhxlc01=$Bingolinenam;
#			$Fidhxlc06=$Bingolinenam;
#			$Fidhxlc11=$Bingolinenam;
#			$Fidhxlc16=$Bingolinenam;
#			$Fidhxlc21=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 7 or $ZENKAILcline2 eq 7){
#		#ビンゴ！
#			$Bingonolc07=1;
#			$Fidhxlc02=$Bingolinenam;
#			$Fidhxlc07=$Bingolinenam;
#			$Fidhxlc12=$Bingolinenam;
#			$Fidhxlc17=$Bingolinenam;
#			$Fidhxlc22=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 8 or $ZENKAILcline2 eq 8){
#		#ビンゴ！
#			$Bingonolc08=1;
#			$Fidhxlc03=$Bingolinenam;
#			$Fidhxlc08=$Bingolinenam;
#			$Fidhxlc13=$Bingolinenam;
#			$Fidhxlc18=$Bingolinenam;
#			$Fidhxlc23=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 9 or $ZENKAILcline2 eq 9){
#		#ビンゴ！
#			$Bingonolc09=1;
#			$Fidhxlc04=$Bingolinenam;
#			$Fidhxlc09=$Bingolinenam;
#			$Fidhxlc14=$Bingolinenam;
#			$Fidhxlc19=$Bingolinenam;
#			$Fidhxlc24=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 10 or $ZENKAILcline2 eq 10){
#		#ビンゴ！
#			$Bingonolc10=1;
#			$Fidhxlc05=$Bingolinenam;
#			$Fidhxlc10=$Bingolinenam;
#			$Fidhxlc15=$Bingolinenam;
#			$Fidhxlc20=$Bingolinenam;
#			$Fidhxlc25=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 11 or $ZENKAILcline2 eq 11){
#		#ビンゴ！
#			$Bingonolc11=1;
#			$Fidhxlc01=$Bingolinenam;
#			$Fidhxlc07=$Bingolinenam;
#			$Fidhxlc13=$Bingolinenam;
#			$Fidhxlc19=$Bingolinenam;
#			$Fidhxlc25=$Bingolinenam;
#		}
#		if ($ZENKAILcline1 eq 12 or $ZENKAILcline2 eq 12){
#		#ビンゴ！
#			$Bingonolc12=1;
#			$Fidhxlc21=$Bingolinenam;
#			$Fidhxlc17=$Bingolinenam;
#			$Fidhxlc13=$Bingolinenam;
#			$Fidhxlc09=$Bingolinenam;
#			$Fidhxlc05=$Bingolinenam;
#		}
#
#		print "<br />\n";
#		print "★ラッキービンゴライン ■並びライン<br />\n";
#		print "下記の並びラインでさらに配当が倍！<br />\n";
#
#		print "<font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
#		print "<br />\n";
#		print "$Fidhxlc01 $Fidhxlc02 $Fidhxlc03 $Fidhxlc04 $Fidhxlc05<br />\n";
#		print "$Fidhxlc06 $Fidhxlc07 $Fidhxlc08 $Fidhxlc09 $Fidhxlc10<br />\n";
#		print "$Fidhxlc11 $Fidhxlc12 $Fidhxlc13 $Fidhxlc14 $Fidhxlc15<br />\n";
#		print "$Fidhxlc16 $Fidhxlc17 $Fidhxlc18 $Fidhxlc19 $Fidhxlc20<br />\n";
#		print "$Fidhxlc21 $Fidhxlc22 $Fidhxlc23 $Fidhxlc24 $Fidhxlc25<br />\n";
#		print "</font>\n";



	$Keibanam = "第 $BingoID 回七福神のメールでビンゴ。 $now";

	print "<b> $Keibanam </b>\n";
	print "<br />\n";


	if ($Trktim >= '21:00:00' and $Trktim <= '21:59:59' ){
		print "<br /><font size=\"3\" color=\"#0000FF\" ><b>今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br />現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br />ビンゴカードを参加手続きできる時間帯 22:00～（翌日）20:59 で参加手続き、または取り消ししてください。</b></font><br /><br />\n";
	}

#	print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br />見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br />\n";
#	print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br />\n";
#	print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br />\n";
#	print "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、「取り消す」ボタンを押してくださいね。</b></font><br />\n";
#	print "<font size=\"2\"  color=#0000FF ><b>１ビンゴカード あたり、 100000 ＧＰまでが上限です。</b></font><br />\n";

	if ( $Gp >  100000 * 1){
		$Gp = 100000 * 1;
	}

#	print "<font size=\"3\"><b>$THname 様は、<br /><font color=#0000FF> $Gp ＧＰまで </font> かけることが出来ます。</b></font><br />\n";
#	print "ビンゴカードを参加手続きします。\n";
#	print "<br />\n";
#	print "さらにラッキービンゴラインでそろえた場合は、倍率がアップします。（さらに ×5-10）<br />\n";
#	print "ラッキービンゴラインで倍率がアップすることで、最大で10000倍までビンゴオッズは引きあがります<br />\n";
#	print "<br />\n";
#	print "ビンゴカードは、下記の５×５のマス目です。下記のボタンをマウスでクリックして、01～25までの番号をあなたが設定してください。<br />\n";
#	print "設定が完了したら、「参加する」ボタンを押してくださいね。<br />\n";
#	print "<br />\n";
#	print "<font size=\"3\"><b>下記で 01～25 の番号を設定すると、01～25 までの25個の数字が自動抽選されて、<br />オープンされていきます。番号抽選の回数は１５回です。</b></font><br />\n";
#	print "<font size=\"3\"><b>番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。</b></font><br />\n";
#	print "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br />\n";
#	print "<br />\n";
#
#	print "スケジュールは、<br />\n";
#	print "参加できる時間帯 22:00～（翌日）20:59<br />抽選 11:00 → 14:00 → 21:00<br />\n";
#	print "<br />\n";

	print "<object declare id=\"sw1\" data=\"bingos.swf?as=$MembID&amp;xn=$XNkyymd&amp;xt=$XNkytim\" type=\"application/x-shockwave-flash\" width=\"200\" height=\"200\" >\n";

	print "<param name=\"bgcolor\" value=\"#99CCCC\" />\n";
	print "<param name=\"loop\" value=\"on\" />\n";
	print "<param name=\"quality\" value=\"high\" />\n";
	print "<param name=\"as\" value=\"$MembID\" />\n";

	print "</object >\n";


	print "<a iswf=\"#sw1\" href=\"./index.htm\" >ENTER\n";
	print "</a >\n";

	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3430_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>今回のビンゴにまだ参加していません。</b></font><br />\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br />\n";

		$Fidkitaigp = int($Gp*0.1);
		if ($Fidkitaigp < 1){
			$Fidkitaigp = $Gp;
		}

	}else{
	#レースが行われていた。
		$ref = $sth->fetchrow_hashref();

	       	$Fidkitaigp = $ref->{'FIDKITAIGP'};
		
	}


	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3440_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		#print "<font size=\"3\"><b>七福神のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br />\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br />\n";

	}else{
	#レースが行われていた。

		$Fidhx01='  ';
		$Fidhx02='  ';
		$Fidhx03='  ';
		$Fidhx04='  ';
		$Fidhx05='  ';
		$Fidhx06='  ';
		$Fidhx07='  ';
		$Fidhx08='  ';
		$Fidhx09='  ';
		$Fidhx10='  ';
		$Fidhx11='  ';
		$Fidhx12='  ';
		$Fidhx13='  ';
		$Fidhx14='  ';
		$Fidhx15='  ';
		$Fidhx16='  ';
		$Fidhx17='  ';
		$Fidhx18='  ';
		$Fidhx19='  ';
		$Fidhx20='  ';
		$Fidhx21='  ';
		$Fidhx22='  ';
		$Fidhx23='  ';
		$Fidhx24='  ';
		$Fidhx25='  ';


		while($ref = $sth->fetchrow_hashref()) {

		       	$FID = $ref->{'FID'};
		       	$Fidn = $ref->{'FIDN'};
		       	$Fidh = $ref->{'FIDH'};
		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

			#２桁に調整する
			$Fidn = substr($Fidn+100,1,2);



			if ($Fidh eq 0){
			#クローズ
				$Fidnx='  '; 
			}else{
			#オープン
				$Fidnx=$Fidn; 
			}

			#ビンゴカードのオープン状況を作成します。
			if ($FID eq 1){
				$Fidn01=$Fidn;
				$Fidh01=$Fidh;
				$Fidnx01=$Fidnx;
			}elsif ($FID eq 2){
				$Fidn02=$Fidn;
				$Fidh02=$Fidh;
				$Fidnx02=$Fidnx;
			}elsif ($FID eq 3){
				$Fidn03=$Fidn;
				$Fidh03=$Fidh;
				$Fidnx03=$Fidnx;
			}elsif ($FID eq 4){
				$Fidn04=$Fidn;
				$Fidh04=$Fidh;
				$Fidnx04=$Fidnx;
			}elsif ($FID eq 5){
				$Fidn05=$Fidn;
				$Fidh05=$Fidh;
				$Fidnx05=$Fidnx;
			}elsif ($FID eq 6){
				$Fidn06=$Fidn;
				$Fidh06=$Fidh;
				$Fidnx06=$Fidnx;
			}elsif ($FID eq 7){
				$Fidn07=$Fidn;
				$Fidh07=$Fidh;
				$Fidnx07=$Fidnx;
			}elsif ($FID eq 8){
				$Fidn08=$Fidn;
				$Fidh08=$Fidh;
				$Fidnx08=$Fidnx;
			}elsif ($FID eq 9){
				$Fidn09=$Fidn;
				$Fidh09=$Fidh;
				$Fidnx09=$Fidnx;
			}elsif ($FID eq 10){
				$Fidn10=$Fidn;
				$Fidh10=$Fidh;
				$Fidnx10=$Fidnx;
			}elsif ($FID eq 11){
				$Fidn11=$Fidn;
				$Fidh11=$Fidh;
				$Fidnx11=$Fidnx;
			}elsif ($FID eq 12){
				$Fidn12=$Fidn;
				$Fidh12=$Fidh;
				$Fidnx12=$Fidnx;
			}elsif ($FID eq 13){
				$Fidn13=$Fidn;
				$Fidh13=$Fidh;
				$Fidnx13=$Fidnx;
			}elsif ($FID eq 14){
				$Fidn14=$Fidn;
				$Fidh14=$Fidh;
				$Fidnx14=$Fidnx;
			}elsif ($FID eq 15){
				$Fidn15=$Fidn;
				$Fidh15=$Fidh;
				$Fidnx15=$Fidnx;
			}elsif ($FID eq 16){
				$Fidn16=$Fidn;
				$Fidh16=$Fidh;
				$Fidnx16=$Fidnx;
			}elsif ($FID eq 17){
				$Fidn17=$Fidn;
				$Fidh17=$Fidh;
				$Fidnx17=$Fidnx;
			}elsif ($FID eq 18){
				$Fidn18=$Fidn;
				$Fidh18=$Fidh;
				$Fidnx18=$Fidnx;
			}elsif ($FID eq 19){
				$Fidn19=$Fidn;
				$Fidh19=$Fidh;
				$Fidnx19=$Fidnx;
			}elsif ($FID eq 20){
				$Fidn20=$Fidn;
				$Fidh20=$Fidh;
				$Fidnx20=$Fidnx;
			}elsif ($FID eq 21){
				$Fidn21=$Fidn;
				$Fidh21=$Fidh;
				$Fidnx21=$Fidnx;
			}elsif ($FID eq 22){
				$Fidn22=$Fidn;
				$Fidh22=$Fidh;
				$Fidnx22=$Fidnx;
			}elsif ($FID eq 23){
				$Fidn23=$Fidn;
				$Fidh23=$Fidh;
				$Fidnx23=$Fidnx;
			}elsif ($FID eq 24){
				$Fidn24=$Fidn;
				$Fidh24=$Fidh;
				$Fidnx24=$Fidnx;
			}elsif ($FID eq 25){
				$Fidn25=$Fidn;
				$Fidh25=$Fidh;
				$Fidnx25=$Fidnx;
			}
		}


		print  "★あなたのビンゴカード設定<br />\n";
		#print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "$Fidn01 $Fidn02 $Fidn03 $Fidn04 $Fidn05<br />\n";
		print "$Fidn06 $Fidn07 $Fidn08 $Fidn09 $Fidn10<br />\n";
		print "$Fidn11 $Fidn12 $Fidn13 $Fidn14 $Fidn15<br />\n";
		print "$Fidn16 $Fidn17 $Fidn18 $Fidn19 $Fidn20<br />\n";
		print "$Fidn21 $Fidn22 $Fidn23 $Fidn24 $Fidn25<br />\n";

		#print "              </font>\n";


	}


		$Fidhxopen01='□';
		$Fidhxopen02='□';
		$Fidhxopen03='□';
		$Fidhxopen04='□';
		$Fidhxopen05='□';
		$Fidhxopen06='□';
		$Fidhxopen07='□';
		$Fidhxopen08='□';
		$Fidhxopen09='□';
		$Fidhxopen10='□';
		$Fidhxopen11='□';
		$Fidhxopen12='□';
		$Fidhxopen13='□';
		$Fidhxopen14='□';
		$Fidhxopen15='□';
		$Fidhxopen16='□';
		$Fidhxopen17='□';
		$Fidhxopen18='□';
		$Fidhxopen19='□';
		$Fidhxopen20='□';
		$Fidhxopen21='□';
		$Fidhxopen22='□';
		$Fidhxopen23='□';
		$Fidhxopen24='□';
		$Fidhxopen25='□';


		$Fidhxlc01='□';
		$Fidhxlc02='□';
		$Fidhxlc03='□';
		$Fidhxlc04='□';
		$Fidhxlc05='□';
		$Fidhxlc06='□';
		$Fidhxlc07='□';
		$Fidhxlc08='□';
		$Fidhxlc09='□';
		$Fidhxlc10='□';
		$Fidhxlc11='□';
		$Fidhxlc12='□';
		$Fidhxlc13='□';
		$Fidhxlc14='□';
		$Fidhxlc15='□';
		$Fidhxlc16='□';
		$Fidhxlc17='□';
		$Fidhxlc18='□';
		$Fidhxlc19='□';
		$Fidhxlc20='□';
		$Fidhxlc21='□';
		$Fidhxlc22='□';
		$Fidhxlc23='□';
		$Fidhxlc24='□';
		$Fidhxlc25='□';

		$Bingonolc01=0;
		$Bingonolc02=0;
		$Bingonolc03=0;
		$Bingonolc04=0;
		$Bingonolc05=0;
		$Bingonolc06=0;
		$Bingonolc07=0;
		$Bingonolc08=0;
		$Bingonolc09=0;
		$Bingonolc10=0;
		$Bingonolc11=0;
		$Bingonolc12=0;

		$Bingolinenam='■';

		#全１２ライン
		$Bingolinenam='■';
##ラッキーライン増設ここから
		if ($Lcline1 eq 1 or $Lcline2 eq 1 or $Lcline3 eq 1 or $Lcline4 eq 1){
		#ビンゴ！
			$Bingonolc01=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}
		if ($Lcline1 eq 2 or $Lcline2 eq 2 or $Lcline3 eq 2 or $Lcline4 eq 2){
		#ビンゴ！
			$Bingonolc02=1;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
		}
		if ($Lcline1 eq 3 or $Lcline2 eq 3 or $Lcline3 eq 3 or $Lcline4 eq 3){
		#ビンゴ！
			$Bingonolc03=1;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
		}
		if ($Lcline1 eq 4 or $Lcline2 eq 4 or $Lcline3 eq 4 or $Lcline4 eq 4){
		#ビンゴ！
			$Bingonolc04=1;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
		}
		if ($Lcline1 eq 5 or $Lcline2 eq 5 or $Lcline3 eq 5 or $Lcline4 eq 5){
		#ビンゴ！
			$Bingonolc05=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 6 or $Lcline2 eq 6 or $Lcline3 eq 6 or $Lcline4 eq 6){
		#ビンゴ！
			$Bingonolc06=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc21=$Bingolinenam;
		}
		if ($Lcline1 eq 7 or $Lcline2 eq 7 or $Lcline3 eq 7 or $Lcline4 eq 7){
		#ビンゴ！
			$Bingonolc07=1;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
		}
		if ($Lcline1 eq 8 or $Lcline2 eq 8 or $Lcline3 eq 8 or $Lcline4 eq 8){
		#ビンゴ！
			$Bingonolc08=1;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
		}
		if ($Lcline1 eq 9 or $Lcline2 eq 9 or $Lcline3 eq 9 or $Lcline4 eq 9){
		#ビンゴ！
			$Bingonolc09=1;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
		}
		if ($Lcline1 eq 10 or $Lcline2 eq 10 or $Lcline3 eq 10 or $Lcline4 eq 10){
		#ビンゴ！
			$Bingonolc10=1;
			$Fidhxlc05=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 11 or $Lcline2 eq 11 or $Lcline3 eq 11 or $Lcline4 eq 11){
		#ビンゴ！
			$Bingonolc11=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 12 or $Lcline2 eq 12 or $Lcline3 eq 12 or $Lcline4 eq 12){
		#ビンゴ！
			$Bingonolc12=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}
##ラッキーライン増設ここまで

		print "<br />\n";
		print "★ラッキービンゴライン ■並びライン<br />\n";
		print "下記の並びラインでさらに配当が倍！<br />\n";

		#print "<font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "$Fidhxlc01 $Fidhxlc02 $Fidhxlc03 $Fidhxlc04 $Fidhxlc05<br />\n";
		print "$Fidhxlc06 $Fidhxlc07 $Fidhxlc08 $Fidhxlc09 $Fidhxlc10<br />\n";
		print "$Fidhxlc11 $Fidhxlc12 $Fidhxlc13 $Fidhxlc14 $Fidhxlc15<br />\n";
		print "$Fidhxlc16 $Fidhxlc17 $Fidhxlc18 $Fidhxlc19 $Fidhxlc20<br />\n";
		print "$Fidhxlc21 $Fidhxlc22 $Fidhxlc23 $Fidhxlc24 $Fidhxlc25<br />\n";
		#print "</font>\n";

#	print "<center>\n";
	print "	<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=\"Form1\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"AC\" />\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SC\" value=\"ISD_BINGO\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$MembID\"  NAME=\"MEMBID\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkyymd\"  NAME=\"NYMD\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$XNkytim\"  NAME=\"NTIM\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"0\"  NAME=\"BAXX\" />\n";
	print "<INPUT TYPE=\"hidden\" VALUE=\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" />\n";
#	print "ビンゴカードは、下記の５×５のマス目です。<br />下記の <font color=\"#FF0000\"><b>四角の -- をマウスでクリックして</b></font>、01～25までの番号をあなたが設定してください。<br />\n";
#	print "設定が完了したら、「参加する」ボタンを押してくださいね。<br />\n";
#	print "<br />\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b01  >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b02 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b03 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b04 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b05 ><br />\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b06 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b07 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b08 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b09 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b10 ><br />\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b11 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b12 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b13 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b14 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b15 ><br />\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b16 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b17 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b18 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b19 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b20 ><br />\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b21 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b22 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b23 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b24 >\n";
#	print "<input type=text size=4 maxlength=2 value=\"--\" name=b25 ><br />\n";
#	print "<br />\n";
#	print "<input type=text  size=100 value=\"01 の番号を設定してください。\" name=bxx  \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#3333FF;border:0 solid #3300FF;\"\n";
#	print " ><br />\n";
#	print "<br />\n";


	#print "ビンゴカードは、下記の５×５のマス目です。<br />下記のビンゴカードからお好きなカードをお選びください。<br />\n";
#	print "ビンゴカードは、下記の５×５のマス目です。<br />下記のビンゴカードが、\n";
#	print "ご希望に沿わなければ、<br /><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">ここをクリックするとシャッフル</a>できます。<br />\n";
#	print "最後に「これで送信」ボタンを押してくださいね。<br />\n";

##	print "最後に「これで送信」ﾎﾞﾀﾝを押してくださいね。<br />\n";

	print "<br />\n";
$NorandFID=25;
$NorandFIDN=25;

##ビンゴ配列をセットします。

##位置に対するオープン
$FID01=0;
$FID02=0;
$FID03=0;
$FID04=0;
$FID05=0;
$FID06=0;
$FID07=0;
$FID08=0;
$FID09=0;
$FID10=0;
$FID11=0;
$FID12=0;
$FID13=0;
$FID14=0;
$FID15=0;
$FID16=0;
$FID17=0;
$FID18=0;
$FID19=0;
$FID20=0;
$FID21=0;
$FID22=0;
$FID23=0;
$FID24=0;
$FID25=0;

##位置に対する数字
$FIDN01=0;
$FIDN02=0;
$FIDN03=0;
$FIDN04=0;
$FIDN05=0;
$FIDN06=0;
$FIDN07=0;
$FIDN08=0;
$FIDN09=0;
$FIDN10=0;
$FIDN11=0;
$FIDN12=0;
$FIDN13=0;
$FIDN14=0;
$FIDN15=0;
$FIDN16=0;
$FIDN17=0;
$FIDN18=0;
$FIDN19=0;
$FIDN20=0;
$FIDN21=0;
$FIDN22=0;
$FIDN23=0;
$FIDN24=0;
$FIDN25=0;


##ビンゴ数をセット





splice (@OderrndFIDW,0);
splice (@OderrndFIDW ,1,1,0);


##ケース1

$OderrndFIDW[1]=0;
$OderrndFIDW[2]=0;
$OderrndFIDW[3]=0;
$OderrndFIDW[4]=0;
$OderrndFIDW[5]=0;
$OderrndFIDW[6]=0;
$OderrndFIDW[7]=0;
$OderrndFIDW[8]=0;
$OderrndFIDW[9]=0;
$OderrndFIDW[10]=0;
$OderrndFIDW[11]=0;
$OderrndFIDW[12]=0;
$OderrndFIDW[13]=0;
$OderrndFIDW[14]=0;
$OderrndFIDW[15]=0;
$OderrndFIDW[16]=0;
$OderrndFIDW[17]=0;
$OderrndFIDW[18]=0;
$OderrndFIDW[19]=0;
$OderrndFIDW[20]=0;
$OderrndFIDW[21]=0;
$OderrndFIDW[22]=0;
$OderrndFIDW[23]=0;
$OderrndFIDW[24]=0;
$OderrndFIDW[25]=0;

splice (@OderrndFID,0);
splice (@OderrndFIDN,0);

splice (@OderrndFID ,1,1,0);
splice (@OderrndFIDN ,1,1,0);

#print "Content-type: text/html\n\n";
	$r=0;
	while(1) {
		$r++;
		if ($r >50000){
			last;
		}

		#乱数
		$RndoderID= int(rand $NorandFIDN)+1;
		if ($RndoderID < 1 or $RndoderID > 25){
#print "$r $RndoderID $NorandFIDN 7<br />\n";
			$RndoderID=7;
		}


		if ($OderrndFIDW[$RndoderID] eq 0){

			$NoBingo=$RndoderID;
			$IttiFlg=0;
			#配列の中を検索して該当するものがなければ、追加処理
			foreach $value ( @OderrndFIDN ){

				if ($value eq $NoBingo){
					##print "A→ $value: <br />";
					$IttiFlg=1;
				}
			}
			if ($IttiFlg eq 0){
			#配列の中に同じものがないときのみ追加します。
				$sthkeisairrFIDN++;
				splice (@OderrndFIDN ,$sthkeisairrFIDN,1,$NoBingo);
				if ($sthkeisairrFIDN >24){
					last;
				}
			}
			$OderrndFIDW[$RndoderID]=1;
#print "$r 50000 $NorandFIDN<br />\n";
			$r=0;
		}
	}


	$r=100;
	$rhai=0;
	while(1){
		$r++;
		$rhai++;

		if ($r > 125  ){
			last;
		}
		$no=substr($r,1,2);
		$Fidn=$OderrndFIDN[$rhai];
		$objnam='b'.$no;

		#$FID=$OderrndFID[$r];
		#$FIDN=$OderrndFIDN[$r];


		#if ($FID eq ''){
		#	$FID=0;
		#}

		#${FID.$rr}=$FID;
		#${FIDN.$rr}=$FIDN;

		$FID=$r-100;
		$Fidh=0;


		##$FID=$rr+0;

		#２桁に調整する
		$Fidn = substr($Fidn+100,1,2);

		print "<input type=\"hidden\"  value=\"$Fidn\" name=\"$objnam\"  />\n";




		if ($Fidh eq 0){
		#クローズ
			$Fidnx='□'; 
			$Fidnopenx='□'; 
		}else{
		#オープン
			$Fidnx=$Fidn; 
			$Fidnopenx='■'; 
		}

		#ビンゴカードのオープン状況を作成します。
		if ($FID eq 1){
			$Fidn01=$Fidn;
			$Fidh01=$Fidh;
			$Fidnx01=$Fidnx;
			$Fidnxopen01=$Fidnopenx;
		}elsif ($FID eq 2){
			$Fidn02=$Fidn;
			$Fidh02=$Fidh;
			$Fidnx02=$Fidnx;
			$Fidnxopen02=$Fidnopenx;
		}elsif ($FID eq 3){
			$Fidn03=$Fidn;
			$Fidh03=$Fidh;
			$Fidnx03=$Fidnx;
			$Fidnxopen03=$Fidnopenx;
		}elsif ($FID eq 4){
			$Fidn04=$Fidn;
			$Fidh04=$Fidh;
			$Fidnx04=$Fidnx;
			$Fidnxopen04=$Fidnopenx;
		}elsif ($FID eq 5){
			$Fidn05=$Fidn;
			$Fidh05=$Fidh;
			$Fidnx05=$Fidnx;
			$Fidnxopen05=$Fidnopenx;
		}elsif ($FID eq 6){
			$Fidn06=$Fidn;
			$Fidh06=$Fidh;
			$Fidnx06=$Fidnx;
			$Fidnxopen06=$Fidnopenx;
		}elsif ($FID eq 7){
			$Fidn07=$Fidn;
			$Fidh07=$Fidh;
			$Fidnx07=$Fidnx;
			$Fidnxopen07=$Fidnopenx;
		}elsif ($FID eq 8){
			$Fidn08=$Fidn;
			$Fidh08=$Fidh;
			$Fidnx08=$Fidnx;
			$Fidnxopen08=$Fidnopenx;
		}elsif ($FID eq 9){
			$Fidn09=$Fidn;
			$Fidh09=$Fidh;
			$Fidnx09=$Fidnx;
			$Fidnxopen09=$Fidnopenx;
		}elsif ($FID eq 10){
			$Fidn10=$Fidn;
			$Fidh10=$Fidh;
			$Fidnx10=$Fidnx;
			$Fidnxopen10=$Fidnopenx;
		}elsif ($FID eq 11){
			$Fidn11=$Fidn;
			$Fidh11=$Fidh;
			$Fidnx11=$Fidnx;
			$Fidnxopen11=$Fidnopenx;
		}elsif ($FID eq 12){
			$Fidn12=$Fidn;
			$Fidh12=$Fidh;
			$Fidnx12=$Fidnx;
			$Fidnxopen12=$Fidnopenx;
		}elsif ($FID eq 13){
			$Fidn13=$Fidn;
			$Fidh13=$Fidh;
			$Fidnx13=$Fidnx;
			$Fidnxopen13=$Fidnopenx;
		}elsif ($FID eq 14){
			$Fidn14=$Fidn;
			$Fidh14=$Fidh;
			$Fidnx14=$Fidnx;
			$Fidnxopen14=$Fidnopenx;
		}elsif ($FID eq 15){
			$Fidn15=$Fidn;
			$Fidh15=$Fidh;
			$Fidnx15=$Fidnx;
			$Fidnxopen15=$Fidnopenx;
		}elsif ($FID eq 16){
			$Fidn16=$Fidn;
			$Fidh16=$Fidh;
			$Fidnx16=$Fidnx;
			$Fidnxopen16=$Fidnopenx;
		}elsif ($FID eq 17){
			$Fidn17=$Fidn;
			$Fidh17=$Fidh;
			$Fidnx17=$Fidnx;
			$Fidnxopen17=$Fidnopenx;
		}elsif ($FID eq 18){
			$Fidn18=$Fidn;
			$Fidh18=$Fidh;
			$Fidnx18=$Fidnx;
			$Fidnxopen18=$Fidnopenx;
		}elsif ($FID eq 19){
			$Fidn19=$Fidn;
			$Fidh19=$Fidh;
			$Fidnx19=$Fidnx;
			$Fidnxopen19=$Fidnopenx;
		}elsif ($FID eq 20){
			$Fidn20=$Fidn;
			$Fidh20=$Fidh;
			$Fidnx20=$Fidnx;
			$Fidnxopen20=$Fidnopenx;
		}elsif ($FID eq 21){
			$Fidn21=$Fidn;
			$Fidh21=$Fidh;
			$Fidnx21=$Fidnx;
			$Fidnxopen21=$Fidnopenx;
		}elsif ($FID eq 22){
			$Fidn22=$Fidn;
			$Fidh22=$Fidh;
			$Fidnx22=$Fidnx;
			$Fidnxopen22=$Fidnopenx;
		}elsif ($FID eq 23){
			$Fidn23=$Fidn;
			$Fidh23=$Fidh;
			$Fidnx23=$Fidnx;
			$Fidnxopen23=$Fidnopenx;
		}elsif ($FID eq 24){
			$Fidn24=$Fidn;
			$Fidh24=$Fidh;
			$Fidnx24=$Fidnx;
			$Fidnxopen24=$Fidnopenx;
		}elsif ($FID eq 25){
			$Fidn25=$Fidn;
			$Fidh25=$Fidh;
			$Fidnx25=$Fidnx;
			$Fidnxopen25=$Fidnopenx;
		}





	}

	#print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
	print "$Fidn01 $Fidn02 $Fidn03 $Fidn04 $Fidn05<br />\n";
	print "$Fidn06 $Fidn07 $Fidn08 $Fidn09 $Fidn10<br />\n";
	print "$Fidn11 $Fidn12 $Fidn13 $Fidn14 $Fidn15<br />\n";
	print "$Fidn16 $Fidn17 $Fidn18 $Fidn19 $Fidn20<br />\n";
	print "$Fidn21 $Fidn22 $Fidn23 $Fidn24 $Fidn25<br />\n";

	#print "              </font>\n";

##ケース2


##ケース3


	print "<input type=\"radio\" name=\"MAXSEQ24\" value=\"\" checked  />参加する<br />\n";
	print "<input type=\"radio\" name=\"MAXSEQ24\" value=\"can\" />取り消す<br />\n";



	##print "<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\"> GPかける<br />\n";

	print "<input type=\"hidden\" name=\"FIDKITAIGP\" value=\"100000\" />\n";

	print "<br />\n";
	print "<input type=\"submit\"  value=\"これで送信\" name=\"bsubmit\" /><br />\n";
	print "取り消して、再度応募する場合も、「これで送信」ボタンを押してください。<br />\n";
	print "<br /><a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_BINGOROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">ｶｰﾄﾞを変える</a><br />\n";
	print "<br />\n";

	print "</FORM>\n";

	print "1ﾗｲﾝ×10<br />\n";
	print "2ﾗｲﾝ×50<br />\n";
	print "3ﾗｲﾝ×300<br />\n";
	print "4ﾗｲﾝ×1000<br />\n";
	print "<br />\n";
	print "ﾗｯｷｰ×5-40<br />\n";
	print "<hr>\n";
	print "$Keibanam\n";

	print "<br />\n";
	print "七福神のﾒｰﾙでﾋﾞﾝｺﾞ(ｱｲﾈｯﾄﾏｺﾄ)<br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";


	print "</body>\n";
	print "</html>\n";


}
1;

sub GET_RONDUM{


	$Maxrand=$GET_RONDUMMAX;
	$WorkLoop=0;
	$SAIDAIMaxrand=$Maxrand;
	splice (@RandSeq,0);
	splice (@RandSeqM,0);
	splice (@RandSeqMC,0);
	splice (@RandGet,0);

	##まずは、配列の作成
	$r=0;
	while(1){
		$WorkLoop++;
		if ($WorkLoop > $Maxrand){
			last;
		}

		$RandSeq[$WorkLoop]=$WorkLoop;
		$RandSeqM[$WorkLoop]=1;
		$RandSeqMC[$WorkLoop]=1;

	}




	##配列の中のうちひとつを取り出す
	##添え字がＭＡＸ
	$roopmax=0;
	while(1){


		$roopmax++;
		if ($roopmax >5000){
print $roopmax." roopmax <br />\n";
			last;
		}
		if ($SAIDAIMaxrand < 1){
print $SAIDAIMaxrand."SAIDAIMaxrand  <br />\n";
			last;
		}

		$Randomno= int(rand $SAIDAIMaxrand);

		$RandGet[$Randomno]=$RandSeq[$Randomno];
		$RandSeqM[$Randomno]=0;

		@RandSeqMC=@RandSeqM;
print $RandGet[$Randomno]."<br />\n";

		splice (@RandSeq,0);
		splice (@RandSeqM,0);


		##配列を作成しなおします。
		$r=0;
		$WorkLoopNew=0;
		$WorkLoop=0;
		while(1){
			$WorkLoop++;
			if ($WorkLoop > $SAIDAIMaxrand){
				last;
			}

			if ($RandSeqMC[$WorkLoop] eq 0){
print $RandSeq[$WorkLoopNew]." RandSeq 0<br />\n";
			}else{
				$WorkLoopNew++;
				$RandSeq[$WorkLoopNew]=$WorkLoop;
				$RandSeqM[$WorkLoopNew]=1;
print $RandSeq[$WorkLoopNew]." RandSeq 1<br />\n";
			}

		}

		$SAIDAIMaxrand=$WorkLoopNew;
	}



}
1;
