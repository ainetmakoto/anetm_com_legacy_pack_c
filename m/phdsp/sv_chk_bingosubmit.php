<?php
//sc=sv_chk_bingosubmit
//ログイン時のデータ

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3410.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3430.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3440.php");


$htmldatas = '';

$htmlbodylist='';
$tokenerr='';

/////////////



	if($Regkbn == $PCREGKBNID_01){
		if ($Fidkitaigp > 1){
			//1000 GP固定
			//$Fidkitaigp=1000;
			$Fidkitaigp=100000;
		}
	}else{
		if ($Fidkitaigp > 1){
			//$Fidkitaigp=100000;
			$Fidkitaigp=1000000;
		}
	}


	if ($Trktim >= '21:08:00' && $Trktim <= '21:59:59' ){
		//$InputErrMsg1 = "今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを参加手続き、または取り消しすることができません。<br>ビンゴカードを参加手続きできる時間帯 22:00～（翌日）20:59 で参加手続き、または取り消ししてください。";
		//DSP_INPUTERRMSG();
		//exit;

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"bingo time error","2000");
		exit;

	}

	//かけたＧＰの合計を計算する
//	if ( $Fidkitaigp =~ /[^0-9]/ ) {
	if ( IS_NUM($Fidkitaigp) ) {
	}else{
		//$InputErrMsg1 = "あなたのかけるＢＰを半角数字で入力してください。";
		//DSP_INPUTERRMSG();
		//exit;

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"bingo bp numeric error","2010");
		exit;

	}


	if ( $Fidkitaigp < 1 ) {
	//取り消します。
		//現在行われているビンゴのＩＤを取得します。
		SQL_CHK_ANM3410_BINGOIDDESC1($PiobjRDB_Database);
		if ($intRet == 0){
		//ビンゴは、行われていない

			//$InputErrMsg1 = "ビンゴは、行われていません。<br>";
			//DSP_INPUTERRMSG();

			require_once("./phdsp/sv_retxml.php");
			echo sv_retxml($htmlbodylist,$tokenerr,"bingo open error","2020");
			exit;


		}else{
		//ビンゴが行われていた。

			//レース結果の作成を行います。
			$ref = mysql_fetch_array($sth);
			//最大シーケンス番号を取得します。
		       	$BingoID = $ref['BINGOID'];
		       	$Hcnt = $ref['HCNT'];
		       	$Maxhcnt = $ref['MAXHCNT'];
		       	$Fidn = $ref['FIDN'];

		}

		//一旦自分がかけたＧＰを初期化します。
		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_DEL_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
		SQL_DEL_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);



//		print "Content-type: text/html\n\n";

////ヘッダ２を表示
//		require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
//		DSP_HEADF();




		$htmlbody .= "<font size=\"3\" color=#FF6600><b>●今回の七福神のメールでビンゴを取り消しました。</b></font><br>\n";


		//現在行われているレースのＩＤを取得します。
		SQL_CHK_ANM3410_BINGOIDDESC1($PiobjRDB_Database);
		if ($intRet == 0){
		//レースは、行われていない
			$htmlbody .= "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		}else{
		//レースが行われていた。


			$Keibanam = "第 $BingoID 回七福神のメールでビンゴ。 $now";

			$htmlbody .= "  <font size=\"3\" color=#FF6600><b> $Keibanam </b></font><br>\n";

//			print "<font size=\"2\"><b>縦、横、斜めのラインのビンゴをあてるゲームです。<br>見事、当たれば、「あなたのかけたＧＰ × ビンゴオッズ」ＧＰを獲得できます。</b></font><br>\n";
//			#print "<font size=\"2\"><b>さらに、トリプルビンゴで見事、当たれば、<br>トリプルビンゴ当選者の中から抽選で１名様に図書券１０００円分があたります。</b></font><br>\n";
//			print "<font size=\"2\"><b>１回のゲームで、１種類のビンゴカードのみＧＰをかけることが出来ます。</b></font><br>\n";
//			##print "<font size=\"2\"><b>ビンゴオッズは、変動しますのでご了承ください。（最低　×１）</b></font><br>\n";
//			print "<font size=\"2\"><b>かけたＧＰは、ビンゴカード販売締切まで変更することも出来ます。</b></font><br>\n";
			print "<font size=\"3\"  color=#0000FF ><b>取り消しました。あなたは、今回のビンゴに参加していません。</b></font><br>\n";

			$htmlbody .= "      <br>\n";



		}



		$htmlbody .= "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
		$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
		$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

		$htmlbody .= "<center>\n";
		$htmlbody .= "                        このページは、このまま閉じてください。\n";
//		print "<br>\n";
//		#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
		$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
		$htmlbody .= ">\n";
		$htmlbody .= "</center>\n";
		$htmlbody .= "	</FORM>\n";
		$htmlbody .= "<br>\n";

////フッタ２を表示
//		require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
//		DSP_FUTTAF();

