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
sub DSP_BINGOROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;







$Ksanmsg='';
$Coinhatudo=0;

###さらに、ツクル君のコインを持っていると、発動します！
	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1000;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告４個まで発動）<br>\n";
		$Coinhatudo=4;

	}


	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1001;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告５個まで発動）<br>\n";
		$Coinhatudo=5;

	}

	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1002;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告６個まで発動）<br>\n";
		$Coinhatudo=6;

	}

	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1003;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告７個まで発動）<br>\n";
		$Coinhatudo=7;

	}

	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1008;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告１２個まで発動）<br>\n";
		$Coinhatudo=12;

	}


	$PistrMEMBID=$MembID;
	$PistrGETCOINID=$PCCOINID_1009;
	SQL_CHK_6052_MEMBIDGETCOINID();
	if ($intRet eq 0){
		$Getcoinzannow=0;
	}else{
		$ref = $sth->fetchrow_hashref();
		$Getcoinzannow = $ref->{'GETCOINZANNOW'};
	}

	if ($Getcoinzannow > 0){
		$Coingp=$Getgp;
		$Getgp=$Getgp+$Coingp;
		$CoingpFmt=$Coingp;
		$CoingpFmt=COV_NUMCONMA($CoingpFmt);

		$Ksanmsg = "コイン発動でさらに $CoingpFmt ＧＰ（ビンゴ予\告１５個まで発動）<br>\n";
		$Coinhatudo=15;

	}


