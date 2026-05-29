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
sub DSP_BINGOROOM2 {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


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

	}


	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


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
	print "		c = a + 1;\n";
	print "		b = 100 + c;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "	if (a < 25){\n";
	print "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	print "	}else{\n";
	print "		document.Form1.bxx.value = \"設定が完了しました。「参加する」ボタンを押してください。\";\n";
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
	print "		c = a + 1;\n";
	print "		b = 100 + c;\n";
	print "		theSTRB = new String(b);\n";
	print "		b = theSTRB.substr(1,2);\n";
	print "	if (a < 25){\n";
	print "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	print "	}else{\n";
	print "		document.Form1.bxx.value = \"設定が完了しました。「参加する」ボタンを押してください。\";\n";
	print "	}\n";
	print " }\n";
	print "document.Form1.BAXX.value=a;\n";
	print "}\n";



	print "//-->\n";
	print "</SCRIPT>\n";

	print "\n";
	print "\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	#print "<center><img border=0 src=$PCIMAGFILE/bingo.gif><br></center> \n";
        #print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	#print "</center> \n";


	#print "<img border=0 src=$PCIMAGFILE/bingo.gif><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font><br>\n";
	print "<br><font size=3 ><font color=#00CC00><b>$THname</b></font>様</font><br>\n";



	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#00CC00 align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td >\n";


#	print "<center>\n";

	$Keibanam = "第 $ZENKAIBingoID 回メールでビンゴ。 （現在抽選中です）";


	print "<table width=600 border=1  bgcolor=#FFFFFF bordercolor=#00CC00>\n";
	print "<tr>\n";
	print " <td bgcolor=#00CC00  >\n";
	print "  <font size=\"3\" color=#FFFFFF><b> $Keibanam </b></font>\n";
	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "<table width=600 >\n";
	print "<tr>\n";
	print " <td width=300  >\n";

	$PistrBINGOID = $ZENKAIBingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3430_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>現在抽選中のメールでビンゴのビンゴカードは参加手続きしませんでした。</b></font><br>\n";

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
		#print "<font size=\"3\"><b>メールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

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

		$Fidhxopen01='&nbsp;&nbsp;';
		$Fidhxopen02='&nbsp;&nbsp;';
		$Fidhxopen03='&nbsp;&nbsp;';
		$Fidhxopen04='&nbsp;&nbsp;';
		$Fidhxopen05='&nbsp;&nbsp;';
		$Fidhxopen06='&nbsp;&nbsp;';
		$Fidhxopen07='&nbsp;&nbsp;';
		$Fidhxopen08='&nbsp;&nbsp;';
		$Fidhxopen09='&nbsp;&nbsp;';
		$Fidhxopen10='&nbsp;&nbsp;';
		$Fidhxopen11='&nbsp;&nbsp;';
		$Fidhxopen12='&nbsp;&nbsp;';
		$Fidhxopen13='&nbsp;&nbsp;';
		$Fidhxopen14='&nbsp;&nbsp;';
		$Fidhxopen15='&nbsp;&nbsp;';
		$Fidhxopen16='&nbsp;&nbsp;';
		$Fidhxopen17='&nbsp;&nbsp;';
		$Fidhxopen18='&nbsp;&nbsp;';
		$Fidhxopen19='&nbsp;&nbsp;';
		$Fidhxopen20='&nbsp;&nbsp;';
		$Fidhxopen21='&nbsp;&nbsp;';
		$Fidhxopen22='&nbsp;&nbsp;';
		$Fidhxopen23='&nbsp;&nbsp;';
		$Fidhxopen24='&nbsp;&nbsp;';
		$Fidhxopen25='&nbsp;&nbsp;';


		$Fidhxlc01='&nbsp;&nbsp;';
		$Fidhxlc02='&nbsp;&nbsp;';
		$Fidhxlc03='&nbsp;&nbsp;';
		$Fidhxlc04='&nbsp;&nbsp;';
		$Fidhxlc05='&nbsp;&nbsp;';
		$Fidhxlc06='&nbsp;&nbsp;';
		$Fidhxlc07='&nbsp;&nbsp;';
		$Fidhxlc08='&nbsp;&nbsp;';
		$Fidhxlc09='&nbsp;&nbsp;';
		$Fidhxlc10='&nbsp;&nbsp;';
		$Fidhxlc11='&nbsp;&nbsp;';
		$Fidhxlc12='&nbsp;&nbsp;';
		$Fidhxlc13='&nbsp;&nbsp;';
		$Fidhxlc14='&nbsp;&nbsp;';
		$Fidhxlc15='&nbsp;&nbsp;';
		$Fidhxlc16='&nbsp;&nbsp;';
		$Fidhxlc17='&nbsp;&nbsp;';
		$Fidhxlc18='&nbsp;&nbsp;';
		$Fidhxlc19='&nbsp;&nbsp;';
		$Fidhxlc20='&nbsp;&nbsp;';
		$Fidhxlc21='&nbsp;&nbsp;';
		$Fidhxlc22='&nbsp;&nbsp;';
		$Fidhxlc23='&nbsp;&nbsp;';
		$Fidhxlc24='&nbsp;&nbsp;';
		$Fidhxlc25='&nbsp;&nbsp;';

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

		while($ref = $sth->fetchrow_hashref()) {

		       	$FID = $ref->{'FID'};
		       	$Fidn = $ref->{'FIDN'};
		       	$Fidh = $ref->{'FIDH'};
		       	##$Fidkitaigp = $ref->{'FIDKITAIGP'};

			#２桁に調整する
			$Fidn = substr($Fidn+100,1,2);


			if ($Fidh eq 0){
			#クローズ
				$Fidnx='&nbsp;&nbsp;'; 
				$Fidnopenx='&nbsp;&nbsp;'; 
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


		print  "★現在抽選中のあなたのビンゴカード設定状況<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidn01┃┃$Fidn02┃┃$Fidn03┃┃$Fidn04┃┃$Fidn05┃<br>\n";
		print "    ┗$Fidnxopen01┛┗$Fidnxopen02┛┗$Fidnxopen03┛┗$Fidnxopen04┛┗$Fidnxopen05┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidn06┃┃$Fidn07┃┃$Fidn08┃┃$Fidn09┃┃$Fidn10┃<br>\n";
		print "    ┗$Fidnxopen06┛┗$Fidnxopen07┛┗$Fidnxopen08┛┗$Fidnxopen09┛┗$Fidnxopen10┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidn11┃┃$Fidn12┃┃$Fidn13┃┃$Fidn14┃┃$Fidn15┃<br>\n";
		print "    ┗$Fidnxopen11┛┗$Fidnxopen12┛┗$Fidnxopen13┛┗$Fidnxopen14┛┗$Fidnxopen15┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidn16┃┃$Fidn17┃┃$Fidn18┃┃$Fidn19┃┃$Fidn20┃<br>\n";
		print "    ┗$Fidnxopen16┛┗$Fidnxopen17┛┗$Fidnxopen18┛┗$Fidnxopen19┛┗$Fidnxopen20┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidn21┃┃$Fidn22┃┃$Fidn23┃┃$Fidn24┃┃$Fidn25┃<br>\n";
		print "    ┗$Fidnxopen21┛┗$Fidnxopen22┛┗$Fidnxopen23┛┗$Fidnxopen24┛┗$Fidnxopen25┛<br>\n";
		print "              </font>\n";


	}

	print " </td>\n";
	#print "</tr>\n";
	#print "<tr>\n";
	print " <td  width=300 >\n";

		$Fidhxopen01='&nbsp;&nbsp;';
		$Fidhxopen02='&nbsp;&nbsp;';
		$Fidhxopen03='&nbsp;&nbsp;';
		$Fidhxopen04='&nbsp;&nbsp;';
		$Fidhxopen05='&nbsp;&nbsp;';
		$Fidhxopen06='&nbsp;&nbsp;';
		$Fidhxopen07='&nbsp;&nbsp;';
		$Fidhxopen08='&nbsp;&nbsp;';
		$Fidhxopen09='&nbsp;&nbsp;';
		$Fidhxopen10='&nbsp;&nbsp;';
		$Fidhxopen11='&nbsp;&nbsp;';
		$Fidhxopen12='&nbsp;&nbsp;';
		$Fidhxopen13='&nbsp;&nbsp;';
		$Fidhxopen14='&nbsp;&nbsp;';
		$Fidhxopen15='&nbsp;&nbsp;';
		$Fidhxopen16='&nbsp;&nbsp;';
		$Fidhxopen17='&nbsp;&nbsp;';
		$Fidhxopen18='&nbsp;&nbsp;';
		$Fidhxopen19='&nbsp;&nbsp;';
		$Fidhxopen20='&nbsp;&nbsp;';
		$Fidhxopen21='&nbsp;&nbsp;';
		$Fidhxopen22='&nbsp;&nbsp;';
		$Fidhxopen23='&nbsp;&nbsp;';
		$Fidhxopen24='&nbsp;&nbsp;';
		$Fidhxopen25='&nbsp;&nbsp;';


		$Fidhxlc01='&nbsp;&nbsp;';
		$Fidhxlc02='&nbsp;&nbsp;';
		$Fidhxlc03='&nbsp;&nbsp;';
		$Fidhxlc04='&nbsp;&nbsp;';
		$Fidhxlc05='&nbsp;&nbsp;';
		$Fidhxlc06='&nbsp;&nbsp;';
		$Fidhxlc07='&nbsp;&nbsp;';
		$Fidhxlc08='&nbsp;&nbsp;';
		$Fidhxlc09='&nbsp;&nbsp;';
		$Fidhxlc10='&nbsp;&nbsp;';
		$Fidhxlc11='&nbsp;&nbsp;';
		$Fidhxlc12='&nbsp;&nbsp;';
		$Fidhxlc13='&nbsp;&nbsp;';
		$Fidhxlc14='&nbsp;&nbsp;';
		$Fidhxlc15='&nbsp;&nbsp;';
		$Fidhxlc16='&nbsp;&nbsp;';
		$Fidhxlc17='&nbsp;&nbsp;';
		$Fidhxlc18='&nbsp;&nbsp;';
		$Fidhxlc19='&nbsp;&nbsp;';
		$Fidhxlc20='&nbsp;&nbsp;';
		$Fidhxlc21='&nbsp;&nbsp;';
		$Fidhxlc22='&nbsp;&nbsp;';
		$Fidhxlc23='&nbsp;&nbsp;';
		$Fidhxlc24='&nbsp;&nbsp;';
		$Fidhxlc25='&nbsp;&nbsp;';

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
		if ($ZENKAILcline1 eq 1 or $ZENKAILcline2 eq 1){
		#ビンゴ！
			$Bingonolc01=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 2 or $ZENKAILcline2 eq 2){
		#ビンゴ！
			$Bingonolc02=1;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 3 or $ZENKAILcline2 eq 3){
		#ビンゴ！
			$Bingonolc03=1;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 4 or $ZENKAILcline2 eq 4){
		#ビンゴ！
			$Bingonolc04=1;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 5 or $ZENKAILcline2 eq 5){
		#ビンゴ！
			$Bingonolc05=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 6 or $ZENKAILcline2 eq 6){
		#ビンゴ！
			$Bingonolc06=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc21=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 7 or $ZENKAILcline2 eq 7){
		#ビンゴ！
			$Bingonolc07=1;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 8 or $ZENKAILcline2 eq 8){
		#ビンゴ！
			$Bingonolc08=1;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 9 or $ZENKAILcline2 eq 9){
		#ビンゴ！
			$Bingonolc09=1;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 10 or $ZENKAILcline2 eq 10){
		#ビンゴ！
			$Bingonolc10=1;
			$Fidhxlc05=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 11 or $ZENKAILcline2 eq 11){
		#ビンゴ！
			$Bingonolc11=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($ZENKAILcline1 eq 12 or $ZENKAILcline2 eq 12){
		#ビンゴ！
			$Bingonolc12=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}

		print "<br>\n";
		print "★ラッキービンゴライン ■並びはラインを示します<br>\n";
		print "下記のラインで並んだ場合は、さらに配当が倍になります！<br>\n";

		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		#print "              <tt>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc01┃┃$Fidhxlc02┃┃$Fidhxlc03┃┃$Fidhxlc04┃┃$Fidhxlc05┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc06┃┃$Fidhxlc07┃┃$Fidhxlc08┃┃$Fidhxlc09┃┃$Fidhxlc10┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc11┃┃$Fidhxlc12┃┃$Fidhxlc13┃┃$Fidhxlc14┃┃$Fidhxlc15┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc16┃┃$Fidhxlc17┃┃$Fidhxlc18┃┃$Fidhxlc19┃┃$Fidhxlc20┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc21┃┃$Fidhxlc22┃┃$Fidhxlc23┃┃$Fidhxlc24┃┃$Fidhxlc25┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		#print "              </tt>\n";


	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";

	$Keibanam = "第 $BingoID 回メールでビンゴ。 $now";

	print "<table width=600 border=1  bgcolor=#FFFFFF bordercolor=#00CC00>\n";
	print "<tr>\n";
	print " <td bgcolor=#00CC00  >\n";
	print "  <font size=\"3\" color=#FFFFFF><b> $Keibanam </b></font>\n";
	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";



	#if ($Trktim <= '22:00:00' and $Trktim >= '20:59:59' ){
	if ($Trktim >= '21:00:00' and $Trktim <= '21:59:59' ){
		print "<br><font size=\"3\" color=#0000FF><b>今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br>ビンゴカードを参加手続きできる時間帯 22:00～（翌日）20:59 で参加手続き、または取り消ししてください。</b></font><br><br>\n";
	}

	print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、ＢＰを獲得できます。</b></font><br>\n";
	print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみで参加することが出来ます。</b></font><br>\n";
	print "<font size=\"2\"><b>ビンゴカードは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
	print "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、「取り消す」ボタンを押してくださいね。</b></font><br>\n";

	print "ビンゴカードを設定します。\n";
	print "<br>\n";
	print "１ラインビンゴの場合は、    １００万 ＢＰをゲットできます。<br>\n";
	print "２ラインビンゴの場合は、    ５００万 ＢＰをゲットできます。<br>\n";
	print "３ラインビンゴの場合は、  ３０００万 ＢＰをゲットできます。<br>\n";
	print "４ラインビンゴの場合は、１００００万 ＢＰをゲットできます。<br>\n";
	print "<br>\n";
	print "さらにラッキービンゴラインでそろえた場合は、ＢＰがアップします。（さらに ×５～）<br>\n";
	print "ラッキービンゴラインでアップすることで、最大で１０００００万　ＢＰまで引きあがります<br>\n";
	print "<br>\n";
	print "ビンゴカードは、下記の５×５のマス目です。下記のボタンをマウスでクリックして、01～25までの番号をあなたが設定してください。<br>\n";
	print "設定が完了したら、「参加する」ボタンを押してくださいね。<br>\n";
	print "<br>\n";
	print "<font size=\"3\"><b>下記で 01～25 の番号を設定すると、01～25 までの25個の数字が自動抽選されて、<br>オープンされていきます。番号抽選の回数は１５回です。</b></font><br>\n";
	print "<font size=\"3\"><b>番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。</b></font><br>\n";
	print "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br>\n";
	print "<br>\n";

	print "スケジュールは、<br>\n";
	print "参加できる時間帯 22:00～（翌日）20:59<br>抽選 11:00 → 14:00 → 21:00<br>\n";
	print "<br>\n";


	print "<table width=600 >\n";
	print "<tr>\n";
	print " <td width=300  >\n";


	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_3430_BINGOIDMEMBID();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>メールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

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
		#print "<font size=\"3\"><b>メールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
		#print "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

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


		print  "★あなたのビンゴカード設定状況<br>\n";
		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		print  "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print  "    ┃$Fidn01┃┃$Fidn02┃┃$Fidn03┃┃$Fidn04┃┃$Fidn05┃<br>\n";
		print  "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print  "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print  "    ┃$Fidn06┃┃$Fidn07┃┃$Fidn08┃┃$Fidn09┃┃$Fidn10┃<br>\n";
		print  "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print  "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print  "    ┃$Fidn11┃┃$Fidn12┃┃$Fidn13┃┃$Fidn14┃┃$Fidn15┃<br>\n";
		print  "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print  "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print  "    ┃$Fidn16┃┃$Fidn17┃┃$Fidn18┃┃$Fidn19┃┃$Fidn20┃<br>\n";
		print  "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print  "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print  "    ┃$Fidn21┃┃$Fidn22┃┃$Fidn23┃┃$Fidn24┃┃$Fidn25┃<br>\n";
		print  "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";


	}

	print " </td>\n";
	#print "</tr>\n";
	#print "<tr>\n";
	print " <td  width=300 >\n";

		$Fidhxopen01='&nbsp;&nbsp;';
		$Fidhxopen02='&nbsp;&nbsp;';
		$Fidhxopen03='&nbsp;&nbsp;';
		$Fidhxopen04='&nbsp;&nbsp;';
		$Fidhxopen05='&nbsp;&nbsp;';
		$Fidhxopen06='&nbsp;&nbsp;';
		$Fidhxopen07='&nbsp;&nbsp;';
		$Fidhxopen08='&nbsp;&nbsp;';
		$Fidhxopen09='&nbsp;&nbsp;';
		$Fidhxopen10='&nbsp;&nbsp;';
		$Fidhxopen11='&nbsp;&nbsp;';
		$Fidhxopen12='&nbsp;&nbsp;';
		$Fidhxopen13='&nbsp;&nbsp;';
		$Fidhxopen14='&nbsp;&nbsp;';
		$Fidhxopen15='&nbsp;&nbsp;';
		$Fidhxopen16='&nbsp;&nbsp;';
		$Fidhxopen17='&nbsp;&nbsp;';
		$Fidhxopen18='&nbsp;&nbsp;';
		$Fidhxopen19='&nbsp;&nbsp;';
		$Fidhxopen20='&nbsp;&nbsp;';
		$Fidhxopen21='&nbsp;&nbsp;';
		$Fidhxopen22='&nbsp;&nbsp;';
		$Fidhxopen23='&nbsp;&nbsp;';
		$Fidhxopen24='&nbsp;&nbsp;';
		$Fidhxopen25='&nbsp;&nbsp;';


		$Fidhxlc01='&nbsp;&nbsp;';
		$Fidhxlc02='&nbsp;&nbsp;';
		$Fidhxlc03='&nbsp;&nbsp;';
		$Fidhxlc04='&nbsp;&nbsp;';
		$Fidhxlc05='&nbsp;&nbsp;';
		$Fidhxlc06='&nbsp;&nbsp;';
		$Fidhxlc07='&nbsp;&nbsp;';
		$Fidhxlc08='&nbsp;&nbsp;';
		$Fidhxlc09='&nbsp;&nbsp;';
		$Fidhxlc10='&nbsp;&nbsp;';
		$Fidhxlc11='&nbsp;&nbsp;';
		$Fidhxlc12='&nbsp;&nbsp;';
		$Fidhxlc13='&nbsp;&nbsp;';
		$Fidhxlc14='&nbsp;&nbsp;';
		$Fidhxlc15='&nbsp;&nbsp;';
		$Fidhxlc16='&nbsp;&nbsp;';
		$Fidhxlc17='&nbsp;&nbsp;';
		$Fidhxlc18='&nbsp;&nbsp;';
		$Fidhxlc19='&nbsp;&nbsp;';
		$Fidhxlc20='&nbsp;&nbsp;';
		$Fidhxlc21='&nbsp;&nbsp;';
		$Fidhxlc22='&nbsp;&nbsp;';
		$Fidhxlc23='&nbsp;&nbsp;';
		$Fidhxlc24='&nbsp;&nbsp;';
		$Fidhxlc25='&nbsp;&nbsp;';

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
		if ($Lcline1 eq 1 or $Lcline2 eq 1){
		#ビンゴ！
			$Bingonolc01=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}
		if ($Lcline1 eq 2 or $Lcline2 eq 2){
		#ビンゴ！
			$Bingonolc02=1;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
		}
		if ($Lcline1 eq 3 or $Lcline2 eq 3){
		#ビンゴ！
			$Bingonolc03=1;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
		}
		if ($Lcline1 eq 4 or $Lcline2 eq 4){
		#ビンゴ！
			$Bingonolc04=1;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
		}
		if ($Lcline1 eq 5 or $Lcline2 eq 5){
		#ビンゴ！
			$Bingonolc05=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 6 or $Lcline2 eq 6){
		#ビンゴ！
			$Bingonolc06=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc06=$Bingolinenam;
			$Fidhxlc11=$Bingolinenam;
			$Fidhxlc16=$Bingolinenam;
			$Fidhxlc21=$Bingolinenam;
		}
		if ($Lcline1 eq 7 or $Lcline2 eq 7){
		#ビンゴ！
			$Bingonolc07=1;
			$Fidhxlc02=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc12=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc22=$Bingolinenam;
		}
		if ($Lcline1 eq 8 or $Lcline2 eq 8){
		#ビンゴ！
			$Bingonolc08=1;
			$Fidhxlc03=$Bingolinenam;
			$Fidhxlc08=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc18=$Bingolinenam;
			$Fidhxlc23=$Bingolinenam;
		}
		if ($Lcline1 eq 9 or $Lcline2 eq 9){
		#ビンゴ！
			$Bingonolc09=1;
			$Fidhxlc04=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc14=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc24=$Bingolinenam;
		}
		if ($Lcline1 eq 10 or $Lcline2 eq 10){
		#ビンゴ！
			$Bingonolc10=1;
			$Fidhxlc05=$Bingolinenam;
			$Fidhxlc10=$Bingolinenam;
			$Fidhxlc15=$Bingolinenam;
			$Fidhxlc20=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 11 or $Lcline2 eq 11){
		#ビンゴ！
			$Bingonolc11=1;
			$Fidhxlc01=$Bingolinenam;
			$Fidhxlc07=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc19=$Bingolinenam;
			$Fidhxlc25=$Bingolinenam;
		}
		if ($Lcline1 eq 12 or $Lcline2 eq 12){
		#ビンゴ！
			$Bingonolc12=1;
			$Fidhxlc21=$Bingolinenam;
			$Fidhxlc17=$Bingolinenam;
			$Fidhxlc13=$Bingolinenam;
			$Fidhxlc09=$Bingolinenam;
			$Fidhxlc05=$Bingolinenam;
		}

		print "<br>\n";
		print "★ラッキービンゴライン ■並びはラインを示します<br>\n";
		print "下記のラインで並んだ場合は、さらに配当が倍になります！<br>\n";

		print "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		#print "              <tt>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc01┃┃$Fidhxlc02┃┃$Fidhxlc03┃┃$Fidhxlc04┃┃$Fidhxlc05┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc06┃┃$Fidhxlc07┃┃$Fidhxlc08┃┃$Fidhxlc09┃┃$Fidhxlc10┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc11┃┃$Fidhxlc12┃┃$Fidhxlc13┃┃$Fidhxlc14┃┃$Fidhxlc15┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc16┃┃$Fidhxlc17┃┃$Fidhxlc18┃┃$Fidhxlc19┃┃$Fidhxlc20┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "    ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
		print "    ┃$Fidhxlc21┃┃$Fidhxlc22┃┃$Fidhxlc23┃┃$Fidhxlc24┃┃$Fidhxlc25┃<br>\n";
		print "    ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
		print "              </font>\n";
		#print "              </tt>\n";

	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";

#	print "<center>\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form1>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_BINGO\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"BAXX\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "ビンゴカードは、下記の５×５のマス目です。<br>下記の <font color=\"#FF0000\"><b>四角の -- をマウスでクリックして</b></font>、01～25までの番号をあなたが設定してください。<br>\n";
	print "設定が完了したら、「参加する」ボタンを押してくださいね。<br>\n";
	print "<br>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b01 onClick=\"SetBingoNum('01');\" >\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b02 onClick=\"SetBingoNum('02')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b03 onClick=\"SetBingoNum('03')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b04 onClick=\"SetBingoNum('04')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b05 onClick=\"SetBingoNum('05')\";><br>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b06 onClick=\"SetBingoNum('06')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b07 onClick=\"SetBingoNum('07')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b08 onClick=\"SetBingoNum('08')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b09 onClick=\"SetBingoNum('09')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b10 onClick=\"SetBingoNum('10')\";><br>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b11 onClick=\"SetBingoNum('11')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b12 onClick=\"SetBingoNum('12')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b13 onClick=\"SetBingoNum('13')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b14 onClick=\"SetBingoNum('14')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b15 onClick=\"SetBingoNum('15')\";><br>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b16 onClick=\"SetBingoNum('16')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b17 onClick=\"SetBingoNum('17')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b18 onClick=\"SetBingoNum('18')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b19 onClick=\"SetBingoNum('19')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b20 onClick=\"SetBingoNum('20')\";><br>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b21 onClick=\"SetBingoNum('21')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b22 onClick=\"SetBingoNum('22')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b23 onClick=\"SetBingoNum('23')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b24 onClick=\"SetBingoNum('24')\";>\n";
	#print "<input type=button width=10 height=10 value=\"--\" name=b25 onClick=\"SetBingoNum('25')\";><br>\n";
	#print "<br>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b01 onClick=\"SetBingoNum('01');\" >\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b02 onClick=\"SetBingoNum('02')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b03 onClick=\"SetBingoNum('03')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b04 onClick=\"SetBingoNum('04')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b05 onClick=\"SetBingoNum('05')\";><br>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b06 onClick=\"SetBingoNum('06')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b07 onClick=\"SetBingoNum('07')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b08 onClick=\"SetBingoNum('08')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b09 onClick=\"SetBingoNum('09')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b10 onClick=\"SetBingoNum('10')\";><br>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b11 onClick=\"SetBingoNum('11')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b12 onClick=\"SetBingoNum('12')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b13 onClick=\"SetBingoNum('13')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b14 onClick=\"SetBingoNum('14')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b15 onClick=\"SetBingoNum('15')\";><br>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b16 onClick=\"SetBingoNum('16')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b17 onClick=\"SetBingoNum('17')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b18 onClick=\"SetBingoNum('18')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b19 onClick=\"SetBingoNum('19')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b20 onClick=\"SetBingoNum('20')\";><br>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b21 onClick=\"SetBingoNum('21')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b22 onClick=\"SetBingoNum('22')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b23 onClick=\"SetBingoNum('23')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b24 onClick=\"SetBingoNum('24')\";>\n";
	print "<input type=text size=4 maxlength=2 value=\"--\" name=b25 onClick=\"SetBingoNum('25')\";><br>\n";
	print "<br>\n";
	print "<input type=text  size=100 value=\"01 の番号を設定してください。\" name=bxx  \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#3333FF;border:0 solid #3300FF;\"\n";
	print " ><br>\n";
#	print "<br>\n";
#	print "あなたのかけるＧＰ<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\"> GPかける<br>\n";
#	print "<br>\n";

	print "<input type=hidden name=\"FIDKITAIGP\" value=\"100000\">\n";

	print "<input type=button  value=\"参加する\" name=bsubmit onClick=\"SetBingoNums()\"; ><br>\n";
	print "取り消して、再度応募する場合も、「参加する」ボタンを押してください。<br>\n";
	print "<br>\n";
	print "<input type=button  value=\"取り消す\" name=csubmit onClick=doIt('','');><br>\n";
#	print "<br><font size=\"3\" color=#0000FF><b>アップグレード中です。しばらくお待ちください。</b></font><br><br>\n";


	print "<br>\n";
	print "<br>\n";
	print "<input type=button  value=\"運に任せて 勝手に番号配置 する\" name=bsubmit onClick=\"SetBingoNumsDef()\"; ><br>\n";
	print "<input type=\"reset\" name=\"reset\" value=\"番号の配置をやり直す\">\n";
	print "※「運に任せて 勝手に番号配置 する」を押すと勝手に番号配置して参加します。<br>\n";


	print "</FORM>\n";

#	print "</center>\n";
	print "          </td>\n";
	print "        </tr>\n";

	print "       </table>\n";


#	print "</center>\n";
#	if ($Trktim >= '08:00:00' and $Trktim <= '19:59:59' ){
#		print "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回メールでビンゴは、昼の部のスケジュールで行われます。</b></font><br><br>\n";
#	}
#	if (($Trktim >= '20:00:00' and $Trktim <= '23:59:59') or ($Trktim >= '00:00:00' and $Trktim <= '07:59:59') ){
#		print "<br><font size=\"3\" color=#0000FF><b>第 $BingoID 回メールでビンゴは、夜の部のスケジュールで行われます。</b></font><br><br>\n";
#	}


	#print "<center>\n";
	print "                        このページは、このまま閉じてください。\n";
	print "<br>\n";
	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	#print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