echo $htmlbody;

		exit;

		//$InputErrMsg1 = "あなたのかけるＢＰを 0 以上で入力してください。";
		//DSP_INPUTERRMSG();
		//exit;
	}






	if ( $Fidkitaigp > 1000000 ) {
		//$InputErrMsg1 = "あなたのかけるＢＰを 1000000 以下で入力してください。";
		//DSP_INPUTERRMSG();
		//exit;

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"bingo bp over error","2030");
		exit;

	}


//	if ( $Fidkitaigp > $Gp ) {
//		$InputErrMsg1 = "あなたのかけるＢＰの合計が、 $Gp を超えています。<br>";
//		$InputErrMsg2 = "あなたのかけるＢＰの確認をしてください。";
//		DSP_INPUTERRMSG();
//	}



	//現在行われているビンゴのＩＤを取得します。
	SQL_CHK_ANM3410_BINGOIDDESC1($PiobjRDB_Database);
	if ($intRet == 0){
	//ビンゴは、行われていない

		//$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		//DSP_INPUTERRMSG();

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"bingo open error","2040");
		exit;

	}else{
	//ビンゴが行われていた。

		//レース結果の作成を行います。
		$ref = mysql_fetch_array($sth);
		//最大シーケンス番号を取得します。
	       	$BingoID = $ref['BINGOID'];
	       	$Hcnt = $ref['HCNT'];
	       	$Maxhcnt = $ref['MAXHCNT'];
	       	$Fidn = $ref['FIDN'];

	}




	//一旦自分がかけたＧＰを初期化します。
	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_DEL_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
	SQL_DEL_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);

	$Bingosu=0;
	$Lcline1=0;
	$Lcline2=0;
	$Bingo1=0;
	$Bingo2=0;
	$Bingo3=0;

//	SQL_INS_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);
	SQL_INS_ANM3430_UNIQKEY($PiobjRDB_Database);






	$r=100;
	while(1){
		$r++;

		if ($r > 125  ){
			break;
		}
		$no=substr($r,1,2);
		$Fidn=0;

		$Fidnstr = 'b'.$no;

		$Fidn = $$Fidnstr;

		$FID=$r-100;
		$Fidh=0;

		//かけたＧＰが、1以上の場合のみ追加します。
		if ( $FID > 0 ) {


			//追加します。
//			SQL_INS_ANM3440_BINGOIDFID($PiobjRDB_Database);
			SQL_INS_ANM3440_UNIQKEY($PiobjRDB_Database);

		}else{

			//一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
			SQL_DEL_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);

//			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
			//$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。$FID ,$no,$r ";
			//$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
//			DSP_INPUTERRMSG();

			require_once("./phdsp/sv_retxml.php");
			echo sv_retxml($htmlbodylist,$tokenerr,"bingo ini error","2050");
			exit;


		}

		if ( $Fidn < 1 || $Fidn > 25 ) {

//			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
//			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（01～25の範囲の必要があります。） ";
//			DSP_INPUTERRMSG();

			require_once("./phdsp/sv_retxml.php");
			echo sv_retxml($htmlbodylist,$tokenerr,"bingo set error","2060");
			exit;


		}

	}










	//ためしにオープンしてみて、番号が重複していないかを確認する
	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_ANM3440_BINGOIDMEMBIDFIDNCOUNT($PiobjRDB_Database);
	while($ref = mysql_fetch_array($sth)) {

	       	//$FID = $ref['FID'];
	       	$Fidn = $ref['FIDN'];
	       	$FidCount = $ref['C1'];

		//２桁に調整する
		$Fidn = substr($Fidn+100,1,2);


		if ( $FidCount < 1 ) {

			//一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
			SQL_DEL_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);

//			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
//			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
//			DSP_INPUTERRMSG();

			require_once("./phdsp/sv_retxml.php");
			echo sv_retxml($htmlbodylist,$tokenerr,"bingo time error","2070");
			exit;

		}

		if ( $FidCount > 1  ) {

			//一旦自分がかけたＧＰを初期化します。
			$PistrBINGOID = $BingoID;
			$PistrMEMBID = $MembID;
			SQL_DEL_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
			SQL_DEL_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);

//			$InputErrMsg1 = "あなたのかけるビンゴカードが、 正しく設定されていません。<br>";
//			$InputErrMsg2 = "あなたのかけるビンゴカードの確認をしてください。（番号が重複している可能\性があります） ";
//			DSP_INPUTERRMSG();

			require_once("./phdsp/sv_retxml.php");
			echo sv_retxml($htmlbodylist,$tokenerr,"bingo duplicate error","2080");
			exit;

		}
	}

	//実際に、ＧＰの増減を行うのは、レース結果の作成時のみ
	//ここでは、まだＧＰの増減をしてはならない。
	//ＧＰをプールするという概念。

/////////////