##参照できる抽選番号までを一覧で印字します。





	#現在行われているビンゴのＩＤを取得します。
	SQL_CHK_3410_BINGOIDDESC2();
	if ($intRet eq 0){
	#ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		DSP_INPUTERRMSG();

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

	       	$TyusenF1 = $ref->{'F1'};
	       	$TyusenF2 = $ref->{'F2'};
	       	$TyusenF3 = $ref->{'F3'};
	       	$TyusenF4 = $ref->{'F4'};
	       	$TyusenF5 = $ref->{'F5'};
	       	$TyusenF6 = $ref->{'F6'};
	       	$TyusenF7 = $ref->{'F7'};
	       	$TyusenF8 = $ref->{'F8'};
	       	$TyusenF9 = $ref->{'F9'};
	       	$TyusenF10 = $ref->{'F10'};
	       	$TyusenF11 = $ref->{'F11'};
	       	$TyusenF12 = $ref->{'F12'};
	       	$TyusenF13 = $ref->{'F13'};
	       	$TyusenF14 = $ref->{'F14'};
	       	$TyusenF15 = $ref->{'F15'};


		$TyusenF1  = substr($TyusenF1+100,1,2);
		$TyusenF2  = substr($TyusenF2+100,1,2);
		$TyusenF3  = substr($TyusenF3+100,1,2);
		$TyusenF4  = substr($TyusenF4+100,1,2);
		$TyusenF5  = substr($TyusenF5+100,1,2);
		$TyusenF6  = substr($TyusenF6+100,1,2);
		$TyusenF7  = substr($TyusenF7+100,1,2);
		$TyusenF8  = substr($TyusenF8+100,1,2);
		$TyusenF9  = substr($TyusenF9+100,1,2);
		$TyusenF10 = substr($TyusenF10+100,1,2);
		$TyusenF11 = substr($TyusenF11+100,1,2);
		$TyusenF12 = substr($TyusenF12+100,1,2);
		$TyusenF13 = substr($TyusenF13+100,1,2);
		$TyusenF14 = substr($TyusenF14+100,1,2);
		$TyusenF15 = substr($TyusenF15+100,1,2);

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



$GpMax=1000000;
	if($Regkbn eq $PCREGKBNID_01){
		$GpMax=100000;
	}
	if ( $Gp >  $GpMax * 1){
		$Gp = $GpMax * 1;
	}

	print "Content-type: text/html\n\n";

##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();



	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";





#	print "var a=0;\n";
#	print "function SetBingoNumSt(){\n";
#	print "   a=document.Form1.BAXX.value;\n";
#	print "}\n";
	print "function SetBingoNum(bobj){\n";
	print "var a=parseInt(document.Form1.BAXX.value);\n";
	#print "	if (a == 0){\n";
	#print "   a=document.Form1.BAXX.value;\n";
	#print "   a = document.Form1.BAXX.value;\n";
	#print "	}\n";
	print "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	print "		a = a + 1;\n";
	print "		b = 100 + a;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";

	print "		document.Form1.elements[\"b\"+bobj].value = b;\n";

	#print "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/b\" + b + \".gif\"; \n";

	print "		c = a + 1;\n";
	print "		b = 100 + c;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "	if (a < 25){\n";
	print "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	print "	}else{\n";
	print "		document.Form1.bxx.value = \"設定が完了しました。あなたのかけるＧＰを入力して「参加する」ボタンを押してください。\";\n";
	print "	}\n";
	print "	}\n";
	print "document.Form1.BAXX.value=a;\n";
	print "}\n";
	print "function SetBingoNums(){\n";
	print "var a=parseInt(document.Form1.BAXX.value);\n";
	print "	if (a < 25){\n";
	print "	        if (a < 1){\n";
	print "		   a = 0;\n";
	print "	        }\n";
	print "		b = 100 + a + 1;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "		alert(\"次の番号 \"+ b + \" を設定してください。\");\n";
	print "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	print "	}else{\n";
	print "	        document.Form1.submit();\n";
	print "	}\n";
	print "}\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	#print "	document.Form1.AC.value = act;\n";
	#print "	document.Form1.SC.value = stcall;\n";
	print "	document.Form1.FIDKITAIGP.value = 0;\n";
	print "	document.Form1.submit();\n";
	print "}\n";

	print "function SetBingoNumsCls(){\n";
	#print "var bingonum = new Array(25);\n";
	#print "var bingonumget = new Array(25);\n";
	#print "var a=0;\n";
	print " for (i=1;i<26;i++){\n";

	print "		bo = 100 + i ;\n";
	print "		theSTRB = new String(bo);\n";
	print "		bo = theSTRB.substr(1,2);\n";
	print "		document.Form1.elements[\"b\"+bo].value = \"--\";\n";
	#print "		document.Form1.elements[\"b\"+bo+\"i\"].src = \"images/bset.gif\"; \n";

	print "	}\n";
	print "}\n";





	print "function SetBingoNumsDef(){\n";
	print "var bingonum = new Array(25);\n";
	print "var bingonumget = new Array(25);\n";
	print "var a=0;\n";
	print " for (i=1;i<26;i++){\n";
	print "  bingonum[i]=i;\n";
	print " }\n";
	print " for (i=1;i<26;i++){\n";
	print "  for (ii=1;ii<5000;ii++){\n";
	print "   myRnd = Math.floor(Math.random()*25); // 0～(myLine-1)の乱数を求める\n";
	print "   myRnd = myRnd+1;\n";
	print "   if (bingonum[myRnd]==0){;\n";
	print "   }else{ \n";
	print "    bingonumget[i]=bingonum[myRnd];\n";
	print "    bingonum[myRnd]=0;\n";
	print "    break;\n";
	print "   }\n";
	print "  }\n";
	print "		a = a + 1;\n";
	print "		b = 100 + a;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "\n";
	print "\n";
	print "		bo = 100 + bingonumget[i];\n";
	print "		theSTRB = new String(bo);\n";
	print "		bo = theSTRB.substr(1,2);\n";
	print "\n";
	print "		document.Form1.elements[\"b\"+bo].value = b;\n";
	#print "		document.Form1.elements[\"b\"+bo+\"i\"].src = \"images/b\" + b + \".gif\"; \n";

	print "		c = a + 1;\n";
	print "		b = 100 + c;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "	if (a < 25){\n";
	print "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	print "	}else{\n";
	print "		document.Form1.bxx.value = \"設定が完了しました。あなたのかけるＧＰを入力して「参加する」ボタンを押してください。\";\n";
	print "	}\n";
	print " }\n";
	print "document.Form1.BAXX.value=a;\n";
	print "}\n";


	print "function MOverB(bobj){\n";
	print "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	#print "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/bseta.gif\"; \n";
	print "	}\n";
	print "}\n";

	print "function MOnB(bobj){\n";
	print "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	#print "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/bset.gif\"; \n";
	print "	}\n";
	print "}\n";

	print "//-->\n";
	print "</SCRIPT>\n";









	$Keibanam = "第 $ZENKAIBingoID 回 （現在抽選中です）";



	print "ツクル君のメールでビンゴ！へ参加するためには、まずビンゴカードの設定が必要です。<br>\n";
	#print "      下記のビンゴカードの設定を行ってください。<br>\n";
	print "      <br>\n";
	print "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "        <tr>\n";

		print "            <FORM action=$PCCGINAME_00 method=POST name=Formopn>\n";

	print "          <td>\n";

	print "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "        <tr>\n";
	print "          <td><font size=\"3\"><b>$Keibanam</b></font><br>\n";


	print "            <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "                <tr>\n";
	print "                  <td width=\"150\" align=\"left\" valign=\"top\" >\n";

	print "<center><img border=0 src=\"$PCIMAGFILE/bcard.gif\" ><br></center> \n";

	$PistrBINGOID = $ZENKAIBingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3430_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>現在抽選中のツクル君のメールでビンゴのビンゴカードは参加手続きしませんでした。</b></font><br>\n";

		$ZENKAIFidkitaigp = 0;

	}else{
	#レースが行われていた。
		$ref = $sth->fetchrow_hashref();

	       	$ZENKAIFidkitaigp = $ref->{'FIDKITAIGP'};
		
	}


	

	$PistrBINGOID = $ZENKAIBingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3440_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		#print "<font size=\"3\"><b>ツクル君のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

		print "                  </td>\n";

	}else{
	#レースが行われていた。




	$Fidn01=0;
	$Fidn02=0;
	$Fidn03=0;
	$Fidn04=0;
	$Fidn05=0;
	$Fidn06=0;
	$Fidn07=0;
	$Fidn08=0;
	$Fidn09=0;
	$Fidn10=0;
	$Fidn11=0;
	$Fidn12=0;
	$Fidn13=0;
	$Fidn14=0;
	$Fidn15=0;
	$Fidn16=0;
	$Fidn17=0;
	$Fidn18=0;
	$Fidn19=0;
	$Fidn20=0;
	$Fidn21=0;
	$Fidn22=0;
	$Fidn23=0;
	$Fidn24=0;
	$Fidn25=0;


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

		while($ref = $sth->fetchrow_hashref()) {

		       	$FID = $ref->{'FID'};
		       	$Fidn = $ref->{'FIDN'};
		       	$Fidh = $ref->{'FIDH'};
		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

			#２桁に調整する
			$Fidn = substr($Fidn+100,1,2);
			$FIDZZ = substr($FID+100,1,2);

##試験
#if ($FID eq '11' or $FID eq '12' or $FID eq '13'or $FID eq '14' ){
#	$Fidh=1;
#}


			if ($Fidh eq 0){
			#クローズ
				$Fidnx=$Fidn*1; 
				$Fidnopenx=$Fset2; 
			}else{
			#オープン
				$Fidnx=200; 
				$Fidnopenx=$Fset4; 
				##$Fidnxximg=$Fset4;

			}

			#ビンゴカードのオープン状況を作成します。
			if ($FID eq 1){
				$Fidn01=$Fidnx;
				$Fidh01=$Fidh;
			}elsif ($FID eq 2){
				$Fidn02=$Fidnx;
				$Fidh02=$Fidh;
			}elsif ($FID eq 3){
				$Fidn03=$Fidnx;
				$Fidh03=$Fidh;
			}elsif ($FID eq 4){
				$Fidn04=$Fidnx;
				$Fidh04=$Fidh;
			}elsif ($FID eq 5){
				$Fidn05=$Fidnx;
				$Fidh05=$Fidh;
			}elsif ($FID eq 6){
				$Fidn06=$Fidnx;
				$Fidh06=$Fidh;
			}elsif ($FID eq 7){
				$Fidn07=$Fidnx;
				$Fidh07=$Fidh;
			}elsif ($FID eq 8){
				$Fidn08=$Fidnx;
				$Fidh08=$Fidh;
			}elsif ($FID eq 9){
				$Fidn09=$Fidnx;
				$Fidh09=$Fidh;
			}elsif ($FID eq 10){
				$Fidn10=$Fidnx;
				$Fidh10=$Fidh;
			}elsif ($FID eq 11){
				$Fidn11=$Fidnx;
				$Fidh11=$Fidh;
			}elsif ($FID eq 12){
				$Fidn12=$Fidnx;
				$Fidh12=$Fidh;
			}elsif ($FID eq 13){
				$Fidn13=$Fidnx;
				$Fidh13=$Fidh;
			}elsif ($FID eq 14){
				$Fidn14=$Fidnx;
				$Fidh14=$Fidh;
			}elsif ($FID eq 15){
				$Fidn15=$Fidnx;
				$Fidh15=$Fidh;
			}elsif ($FID eq 16){
				$Fidn16=$Fidnx;
				$Fidh16=$Fidh;
			}elsif ($FID eq 17){
				$Fidn17=$Fidnx;
				$Fidh17=$Fidh;
			}elsif ($FID eq 18){
				$Fidn18=$Fidnx;
				$Fidh18=$Fidh;
			}elsif ($FID eq 19){
				$Fidn19=$Fidnx;
				$Fidh19=$Fidh;
			}elsif ($FID eq 20){
				$Fidn20=$Fidnx;
				$Fidh20=$Fidh;
			}elsif ($FID eq 21){
				$Fidn21=$Fidnx;
				$Fidh21=$Fidh;
			}elsif ($FID eq 22){
				$Fidn22=$Fidnx;
				$Fidh22=$Fidh;
			}elsif ($FID eq 23){
				$Fidn23=$Fidnx;
				$Fidh23=$Fidh;
			}elsif ($FID eq 24){
				$Fidn24=$Fidnx;
				$Fidh24=$Fidh;
			}elsif ($FID eq 25){
				$Fidn25=$Fidnx;
				$Fidh25=$Fidh;
			}
		}


##
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


##FLASH
		print "\n";
		print "<!-- URL's used in the movie-->\n";
		print "<!-- text used in the movie-->\n";
		print "<!--Copy Right(c) 2003 AiNetMakoto.All right reselved.-->\n";
		print "<OBJECT classid=\"clsid:D27CDB6E-AE6D-11cf-96B8-444553540000\"\n";
		print " codebase=\"http://download.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,0,0\"\n";
		print " WIDTH=\"120\" HEIGHT=\"120\" id=\"bingov1\" ALIGN=\"\">\n";
		print " <PARAM NAME=movie VALUE=\"$PCSSL_20/bingov1.swf?$Li1&amp;$t1\">\n";
		print " <PARAM NAME=flashvars VALUE=\"$Li1&amp;$t1\" >\n";
		print " <PARAM NAME=quality VALUE=high>\n";
		print " <PARAM NAME=bgcolor VALUE=#FFFFFF>\n";
		print " <EMBED src=\"$PCSSL_20/bingov1.swf?$Li1&amp;$t1\"\n";
		print "  quality=high bgcolor=#FFFFFF  WIDTH=\"120\" HEIGHT=\"120\" NAME=\"bingov1\" ALIGN=\"\"\n";
		print "  TYPE=\"application/x-shockwave-flash\" PLUGINSPAGE=\"http://www.macromedia.com/go/getflashplayer\"\n";
		print "  flashvars=\"$Li1&amp;$t1\"\n";
		print " >\n";
		print " </EMBED>\n";
		print "</OBJECT>\n";

		print "<br><font size=\"2\" color=\"#0000FF\"><b>× $ZENKAIFidkitaigp GP</b></font>\n";


		print "                  </td>\n";


	}
##ラッキーライン
	print "                  <td width=\"150\" align=\"left\" valign=\"top\" >\n";

	print "<center><img border=0 src=\"$PCIMAGFILE/bclhead.gif\" ><br></center> \n";

	$Fidn01=0;
	$Fidn02=0;
	$Fidn03=0;
	$Fidn04=0;
	$Fidn05=0;
	$Fidn06=0;
	$Fidn07=0;
	$Fidn08=0;
	$Fidn09=0;
	$Fidn10=0;
	$Fidn11=0;
	$Fidn12=0;
	$Fidn13=0;
	$Fidn14=0;
	$Fidn15=0;
	$Fidn16=0;
	$Fidn17=0;
	$Fidn18=0;
	$Fidn19=0;
	$Fidn20=0;
	$Fidn21=0;
	$Fidn22=0;
	$Fidn23=0;
	$Fidn24=0;
	$Fidn25=0;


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

	$Bingolinenam=$Fset4;

	#全１２ライン
	$Bingolinenam=$Fset4;
##ラッキーライン増設ここから
	if ($ZENKAILcline1 eq 1 or $ZENKAILcline2 eq 1 or $ZENKAILcline3 eq 1 or $ZENKAILcline4 eq 1){
	#ビンゴ！
		$Bingonolc01=1;
		$Fidn01=200;
		$Fidn02=200;
		$Fidn03=200;
		$Fidn04=200;
		$Fidn05=200;
	}
	if ($ZENKAILcline1 eq 2 or $ZENKAILcline2 eq 2 or $ZENKAILcline3 eq 2 or $ZENKAILcline4 eq 2){
	#ビンゴ！
		$Bingonolc02=1;
		$Fidn06=200;
		$Fidn07=200;
		$Fidn08=200;
		$Fidn09=200;
		$Fidn10=200;
	}
	if ($ZENKAILcline1 eq 3 or $ZENKAILcline2 eq 3 or $ZENKAILcline3 eq 3 or $ZENKAILcline4 eq 3){
	#ビンゴ！
		$Bingonolc03=1;
		$Fidn11=200;
		$Fidn12=200;
		$Fidn13=200;
		$Fidn14=200;
		$Fidn15=200;
	}
	if ($ZENKAILcline1 eq 4 or $ZENKAILcline2 eq 4 or $ZENKAILcline3 eq 4 or $ZENKAILcline4 eq 4){
	#ビンゴ！
		$Bingonolc04=1;
		$Fidn16=200;
		$Fidn17=200;
		$Fidn18=200;
		$Fidn19=200;
		$Fidn20=200;
	}
	if ($ZENKAILcline1 eq 5 or $ZENKAILcline2 eq 5 or $ZENKAILcline3 eq 5 or $ZENKAILcline4 eq 5){
	#ビンゴ！
		$Bingonolc05=1;
		$Fidn21=200;
		$Fidn22=200;
		$Fidn23=200;
		$Fidn24=200;
		$Fidn25=200;
	}
	if ($ZENKAILcline1 eq 6 or $ZENKAILcline2 eq 6 or $ZENKAILcline3 eq 6 or $ZENKAILcline4 eq 6){
	#ビンゴ！
		$Bingonolc06=1;
		$Fidn01=200;
		$Fidn06=200;
		$Fidn11=200;
		$Fidn16=200;
		$Fidn21=200;
	}
	if ($ZENKAILcline1 eq 7 or $ZENKAILcline2 eq 7 or $ZENKAILcline3 eq 7 or $ZENKAILcline4 eq 7){
	#ビンゴ！
		$Bingonolc07=1;
		$Fidn02=200;
		$Fidn07=200;
		$Fidn12=200;
		$Fidn17=200;
		$Fidn22=200;
	}
	if ($ZENKAILcline1 eq 8 or $ZENKAILcline2 eq 8 or $ZENKAILcline3 eq 8 or $ZENKAILcline4 eq 8){
	#ビンゴ！
		$Bingonolc08=1;
		$Fidn03=200;
		$Fidn08=200;
		$Fidn13=200;
		$Fidn18=200;
		$Fidn23=200;
	}
	if ($ZENKAILcline1 eq 9 or $ZENKAILcline2 eq 9 or $ZENKAILcline3 eq 9 or $ZENKAILcline4 eq 9){
	#ビンゴ！
		$Bingonolc09=1;
		$Fidn04=200;
		$Fidn09=200;
		$Fidn14=200;
		$Fidn19=200;
		$Fidn24=200;
	}
	if ($ZENKAILcline1 eq 10 or $ZENKAILcline2 eq 10 or $ZENKAILcline3 eq 10 or $ZENKAILcline4 eq 10){
	#ビンゴ！
		$Bingonolc10=1;
		$Fidn05=200;
		$Fidn10=200;
		$Fidn15=200;
		$Fidn20=200;
		$Fidn25=200;
	}
	if ($ZENKAILcline1 eq 11 or $ZENKAILcline2 eq 11 or $ZENKAILcline3 eq 11 or $ZENKAILcline4 eq 11){
	#ビンゴ！
		$Bingonolc11=1;
		$Fidn01=200;
		$Fidn07=200;
		$Fidn13=200;
		$Fidn19=200;
		$Fidn25=200;
	}
	if ($ZENKAILcline1 eq 12 or $ZENKAILcline2 eq 12 or $ZENKAILcline3 eq 12 or $ZENKAILcline4 eq 12){
	#ビンゴ！
		$Bingonolc12=1;
		$Fidn21=200;
		$Fidn17=200;
		$Fidn13=200;
		$Fidn09=200;
		$Fidn05=200;
	}



##ラッキーライン増設ここまで


##
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


##FLASH
		print "\n";
		print "<!-- URL's used in the movie-->\n";
		print "<!-- text used in the movie-->\n";
		print "<!--Copy Right(c) 2003 AiNetMakoto.All right reselved.-->\n";
		print "<OBJECT classid=\"clsid:D27CDB6E-AE6D-11cf-96B8-444553540000\"\n";
		print " codebase=\"http://download.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,0,0\"\n";
		print " WIDTH=\"120\" HEIGHT=\"120\" id=\"bingov2\" ALIGN=\"\">\n";
		print " <PARAM NAME=movie VALUE=\"$PCSSL_20/bingov2.swf?$Li1&amp;$t1\">\n";
		print " <PARAM NAME=flashvars VALUE=\"$Li1&amp;$t1\" >\n";
		print " <PARAM NAME=quality VALUE=high>\n";
		print " <PARAM NAME=bgcolor VALUE=#FFFFFF>\n";
		print " <EMBED src=\"$PCSSL_20/bingov2.swf?$Li1&amp;$t1\"\n";
		print "  quality=high bgcolor=#FFFFFF  WIDTH=\"120\" HEIGHT=\"120\" NAME=\"bingov2\" ALIGN=\"\"\n";
		print "  TYPE=\"application/x-shockwave-flash\" PLUGINSPAGE=\"http://www.macromedia.com/go/getflashplayer\"\n";
		print "  flashvars=\"$Li1&amp;$t1\"\n";
		print " >\n";
		print " </EMBED>\n";
		print "</OBJECT>\n";


	print "                  </td>\n";

	#print "                  <td>&nbsp;</td>\n";

	print "                </tr>\n";

	print "            </table></td>\n";

##これから参加するほう
	$Keibanam = "第 $BingoID 回 ";

	#print "          <td>$Keibanam<br>\n";
	print "          <td><font size=\"3\"><b>$Keibanam</b></font><br>\n";
	print "            <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "              <tr>\n";
	print "                <td  width=\"150\" align=\"left\" valign=\"top\" >\n";

	print "<center><img border=0 src=\"$PCIMAGFILE/bcard.gif\" ><br></center> \n";

	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3430_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>ツクル君のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

		$Fidkitaigp = int($Gp*0.1);
		if ($Fidkitaigp < 1){
			$Fidkitaigp = $Gp;
		}



#		##前回のゲームでかけていたＧＰをデフォルトにします。
#
#		$PistrMEMBID = $MembID;
#		SQL_CHK_3430_MEMBID();
#		if ($intRet eq 0){
#		}else{
#			$ref = $sth->fetchrow_hashref();
#
#		       	$Fidkitaigp = $ref->{'FIDKITAIGP'};
#
#		}


		##前回のゲームでかけていたＧＰをデフォルトにします。

		$PistrMEMBID = $MembID;
		SQL_CHK_3430_MAXBINGOIDMEMBID();
		if ($intRet eq 0){
		}else{
			$ref = $sth->fetchrow_hashref();

		       	$MaxbingoID = $ref->{'MAXBINGOID'};

			$PistrBINGOID = $MaxbingoID;
			$PistrMEMBID = $MembID;
			SQL_CHK_3430_BINGOIDMEMBID();
			if ($intRet eq 0){
			}else{
				$ref = $sth->fetchrow_hashref();

				$Fidkitaigp = $ref->{'FIDKITAIGP'};
			}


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
		#print "<font size=\"3\"><b>ツクル君のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

		print "                </td>\n";

	}else{
	#レースが行われていた。


	$Fidn01=0;
	$Fidn02=0;
	$Fidn03=0;
	$Fidn04=0;
	$Fidn05=0;
	$Fidn06=0;
	$Fidn07=0;
	$Fidn08=0;
	$Fidn09=0;
	$Fidn10=0;
	$Fidn11=0;
	$Fidn12=0;
	$Fidn13=0;
	$Fidn14=0;
	$Fidn15=0;
	$Fidn16=0;
	$Fidn17=0;
	$Fidn18=0;
	$Fidn19=0;
	$Fidn20=0;
	$Fidn21=0;
	$Fidn22=0;
	$Fidn23=0;
	$Fidn24=0;
	$Fidn25=0;


		while($ref = $sth->fetchrow_hashref()) {

		       	$FID = $ref->{'FID'};
		       	$Fidn = $ref->{'FIDN'};
		       	$Fidh = $ref->{'FIDH'};
		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

			#２桁に調整する
			$Fidn = substr($Fidn+100,1,2);




			if ($Fidh eq 0){
			#クローズ
				$Fidnx=$Fidn*1; 
				$Fidnopenx=$Fset2; 
			}else{
			#オープン
				$Fidnx=200; 
				$Fidnopenx=$Fset4; 
				##$Fidnxximg=$Fset4;

			}

			#ビンゴカードのオープン状況を作成します。
			if ($FID eq 1){
				$Fidn01=$Fidnx;
				$Fidh01=$Fidh;
			}elsif ($FID eq 2){
				$Fidn02=$Fidnx;
				$Fidh02=$Fidh;
			}elsif ($FID eq 3){
				$Fidn03=$Fidnx;
				$Fidh03=$Fidh;
			}elsif ($FID eq 4){
				$Fidn04=$Fidnx;
				$Fidh04=$Fidh;
			}elsif ($FID eq 5){
				$Fidn05=$Fidnx;
				$Fidh05=$Fidh;
			}elsif ($FID eq 6){
				$Fidn06=$Fidnx;
				$Fidh06=$Fidh;
			}elsif ($FID eq 7){
				$Fidn07=$Fidnx;
				$Fidh07=$Fidh;
			}elsif ($FID eq 8){
				$Fidn08=$Fidnx;
				$Fidh08=$Fidh;
			}elsif ($FID eq 9){
				$Fidn09=$Fidnx;
				$Fidh09=$Fidh;
			}elsif ($FID eq 10){
				$Fidn10=$Fidnx;
				$Fidh10=$Fidh;
			}elsif ($FID eq 11){
				$Fidn11=$Fidnx;
				$Fidh11=$Fidh;
			}elsif ($FID eq 12){
				$Fidn12=$Fidnx;
				$Fidh12=$Fidh;
			}elsif ($FID eq 13){
				$Fidn13=$Fidnx;
				$Fidh13=$Fidh;
			}elsif ($FID eq 14){
				$Fidn14=$Fidnx;
				$Fidh14=$Fidh;
			}elsif ($FID eq 15){
				$Fidn15=$Fidnx;
				$Fidh15=$Fidh;
			}elsif ($FID eq 16){
				$Fidn16=$Fidnx;
				$Fidh16=$Fidh;
			}elsif ($FID eq 17){
				$Fidn17=$Fidnx;
				$Fidh17=$Fidh;
			}elsif ($FID eq 18){
				$Fidn18=$Fidnx;
				$Fidh18=$Fidh;
			}elsif ($FID eq 19){
				$Fidn19=$Fidnx;
				$Fidh19=$Fidh;
			}elsif ($FID eq 20){
				$Fidn20=$Fidnx;
				$Fidh20=$Fidh;
			}elsif ($FID eq 21){
				$Fidn21=$Fidnx;
				$Fidh21=$Fidh;
			}elsif ($FID eq 22){
				$Fidn22=$Fidnx;
				$Fidh22=$Fidh;
			}elsif ($FID eq 23){
				$Fidn23=$Fidnx;
				$Fidh23=$Fidh;
			}elsif ($FID eq 24){
				$Fidn24=$Fidnx;
				$Fidh24=$Fidh;
			}elsif ($FID eq 25){
				$Fidn25=$Fidnx;
				$Fidh25=$Fidh;
			}
		}




##
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


##FLASH
		print "\n";
		print "<!-- URL's used in the movie-->\n";
		print "<!-- text used in the movie-->\n";
		print "<!--Copy Right(c) 2003 AiNetMakoto.All right reselved.-->\n";
		print "<OBJECT classid=\"clsid:D27CDB6E-AE6D-11cf-96B8-444553540000\"\n";
		print " codebase=\"http://download.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,0,0\"\n";
		print " WIDTH=\"120\" HEIGHT=\"120\" id=\"bingov3\" ALIGN=\"\">\n";
		print " <PARAM NAME=movie VALUE=\"$PCSSL_20/bingov3.swf?$Li1&amp;$t1\">\n";
		print " <PARAM NAME=flashvars VALUE=\"$Li1&amp;$t1\" >\n";
		print " <PARAM NAME=quality VALUE=high>\n";
		print " <PARAM NAME=bgcolor VALUE=#FFFFFF>\n";
		print " <EMBED src=\"$PCSSL_20/bingov3.swf?$Li1&amp;$t1\"\n";
		print "  quality=high bgcolor=#FFFFFF  WIDTH=\"120\" HEIGHT=\"120\" NAME=\"bingov3\" ALIGN=\"\"\n";
		print "  TYPE=\"application/x-shockwave-flash\" PLUGINSPAGE=\"http://www.macromedia.com/go/getflashplayer\"\n";
		print "  flashvars=\"$Li1&amp;$t1\"\n";
		print " >\n";
		print " </EMBED>\n";
		print "</OBJECT>\n";


		print "<br><font size=\"2\" color=\"#0000FF\"><b>× $Fidkitaigp GP</b></font>\n";

		print "                </td>\n";





	}



##ラッキーライン
	print "                  <td width=\"150\" align=\"left\" valign=\"top\" >\n";

	print "<center><img border=0 src=\"$PCIMAGFILE/bclhead.gif\" ><br></center> \n";

	$Bingolinenam=$Fset4;
	$Fidn01=0;
	$Fidn02=0;
	$Fidn03=0;
	$Fidn04=0;
	$Fidn05=0;
	$Fidn06=0;
	$Fidn07=0;
	$Fidn08=0;
	$Fidn09=0;
	$Fidn10=0;
	$Fidn11=0;
	$Fidn12=0;
	$Fidn13=0;
	$Fidn14=0;
	$Fidn15=0;
	$Fidn16=0;
	$Fidn17=0;
	$Fidn18=0;
	$Fidn19=0;
	$Fidn20=0;
	$Fidn21=0;
	$Fidn22=0;
	$Fidn23=0;
	$Fidn24=0;
	$Fidn25=0;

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


	#全１２ライン
	$Bingolinenam=$Fset4;
##ラッキーライン増設ここから
	if ($Lcline1 eq 1 or $Lcline2 eq 1 or $Lcline3 eq 1 or $Lcline4 eq 1){
	#ビンゴ！
		$Bingonolc01=1;
		$Fidn01=200;
		$Fidn02=200;
		$Fidn03=200;
		$Fidn04=200;
		$Fidn05=200;
	}
	if ($Lcline1 eq 2 or $Lcline2 eq 2 or $Lcline3 eq 2 or $Lcline4 eq 2){
	#ビンゴ！
		$Bingonolc02=1;
		$Fidn06=200;
		$Fidn07=200;
		$Fidn08=200;
		$Fidn09=200;
		$Fidn10=200;
	}
	if ($Lcline1 eq 3 or $Lcline2 eq 3 or $Lcline3 eq 3 or $Lcline4 eq 3){
	#ビンゴ！
		$Bingonolc03=1;
		$Fidn11=200;
		$Fidn12=200;
		$Fidn13=200;
		$Fidn14=200;
		$Fidn15=200;
	}
	if ($Lcline1 eq 4 or $Lcline2 eq 4 or $Lcline3 eq 4 or $Lcline4 eq 4){
	#ビンゴ！
		$Bingonolc04=1;
		$Fidn16=200;
		$Fidn17=200;
		$Fidn18=200;
		$Fidn19=200;
		$Fidn20=200;
	}
	if ($Lcline1 eq 5 or $Lcline2 eq 5 or $Lcline3 eq 5 or $Lcline4 eq 5){
	#ビンゴ！
		$Bingonolc05=1;
		$Fidn21=200;
		$Fidn22=200;
		$Fidn23=200;
		$Fidn24=200;
		$Fidn25=200;
	}
	if ($Lcline1 eq 6 or $Lcline2 eq 6 or $Lcline3 eq 6 or $Lcline4 eq 6){
	#ビンゴ！
		$Bingonolc06=1;
		$Fidn01=200;
		$Fidn06=200;
		$Fidn11=200;
		$Fidn16=200;
		$Fidn21=200;
	}
	if ($Lcline1 eq 7 or $Lcline2 eq 7 or $Lcline3 eq 7 or $Lcline4 eq 7){
	#ビンゴ！
		$Bingonolc07=1;
		$Fidn02=200;
		$Fidn07=200;
		$Fidn12=200;
		$Fidn17=200;
		$Fidn22=200;
	}
	if ($Lcline1 eq 8 or $Lcline2 eq 8 or $Lcline3 eq 8 or $Lcline4 eq 8){
	#ビンゴ！
		$Bingonolc08=1;
		$Fidn03=200;
		$Fidn08=200;
		$Fidn13=200;
		$Fidn18=200;
		$Fidn23=200;
	}
	if ($Lcline1 eq 9 or $Lcline2 eq 9 or $Lcline3 eq 9 or $Lcline4 eq 9){
	#ビンゴ！
		$Bingonolc09=1;
		$Fidn04=200;
		$Fidn09=200;
		$Fidn14=200;
		$Fidn19=200;
		$Fidn24=200;
	}
	if ($Lcline1 eq 10 or $Lcline2 eq 10 or $Lcline3 eq 10 or $Lcline4 eq 10){
	#ビンゴ！
		$Bingonolc10=1;
		$Fidn05=200;
		$Fidn10=200;
		$Fidn15=200;
		$Fidn20=200;
		$Fidn25=200;
	}
	if ($Lcline1 eq 11 or $Lcline2 eq 11 or $Lcline3 eq 11 or $Lcline4 eq 11){
	#ビンゴ！
		$Bingonolc11=1;
		$Fidn01=200;
		$Fidn07=200;
		$Fidn13=200;
		$Fidn19=200;
		$Fidn25=200;
	}
	if ($Lcline1 eq 12 or $Lcline2 eq 12 or $Lcline3 eq 12 or $Lcline4 eq 12){
	#ビンゴ！
		$Bingonolc12=1;
		$Fidn21=200;
		$Fidn17=200;
		$Fidn13=200;
		$Fidn09=200;
		$Fidn05=200;
	}



##ラッキーライン増設ここまで

##
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


##FLASH
		print "\n";
		print "<!-- URL's used in the movie-->\n";
		print "<!-- text used in the movie-->\n";
		print "<!--Copy Right(c) 2003 AiNetMakoto.All right reselved.-->\n";
		print "<OBJECT classid=\"clsid:D27CDB6E-AE6D-11cf-96B8-444553540000\"\n";
		print " codebase=\"http://download.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,0,0\"\n";
		print " WIDTH=\"120\" HEIGHT=\"120\" id=\"bingov4\" ALIGN=\"\">\n";
		print " <PARAM NAME=movie VALUE=\"$PCSSL_20/bingov4.swf?$Li1&amp;$t1\">\n";
		print " <PARAM NAME=flashvars VALUE=\"$Li1&amp;$t1\" >\n";
		print " <PARAM NAME=quality VALUE=high>\n";
		print " <PARAM NAME=bgcolor VALUE=#FFFFFF>\n";
		print " <EMBED src=\"$PCSSL_20/bingov4.swf?$Li1&amp;$t1\"\n";
		print "  quality=high bgcolor=#FFFFFF  WIDTH=\"120\" HEIGHT=\"120\" NAME=\"bingov4\" ALIGN=\"\"\n";
		print "  TYPE=\"application/x-shockwave-flash\" PLUGINSPAGE=\"http://www.macromedia.com/go/getflashplayer\"\n";
		print "  flashvars=\"$Li1&amp;$t1\"\n";
		print " >\n";
		print " </EMBED>\n";
		print "</OBJECT>\n";


	print "                  </td>\n";

#	print "                <td  align=\"left\" valign=\"top\">\n";



#	print "                </td>\n";
	print "              </tr>\n";
	print "            </table></td>\n";


	print "                </tr>\n";

	print "            </table></td>\n";
		print "            </FORM >\n";
	print "</tr>\n";


	print "        <tr>\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form1>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_BINGO\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"BAXX\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##これから参加するほう
#	$Fidn01img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b01i onClick=\"SetBingoNum('01');\"  onMouseover=\"MOverB('01');\"  onMouseout=\"MOnB('01');\" >";
#	$Fidn02img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b02i onClick=\"SetBingoNum('02');\"  onMouseover=\"MOverB('02');\"  onMouseout=\"MOnB('02');\" >";
#	$Fidn03img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b03i onClick=\"SetBingoNum('03');\"  onMouseover=\"MOverB('03');\"  onMouseout=\"MOnB('03');\" >";
#	$Fidn04img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b04i onClick=\"SetBingoNum('04');\"  onMouseover=\"MOverB('04');\"  onMouseout=\"MOnB('04');\" >";
#	$Fidn05img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b05i onClick=\"SetBingoNum('05');\"  onMouseover=\"MOverB('05');\"  onMouseout=\"MOnB('05');\" >";
#	$Fidn06img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b06i onClick=\"SetBingoNum('06');\"  onMouseover=\"MOverB('06');\"  onMouseout=\"MOnB('06');\" >";
#	$Fidn07img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b07i onClick=\"SetBingoNum('07');\"  onMouseover=\"MOverB('07');\"  onMouseout=\"MOnB('07');\" >";
#	$Fidn08img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b08i onClick=\"SetBingoNum('08');\"  onMouseover=\"MOverB('08');\"  onMouseout=\"MOnB('08');\" >";
#	$Fidn09img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b09i onClick=\"SetBingoNum('09');\"  onMouseover=\"MOverB('09');\"  onMouseout=\"MOnB('09');\" >";
#	$Fidn10img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b10i onClick=\"SetBingoNum('10');\"  onMouseover=\"MOverB('10');\"  onMouseout=\"MOnB('10');\" >";
#	$Fidn11img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b11i onClick=\"SetBingoNum('11');\"  onMouseover=\"MOverB('11');\"  onMouseout=\"MOnB('11');\" >";
#	$Fidn12img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b12i onClick=\"SetBingoNum('12');\"  onMouseover=\"MOverB('12');\"  onMouseout=\"MOnB('12');\" >";
#	$Fidn13img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b13i onClick=\"SetBingoNum('13');\"  onMouseover=\"MOverB('13');\"  onMouseout=\"MOnB('13');\" >";
#	$Fidn14img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b14i onClick=\"SetBingoNum('14');\"  onMouseover=\"MOverB('14');\"  onMouseout=\"MOnB('14');\" >";
#	$Fidn15img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b15i onClick=\"SetBingoNum('15');\"  onMouseover=\"MOverB('15');\"  onMouseout=\"MOnB('15');\" >";
#	$Fidn16img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b16i onClick=\"SetBingoNum('16');\"  onMouseover=\"MOverB('16');\"  onMouseout=\"MOnB('16');\" >";
#	$Fidn17img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b17i onClick=\"SetBingoNum('17');\"  onMouseover=\"MOverB('17');\"  onMouseout=\"MOnB('17');\" >";
#	$Fidn18img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b18i onClick=\"SetBingoNum('18');\"  onMouseover=\"MOverB('18');\"  onMouseout=\"MOnB('18');\" >";
#	$Fidn19img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b19i onClick=\"SetBingoNum('19');\"  onMouseover=\"MOverB('19');\"  onMouseout=\"MOnB('19');\" >";
#	$Fidn20img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b20i onClick=\"SetBingoNum('20');\"  onMouseover=\"MOverB('20');\"  onMouseout=\"MOnB('20');\" >";
#	$Fidn21img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b21i onClick=\"SetBingoNum('21');\"  onMouseover=\"MOverB('21');\"  onMouseout=\"MOnB('21');\" >";
#	$Fidn22img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b22i onClick=\"SetBingoNum('22');\"  onMouseover=\"MOverB('22');\"  onMouseout=\"MOnB('22');\" >";
#	$Fidn23img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b23i onClick=\"SetBingoNum('23');\"  onMouseover=\"MOverB('23');\"  onMouseout=\"MOnB('23');\" >";
#	$Fidn24img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b24i onClick=\"SetBingoNum('24');\"  onMouseover=\"MOverB('24');\"  onMouseout=\"MOnB('24');\" >";
#	$Fidn25img="<img src=\"images/bset.gif\" width=\"27\" height=\"27\" name=b25i onClick=\"SetBingoNum('25');\"  onMouseover=\"MOverB('25');\"  onMouseout=\"MOnB('25');\" >";

	$Fidn01img = "<INPUT TYPE=\"text\" size=\"3\" VALUE =\"--\"  NAME=\"b01\"   onClick=\"SetBingoNum('01');\"  onMouseover=\"MOverB('01');\"  onMouseout=\"MOnB('01');\" >\n";
	$Fidn02img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b02\"  onClick=\"SetBingoNum('02');\"  onMouseover=\"MOverB('02');\"  onMouseout=\"MOnB('02');\"  >\n";
	$Fidn03img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b03\"  onClick=\"SetBingoNum('03');\"  onMouseover=\"MOverB('03');\"  onMouseout=\"MOnB('03');\" >\n";
	$Fidn04img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b04\"  onClick=\"SetBingoNum('04');\"  onMouseover=\"MOverB('04');\"  onMouseout=\"MOnB('04');\" >\n";
	$Fidn05img =  "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b05\" onClick=\"SetBingoNum('05');\"  onMouseover=\"MOverB('05');\"  onMouseout=\"MOnB('05');\" >\n";
	$Fidn06img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b06\"  onClick=\"SetBingoNum('06');\"  onMouseover=\"MOverB('06');\"  onMouseout=\"MOnB('06');\" >\n";
	$Fidn07img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b07\"  onClick=\"SetBingoNum('07');\"  onMouseover=\"MOverB('07');\"  onMouseout=\"MOnB('07');\" >\n";
	$Fidn08img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b08\"  onClick=\"SetBingoNum('08');\"  onMouseover=\"MOverB('08');\"  onMouseout=\"MOnB('08');\" >\n";
	$Fidn09img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b09\"  onClick=\"SetBingoNum('09');\"  onMouseover=\"MOverB('09');\"  onMouseout=\"MOnB('09');\" >\n";
	$Fidn10img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b10\"  onClick=\"SetBingoNum('10');\"  onMouseover=\"MOverB('10');\"  onMouseout=\"MOnB('10');\" >\n";
	$Fidn11img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b11\"  onClick=\"SetBingoNum('11');\"  onMouseover=\"MOverB('11');\"  onMouseout=\"MOnB('11');\" >\n";
	$Fidn12img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b12\"  onClick=\"SetBingoNum('12');\"  onMouseover=\"MOverB('12');\"  onMouseout=\"MOnB('12');\" >\n";
	$Fidn13img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b13\"  onClick=\"SetBingoNum('13');\"  onMouseover=\"MOverB('13');\"  onMouseout=\"MOnB('13');\" >\n";
	$Fidn14img =  "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b14\" onClick=\"SetBingoNum('14');\"  onMouseover=\"MOverB('14');\"  onMouseout=\"MOnB('14');\" >\n";
	$Fidn15img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b15\"  onClick=\"SetBingoNum('15');\"  onMouseover=\"MOverB('15');\"  onMouseout=\"MOnB('15');\" >\n";
	$Fidn16img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b16\"  onClick=\"SetBingoNum('16');\"  onMouseover=\"MOverB('16');\"  onMouseout=\"MOnB('16');\" >\n";
	$Fidn17img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b17\"  onClick=\"SetBingoNum('17');\"  onMouseover=\"MOverB('17');\"  onMouseout=\"MOnB('17');\" >\n";
	$Fidn18img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b18\"  onClick=\"SetBingoNum('18');\"  onMouseover=\"MOverB('18');\"  onMouseout=\"MOnB('18');\" >\n";
	$Fidn19img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b19\"  onClick=\"SetBingoNum('19');\"  onMouseover=\"MOverB('19');\"  onMouseout=\"MOnB('19');\" >\n";
	$Fidn20img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b20\"  onClick=\"SetBingoNum('20');\"  onMouseover=\"MOverB('20');\"  onMouseout=\"MOnB('20');\" >\n";
	$Fidn21img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b21\"  onClick=\"SetBingoNum('21');\"  onMouseover=\"MOverB('21');\"  onMouseout=\"MOnB('21');\" >\n";
	$Fidn22img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b22\"  onClick=\"SetBingoNum('22');\"  onMouseover=\"MOverB('22');\"  onMouseout=\"MOnB('22');\" >\n";
	$Fidn23img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b23\"  onClick=\"SetBingoNum('23');\"  onMouseover=\"MOverB('23');\"  onMouseout=\"MOnB('23');\"  >\n";
	$Fidn24img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b24\"  onClick=\"SetBingoNum('24');\"  onMouseover=\"MOverB('24');\"  onMouseout=\"MOnB('24');\" >\n";
	$Fidn25img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b25\"  onClick=\"SetBingoNum('25');\"  onMouseover=\"MOverB('25');\"  onMouseout=\"MOnB('25');\" >\n";


	print "          <td><br>\n";
	print "$Keibanam 参加手続きはこちらです！ \n";
	print "<input type=text  size=100 value=\"01 の番号を設定してください。\" name=bxx  \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#3333FF;border:0 solid #3300FF;\"\n";
	print " ><br>\n";
	if ($Trktim >= '21:00:00' and $Trktim <= '21:59:59' ){
		print "<br><font size=\"3\" color=#0000FF><b>今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを設定、または取り消しすることができません。<br>ビンゴカードを設定できる時間帯 22:00～（翌日）20:59 で設定、または取り消ししてください。</b></font><br><br>\n";
	}
	print "            <table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "              <tr>\n";
	print "                <td  width=\"150\">\n";

		print "                  <table width=\"135\" height=\"135\" border=\"1\" cellpadding=\"0\" cellspacing=\"0\">\n";
		print "                    <tr>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn01img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn02img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn03img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn04img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn05img</td>\n";
		print "                    </tr>\n";
		print "                    <tr>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn06img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn07img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn08img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn09img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn10img</td>\n";
		print "                    </tr>\n";
		print "                    <tr>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn11img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn12img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn13img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn14img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn15img</td>\n";
		print "                    </tr>\n";
		print "                    <tr>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn16img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn17img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn18img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn19img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn20img</td>\n";
		print "                    </tr>\n";
		print "                    <tr>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn21img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn22img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn23img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn24img</td>\n";
		print "                      <td width=\"27\" height=\"27\">$Fidn25img</td>\n";
		print "                    </tr>\n";
		print "                  </table>\n";

		print "                </td>\n";

	print "                <td  align=\"left\" valign=\"top\">\n";


	print "<strong><font color=\"#000000\" size=\"3\">あなたのかけるＧＰ：</font></strong><br> \n";
	print "<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\" size=\"8\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	#print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "<b>GPかける</b><br>\n";
	print "<input type=button  value=\"参加する\" name=bsubmit onClick=\"SetBingoNums()\" \n";
	#print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "<br>\n";
	print "取り消して、再度応募する場合も、「参加する」ボタンを押してください。<br>\n";
	print "<br>\n";
	print "<input type=button  value=\"取り消す\" name=csubmit onClick=doIt('',''); \n";
	#print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "<br>\n";
	print "<input type=button  value=\"運に任せる\" name=bsubmit onClick=\"SetBingoNumsDef()\" \n";
	#print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "<br>\n";
	print "<input type=\"reset\" name=\"reset\" value=\"リセット\" onClick=\"SetBingoNumsCls()\" \n";
	#print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "<br>\n";
	print "※「運に任せる」を押すと<br>勝手に番号配置します。<br>\n";

	print " </td>\n";
	print " <td>\n";


##今回の抽選番号をお知らせする機能
	if ($Coinhatudo eq 4){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}
	if ($Coinhatudo eq 5){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}
	if ($Coinhatudo eq 6){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}
	if ($Coinhatudo eq 7){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}
	if ($Coinhatudo eq 12){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF8┃┃$TyusenF9┃┃$TyusenF10┃┃$TyusenF11┃┃$TyusenF12┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}

	if ($Coinhatudo eq 15){
		print "$Ksanmsg<br>\n";
		print "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "  ┃$TyusenF8┃┃$TyusenF9┃┃$TyusenF10┃┃$TyusenF11┃┃$TyusenF12┃┃$TyusenF13┃┃$TyusenF14┃<br>\n";
		print "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "  ┏━┓<br>\n";
		print "  ┃$TyusenF15┃<br>\n";
		print "  ┗━┛<br>\n";
		print "              </font>\n";
		##print "$TyusenF1 <br>\n";
		print "<br>\n";

	}


	print "ビンゴカードは、左記の５×５のマス目です。<br>左記の<font color=#FF0000>マスをマウスでクリック</font>して、01～25までの番号をあなたが設定してください。<br>\n";
	print "設定が完了したら、「参加する」ボタンを押してくださいね。<br>\n";
	print "<br>\n";
	print "<font size=\"3\"><b>左記で 01～25 の番号を設定すると、01～25 までの25個の数字が自動抽選されて、オープンされていきます。番号抽選の回数は１５回です。</b></font><br>\n";
	#print "<font size=\"3\"><b>抽選メールは、４回目、８回目、１２回目の合計３回配信されます。</b></font><br>\n";
	print "<font size=\"3\"><b>番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。</b></font><br>\n";
	#print "<font size=\"3\"><b>22:00～13:00 までがビンゴカードを参加手続き、または取り消しできる時間帯です。</b></font><br>\n";
	print "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br>\n";

	print " </td>\n";

	print "              </tr>\n";
	print "            </table></td>\n";


	print "</FORM>\n";


	print "        </tr>\n";
	print "      </table>\n";
	print "      <br>\n";
	print "      <br>\n";

	print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
	#print "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
	print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
	##print "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
	print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード設定締切まで変更することも出来ます。</b></font><br>\n";
	print "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、「取り消す」ボタンを押してくださいね。</b></font><br>\n";


	print "<font size=\"2\"  color=#0000FF ><b>１ビンゴカード あたり、 $GpMax ＧＰまでが上限です。</b></font><br>\n";


	print "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $Gp ＧＰまで </font> かけることが出来ます。</b></font><br>\n";
	#print "ビンゴカードを参加手続きします。\n";



##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();



}
1;