//	$htmlbody .= "<font size=\"3\" color=#FF6600><b>●今回の七福神のメールでビンゴで、あなたの設定は、次のとおりです。</b></font><br>\n";



	//現在行われているレースのＩＤを取得します。
	SQL_CHK_ANM3410_BINGOIDDESC1($PiobjRDB_Database);
	if ($intRet == 0){
	//レースは、行われていない
//		$htmlbody .= "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

		$htmlbodylist .= "<msg1>"."七福神のメールでビンゴは、行われていません。しばらくお待ちください。"."</msg1>";
		$htmlbodylist .= "<runcode>"."10"."</runcode>";

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"","");
		exit;

	}else{
	//レースが行われていた。


		$Keibanam = "第 $BingoID 回七福神のメールでビンゴ。 $now";

//		$htmlbody .= "  <font size=\"3\" color=#FF6600><b> $Keibanam </b></font><br>\n";

		$htmlbodylist .= "<msg1>".$Keibanam."</msg1>";
		$htmlbodylist .= "<runcode>"."20"."</runcode>";

		require_once("./phdsp/sv_retxml.php");
		echo sv_retxml($htmlbodylist,$tokenerr,"","");


		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_ANM3440_BINGOIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		//レースは、行われていない
//			$htmlbody .= "<font size=\"3\"><b>七福神のメールでビンゴは、行われていません。しばらくお待ちください。</b></font><br>\n";

			$htmlbodylist .= "<msg1>"."七福神のメールでビンゴは、行われていません。しばらくお待ちください。"."</msg1>";
			$htmlbodylist .= "<runcode>"."30"."</runcode>";

		}else{
		//レースが行われていた。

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

			while($ref = mysql_fetch_array($sth)) {

			       	$FID = $ref['FID'];
			       	$Fidn = $ref['FIDN'];
			       	$Fidh = $ref['FIDH'];
			       	////$Fidkitaigp = $ref['FIDKITAIGP'];

				//２桁に調整する
				$Fidn = substr($Fidn+100,1,2);



				if ($Fidh == 0){
				//クローズ
					$Fidnx=$Fidn*1; 
					$Fidnopenx=$Fset2; 
				}else{
				//オープン
					$Fidnx=200; 
					$Fidnopenx=$Fset4; 
					////$Fidnxximg=$Fset4;

				}

				//ビンゴカードのオープン状況を作成します。
				if ($FID == 1){
					$Fidn01=$Fidnx;
					$Fidh01=$Fidh;
				}else if ($FID == 2){
					$Fidn02=$Fidnx;
					$Fidh02=$Fidh;
				}else if ($FID == 3){
					$Fidn03=$Fidnx;
					$Fidh03=$Fidh;
				}else if ($FID == 4){
					$Fidn04=$Fidnx;
					$Fidh04=$Fidh;
				}else if ($FID == 5){
					$Fidn05=$Fidnx;
					$Fidh05=$Fidh;
				}else if ($FID == 6){
					$Fidn06=$Fidnx;
					$Fidh06=$Fidh;
				}else if ($FID == 7){
					$Fidn07=$Fidnx;
					$Fidh07=$Fidh;
				}else if ($FID == 8){
					$Fidn08=$Fidnx;
					$Fidh08=$Fidh;
				}else if ($FID == 9){
					$Fidn09=$Fidnx;
					$Fidh09=$Fidh;
				}else if ($FID == 10){
					$Fidn10=$Fidnx;
					$Fidh10=$Fidh;
				}else if ($FID == 11){
					$Fidn11=$Fidnx;
					$Fidh11=$Fidh;
				}else if ($FID == 12){
					$Fidn12=$Fidnx;
					$Fidh12=$Fidh;
				}else if ($FID == 13){
					$Fidn13=$Fidnx;
					$Fidh13=$Fidh;
				}else if ($FID == 14){
					$Fidn14=$Fidnx;
					$Fidh14=$Fidh;
				}else if ($FID == 15){
					$Fidn15=$Fidnx;
					$Fidh15=$Fidh;
				}else if ($FID == 16){
					$Fidn16=$Fidnx;
					$Fidh16=$Fidh;
				}else if ($FID == 17){
					$Fidn17=$Fidnx;
					$Fidh17=$Fidh;
				}else if ($FID == 18){
					$Fidn18=$Fidnx;
					$Fidh18=$Fidh;
				}else if ($FID == 19){
					$Fidn19=$Fidnx;
					$Fidh19=$Fidh;
				}else if ($FID == 20){
					$Fidn20=$Fidnx;
					$Fidh20=$Fidh;
				}else if ($FID == 21){
					$Fidn21=$Fidnx;
					$Fidh21=$Fidh;
				}else if ($FID == 22){
					$Fidn22=$Fidnx;
					$Fidh22=$Fidh;
				}else if ($FID == 23){
					$Fidn23=$Fidnx;
					$Fidh23=$Fidh;
				}else if ($FID == 24){
					$Fidn24=$Fidnx;
					$Fidh24=$Fidh;
				}else if ($FID == 25){
					$Fidn25=$Fidnx;
					$Fidh25=$Fidh;
				}
			}


////
			$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
			$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
			$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
			$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
			$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;

		}

	}


	$htmlbodylist .= "<li1>".$Li1."</li1>";
	$htmlbodylist .= "<runcode>"."1"."</runcode>";

/////////////////////////////////////



require_once("./phdsp/sv_retxml.php");
echo sv_retxml($htmlbodylist,$tokenerr,"","");





?>
