<?php
//sc=chk_quizdata
//クイズデータを取得する


require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3030.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3100.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3110.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3120.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3200.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3210.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3220.php");



//$OderID=22418;
	#現在行われているレースのＩＤを取得します。
	//SQL_CHK_AMM3010_KEIBALACEIDDESC1($PiobjRDB_Database);

if (strlen($OderID)>0){
	$PistrKENSAK=" KEIBALACEID = '".$OderID."'";
	$PistrGROUPBY="";
	$PistrORDERBY="";
	$PistrLIMIT="";
}else{
	$PistrKENSAK="";
	$PistrGROUPBY="";
	$PistrORDERBY=" KEIBALACEID desc ";
	$PistrLIMIT="2";
}

	SQL_CHK_ANM3010_ALLKENSAK($PiobjRDB_Database);
$PistrKENSAK="";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
	if ($intRet == 0){
	#レースは、行われていない
		//print "<font size=\"3\"><b>レースは、行われていません。しばらくお待ちください。</b></font><br>\n";

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		//$ref = $sth->fetchrow_hashref();

if (strlen($OderID)>0){
}else{
		$ref = mysql_fetch_array($sth);
}

		$ref = mysql_fetch_array($sth);
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref['KEIBALACEID'];
	}


//


//	$KeibalaceID = $OderID;


#	$PistrKEIBALACEID = $KeibalaceID;
#	SQL_CHK_3050_KEIBALACEID();
#	if ($intRet == 0){
#
#
#	}else{
#
#
#		#前回のデベロッパーツールの内容をい取得（デベロッパーツール配信予\約の内容）
#
#		$Vmail = '';
#		$Kair=0;
#		while($ref = $sth->fetchrow_hashref()) {
#
#			$Kair++;
#			if ($Kair == 1){
#			}else{
#				$Vmail .= "\n";
#			}
#
#		       	$Melmagx = $ref->{'MELMAGX'};
#			$Vmail .= "$Melmagx";
#
#
#			#$ZENKAKEKKO .= "$Melmagx\n";
#
#		}
#
#		#$PistrTAGSTR = $Vmail;
#		#COV_TAGSTR();
#		#$Vmail=$PistrTAGSTR;
#
#		$Melmagx=$Vmail;
#
#		$ZMelmagx=$Melmagx;
#	}

##従来型

	#$ZENKAKEKKO .= "Content-type: text/html\n\n";
	##$ZENKAKEKKO .= "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	#$ZENKAKEKKO .= "$ZMelmagx";
	##$ZENKAKEKKO .= "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";

##テーブル型
		$MAILUMANAMOderrnd;
		$MAILUMATYPENAMOderrnd;
		$MAILUMALVNAMOderrnd;
		$MAILUMACONNAMOderrnd;
		$MAILUMASUNAMOderrnd;
		$MAILUMAKITAISUOderrnd;
		$MAILUMAKITAIOZOderrnd;
		$MAILUMAKITAIOZ2Oderrnd;
		$MAILUMAKITAIOZ3Oderrnd;
		$MAILUMAKITAIGPOderrnd;
		$MAILUMASOUOderrnd;
		$MAILUMAWINOderrnd;
		$MAILUMARANDOderrnd;


$UMANAMOderrnd;
$UMATYPENAMOderrnd;
$UMALVNAMOderrnd;
$UMACONNAMOderrnd;
$UMASUNAMOderrnd;
$UMAKITAISUOderrnd;
$UMAKITAIOZOderrnd;
$UMAKITAIOZ2Oderrnd;
$UMAKITAIOZ3Oderrnd;
$UMAKITAIGPOderrnd;
$UMASOUOderrnd;
$UMAWINOderrnd;
$UMASOU2Oderrnd;
$UMASOU3Oderrnd;
$UMARANDOderrnd;

	#現在行われているレースのＩＤを取得します。
	$PistrKEIBALACEID = $KeibalaceID;
	SQL_CHK_ANM3010_KEIBALACEID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		$ref = mysql_fetch_array($sth);
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref['KEIBALACEID'];
	       	$Keibanam = $ref['KEIBANAM'];

	       	$WezID = $ref['WEZID'];
	       	$BabID = $ref['BABID'];
	       	$KyoriID = $ref['KYORIID'];

		#そのレースＩＤで、出走した馬をすべて取り出し。
		#走力のポイントで、最終的な順位をつけます。
		#同順はありません。
		#前者とのポイントの差が、0 の場合は、「ハナ」写真判定
		#前者とのポイントの差が、1 の場合は、「クビ」写真判定
		#前者とのポイントの差が、2～3 の場合は、「アタマ」

		//splice (@MAILUMANAMOderrnd,0);
		//splice (@MAILUMATYPENAMOderrnd,0);
		//splice (@MAILUMALVNAMOderrnd,0);
		//splice (@MAILUMACONNAMOderrnd,0);
		//splice (@MAILUMASUNAMOderrnd,0);
		//splice (@MAILUMAKITAISUOderrnd,0);
		//splice (@MAILUMAKITAIOZOderrnd,0);
		//splice (@MAILUMAKITAIOZ2Oderrnd,0);
		//splice (@MAILUMAKITAIOZ3Oderrnd,0);
		//splice (@MAILUMAKITAIGPOderrnd,0);
		//splice (@MAILUMASOUOderrnd,0);
		//splice (@MAILUMAWINOderrnd,0);
		//splice (@MAILUMARANDOderrnd,0);




		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_ANM3030_KEIBALACEIDALL($PiobjRDB_Database);
		$sthm = $sth;
		$r=0;
//		$Umajyuni=0;
		$Umajyuni=-1; //php版
		while($ref = mysql_fetch_array($sthm)) {

			$r++;
			$Umajyuni++;			

		       	$UmaID = $ref['UMAID'];
		       	$UmatypeID = $ref['UMATYPEID'];
		       	$UmalvID = $ref['UMALVID'];
		       	$UmaconID = $ref['UMACONID'];
		       	$Umakitaisu = $ref['UMAKITAISU'];
		       	$Umakitaioz = $ref['UMAKITAIOZ'];
		       	$Umakitaioz2 = $ref['UMAKITAIOZ2'];
		       	$Umakitaigp = $ref['UMAKITAIGP'];
		       	$Umasou = $ref['UMASOU'];
		       	$Umawin = $ref['UMAWIN'];
		       	$Umarand = $ref['UMARAND'];


			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			SQL_UPD_ANM3030_KEIBALACEIDUMAID($PiobjRDB_Database);


			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_ANM3000_UMAID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmaID = $ref['UMAID'];
	       			$Umanam = $ref['UMANAM'];
			}

			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			//splice (@MAILUMANAMOderrnd ,$r,1,$Umanam);
			//splice (@MAILUMATYPENAMOderrnd ,$r,1,$Umatypenam);
			//splice (@MAILUMALVNAMOderrnd ,$r,1,$Umalvnam);
			//splice (@MAILUMACONNAMOderrnd ,$r,1,$Umaconnam);
			//splice (@MAILUMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			//splice (@MAILUMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			//splice (@MAILUMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			//splice (@MAILUMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			//splice (@MAILUMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			//splice (@MAILUMASOUOderrnd ,$r,1,$Umasou);
			//splice (@MAILUMAWINOderrnd ,$r,1,$Umawin);
			//splice (@MAILUMARANDOderrnd ,$r,1,$Umarand);


			$MAILUMANAMOderrnd[$r]=$Umanam;
			$MAILUMATYPENAMOderrnd[$r]=$Umatypenam;
			$MAILUMALVNAMOderrnd[$r]=$Umalvnam;
			$MAILUMACONNAMOderrnd[$r]=$Umaconnam;
			$MAILUMAKITAISUOderrnd[$r]=$Umakitaisu;
			$MAILUMAKITAIOZOderrnd[$r]=$Umakitaioz;
			$MAILUMAKITAIOZ2Oderrnd[$r]=$Umakitaioz2;
			$MAILUMAKITAIOZ3Oderrnd[$r]=$Umakitaioz3;
			$MAILUMAKITAIGPOderrnd[$r]=$Umakitaigp;
			$MAILUMASOUOderrnd[$r]=$Umasou;
			$MAILUMAWINOderrnd[$r]=$Umawin;
			$MAILUMARANDOderrnd[$r]=$Umarand;

		}


		$AllSyussouCount=$r;
		$AllSyussouCount1=$AllSyussouCount+1;


		#配列全体を空のリストにする
		#@UMANAMOderrnd = (); 
//		splice (@UMANAMOderrnd,0);
//		splice (@UMATYPENAMOderrnd,0);
//		splice (@UMALVNAMOderrnd,0);
//		splice (@UMACONNAMOderrnd,0);
//		splice (@UMASUNAMOderrnd,0);
//		splice (@UMAKITAISUOderrnd,0);
//		splice (@UMAKITAIOZOderrnd,0);
//		splice (@UMAKITAIOZ2Oderrnd,0);
//		splice (@UMAKITAIOZ3Oderrnd,0);
//		splice (@UMAKITAIGPOderrnd,0);
//		splice (@UMASOUOderrnd,0);
//		splice (@UMAWINOderrnd,0);
//		splice (@UMASOU2Oderrnd,0);
//		splice (@UMASOU3Oderrnd,0);
//		splice (@UMARANDOderrnd,0);

		SQL_CHK_ANM3030_KEIBALACEIDALLORDERKEIBALACEID($PiobjRDB_Database);
		$sthm = $sth;
		//$r=0;
		$r=-1; //php版

		while($ref = mysql_fetch_array($sthm)) {

			$r++;

		       	$UmaID = $ref['UMAID'];
		       	$UmatypeID = $ref['UMATYPEID'];
		       	$UmalvID = $ref['UMALVID'];
		       	$UmaconID = $ref['UMACONID'];
		       	$Umakitaisu = $ref['UMAKITAISU'];
		       	$Umakitaioz = $ref['UMAKITAIOZ'];
		       	$Umakitaioz2 = $ref['UMAKITAIOZ2'];
		       	$Umakitaigp = $ref['UMAKITAIGP'];
		       	$Umasou = $ref['UMASOU'];
		       	$Umawin = $ref['UMAWIN'];
		       	$Umajyuni = $ref['UMAJYUNI'];
		       	$Umarand = $ref['UMARAND'];

			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_ANM3000_UMAID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmaID = $ref['UMAID'];
	       			$Umanam = $ref['UMANAM'];
			}


			#出走場をタイプ名取得します。
			$PistrUMATYPEID = $UmatypeID;
			SQL_CHK_ANM3200_UMATYPEID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umatypenam = 'くせもの';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmatypeID = $ref['UMATYPEID'];
	       			$Umatypenam = $ref['UMATYPENAM'];
			}

			#出走場を脚力レベル名取得します。
			$PistrUMALVID = $UmalvID;
			SQL_CHK_ANM3210_UMALVID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umalvnam = '0';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmalvID = $ref['UMALVID'];
	       			$Umalvnam = $ref['UMALVNAM'];
			}

			#出走場を体調名取得します。
			$PistrUMACONID = $UmaconID;
			SQL_CHK_ANM3220_UMACONID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umaconnam = '絶不調';
			}else{
				$ref = mysql_fetch_array($sth);
	       			$UmaconID = $ref['UMACONID'];
	       			$Umaconnam = $ref['UMACONNAM'];
			}


			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			//splice (@UMANAMOderrnd ,$r,1,$Umanam);
			//splice (@UMATYPENAMOderrnd ,$r,1,$Umatypenam);
			//splice (@UMALVNAMOderrnd ,$r,1,$Umalvnam);
			//splice (@UMACONNAMOderrnd ,$r,1,$Umaconnam);
			//splice (@UMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			//splice (@UMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			//splice (@UMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			//splice (@UMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			//splice (@UMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			//splice (@UMASOUOderrnd ,$r,1,$Umasou);
			//splice (@UMAWINOderrnd ,$r,1,$Umawin);


			$UMANAMOderrnd[$r]=$Umanam;
			$UMATYPENAMOderrnd[$r]=$Umatypenam;
			$UMALVNAMOderrnd[$r]=$Umalvnam;
			$UMACONNAMOderrnd[$r]=$Umaconnam;
			$UMAKITAISUOderrnd[$r]=$Umakitaisu;
			$UMAKITAIOZOderrnd[$r]=$Umakitaioz;
			$UMAKITAIOZ2Oderrnd[$r]=$Umakitaioz2;
			$UMAKITAIOZ3Oderrnd[$r]=$Umakitaioz3;
			$UMAKITAIGPOderrnd[$r]=$Umakitaigp;
			$UMASOUOderrnd[$r]=$Umasou;
			$UMAWINOderrnd[$r]=$Umawin;


			#乱数
			$RndoderID= $Umarand;

			$Umasou3 = $AllSyussouCount1 - $Umajyuni ;
			if ($Umasou3 < 1){
				$Umasou3 = 1;
			}
			#$Umasou3 = $Umasou3 * 3;
			#$Umasou3 = $Umasou3 - $RndoderID;
			#if ($Umasou3 < 1){
			#	$Umasou3 = 1;
			#}

			//splice (@UMASOU2Oderrnd ,$r,1, $RndoderID );
			//splice (@UMASOU3Oderrnd ,$r,1, $Umasou3 );
			//splice (@UMARANDOderrnd ,$r,1,$Umarand);

			$UMASOU2Oderrnd[$r]=$RndoderID;
			$UMASOU3Oderrnd[$r]=$Umasou3;
			$UMARANDOderrnd[$r]=$Umarand;


		}



		#天気名取得します。
		$PistrWEZID = $WezID;
		SQL_CHK_ANM3100_WEZID($PiobjRDB_Database);
		if ($intRet == 0){
       			$Weznam = '大荒れ';
		}else{

			$ref = mysql_fetch_array($sth);
       			$WezID = $ref['WEZID'];
       			$Weznam = $ref['WEZNAM'];
		}

		#馬場名取得します。
		$PistrBABID = $BabID;
		SQL_CHK_ANM3110_BABID($PiobjRDB_Database);
		if ($intRet == 0){
       			$Babnam = 'アスファルト';

		}else{

			$ref = mysql_fetch_array($sth);
       			$BabID = $ref['BABID'];
       			$Babnam = $ref['BABNAM'];
		}

		#距離名取得します。
		$PistrKYORIID = $KyoriID;
		SQL_CHK_ANM3120_KYORIID($PiobjRDB_Database);
		if ($intRet == 0){

       			$Kyorinam = '1m';
		}else{
			$ref = mysql_fetch_array($sth);
       			$KyoriID = $ref['KYORIID'];
       			$Kyorinam = $ref['KYORINAM'];
		}

		#画面上に、ビジュアルで表現するため、JavaScriptを作成します。
		#画面右から左方向へ、ツクル君が走ります。
		#イメージの移動ステップ数は、走力値となります。

		$Keibanamsmf = "$Keibanam";
		$Keibanam = "$Keibanam レース。 ";

	}


//	$ZENKAKEKKO .= "Content-type: text/html\n\n";


//	$ZENKAKEKKO .= "      <SCRIPT language=JavaScript>\n";
//	$ZENKAKEKKO .= "<!--\n";
//$ZENKAKEKKO .= "alert(\"SSSSS\");\n";
//	$ZENKAKEKKO .= "//-->\n";
//	$ZENKAKEKKO .= "</SCRIPT>\n";


##表示倍率
$Dspbairitu=0.5;

##重一番上の y 位置
$Pollposotiny=220;


##固定ヘッダ

	#ヘッダ表示
//	DSP_HEAD();

	$ZENKAKEKKO .= "<table width=100%>\n";
	$ZENKAKEKKO .= "<tr align=left>\n";
	$ZENKAKEKKO .= " <td>\n";

	$ZENKAKEKKO .= "<table width=".(650*$Dspbairitu).">\n";
	$ZENKAKEKKO .= "<tr>\n";
	$ZENKAKEKKO .= " <td>\n";
//	$ZENKAKEKKO .= "<center>\n";
//	$ZENKAKEKKO .= "  <img src=$PCIMAGFILE/kakekko.gif  border=0>\n";
//	$ZENKAKEKKO .= "</center>\n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "</table>\n";
	$ZENKAKEKKO .= "\n";



##固定ヘッダ

	$ZENKAKEKKO .= "<font size=1 color=#0000FF><b> $Keibanamsmf </b>ハイライト</font><br>\n";

	$ZENKAKEKKO .= "<FORM name=Form3>\n";
	$ZENKAKEKKO .= "<table width=".(650*$Dspbairitu)." border=1  bgcolor=#FFFFFF bordercolor=#9999FF>\n";
	$ZENKAKEKKO .= "<tr>\n";
	$ZENKAKEKKO .= " <td bgcolor=#9999FF width=".(100*$Dspbairitu)." >\n";
	$ZENKAKEKKO .= "  お天気\n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= " <td bgcolor=#9999FF width=".(100*$Dspbairitu)." >\n";
	$ZENKAKEKKO .= "  馬場\n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= " <td bgcolor=#9999FF width=".(100*$Dspbairitu)." >\n";
	$ZENKAKEKKO .= "  全長\n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
//	$ZENKAKEKKO .= "<tr>\n";
//	$ZENKAKEKKO .= " <td bgcolor=#9999FF colspan=\"3\" width=".(300*$Dspbairitu)." >\n";
//	$ZENKAKEKKO .= "  レース状況\n";
//	$ZENKAKEKKO .= " </td>\n";
//	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "<tr>\n";
	$ZENKAKEKKO .= " <td   >\n";
	$ZENKAKEKKO .= "  $Weznam \n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= " <td   >\n";
	$ZENKAKEKKO .= "  $Babnam \n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= " <td   >\n";
	$ZENKAKEKKO .= "  $Kyorinam \n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "<tr>\n";
	$ZENKAKEKKO .= " <td  colspan=\"3\"  >\n";
//	$ZENKAKEKKO .= "  <input type=text name=umalacejyokyo size=".(120*$Dspbairitu)."\n";
	$ZENKAKEKKO .= "  <input type=text name=umalacejyokyo size=".(80*$Dspbairitu)."\n";
	$ZENKAKEKKO .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
	$ZENKAKEKKO .= "  >\n";
	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "</table>\n";
	$ZENKAKEKKO .= "</FORM>\n";


$THeight=32*$AllSyussouCount;

	$ZENKAKEKKO .= "<table>\n";
	$ZENKAKEKKO .= "<tr>\n";
//	$ZENKAKEKKO .= " <td width=\"".(710*$Dspbairitu)."\" height=\"$THeight\">\n";
	$ZENKAKEKKO .= " <td width=\"".(650*$Dspbairitu)."\" height=\"$THeight\">\n";

//背景に馬場のグラフィックを表示します。
	$ZENKAKEKKO .= "           <DIV ID=\"baba\" style=\"position:static;visibility:vilible\">\n";
//	$ZENKAKEKKO .= "             <img src=\"smfimage_ori/smftopcan_kakekko.png\" width=\"320\" name=\"baba1\" ><br>\n";
	$ZENKAKEKKO .= "             <img src=\"image_kakekko/baba_hare_siba_1200_10241024.png\" width=\"320\" name=\"baba1\" ><br>\n";
	$ZENKAKEKKO .= "           </DIV>\n";


##馬の数だけループ

	$ZENKAKEKKO .= "<FORM name=Form1>\n";
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			break;
		}

		$ZENKAKEKKO .= "\n";
		$ZENKAKEKKO .= "           <DIV ID=\"uma$r\" style=\"position:absolute;visibility:hidden\">\n";
//php		$ZENKAKEKKO .= "             <img src=\"$PCIMAGFILE/yoseia2.gif\" name=\"umaimg$r\" ><font size=\"1\">".($UMANAMOderrnd[$rd])."</font><br>\n";
		$ZENKAKEKKO .= "             <img src=\"$PCIMAGFILE/yoseia2.gif\" name=\"umaimg$r\" ><font size=\"1\">".($UMANAMOderrnd[$rd])."</font>\n";
		$ZENKAKEKKO .= "           </DIV>\n";
//php		$ZENKAKEKKO .= " <br>\n";

//php		$ZENKAKEKKO .= " <img src=\"$PCIMAGFILE/sen1.gif\" width=\"320\">\n";
//php		$ZENKAKEKKO .= " <br>\n";

	}
	$ZENKAKEKKO .= "</FORM>\n";


	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "</table>\n";


##馬の数だけループする

	$ZENKAKEKKO .= "      <SCRIPT language=JavaScript>\n";
	$ZENKAKEKKO .= "<!--\n";


	$ZENKAKEKKO .= "function getElementScreenPosition(elem)\n";
	$ZENKAKEKKO .= "{\n";
	$ZENKAKEKKO .= "	var html = document.documentElement;\n";
	$ZENKAKEKKO .= "	var rect = elem.getBoundingClientRect();\n";
	$ZENKAKEKKO .= "	var left = rect.left - html.clientLeft;\n";
	$ZENKAKEKKO .= "	var top = rect.top - html.clientTop;\n";
	$ZENKAKEKKO .= "	return {left:left, top:top};\n";
	$ZENKAKEKKO .= "}\n";

	$ZENKAKEKKO .= "function getElementPosition(elem)\n";
	$ZENKAKEKKO .= "{\n";
	$ZENKAKEKKO .= "	// スクロール幅を取得\n";
	$ZENKAKEKKO .= "	var html = document.documentElement;\n";
	$ZENKAKEKKO .= "	var body = document.body;\n";
	$ZENKAKEKKO .= "	var scrollLeft = (body.scrollLeft || html.scrollLeft);\n";
	$ZENKAKEKKO .= "	var scrollTop  = (body.scrollTop || html.scrollTop);\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "	// 画面内座標を取得\n";
	$ZENKAKEKKO .= "	var pos = getElementScreenPosition(elem);\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "	// スクロール幅を加算\n";
	$ZENKAKEKKO .= "	var left = pos.left + scrollLeft;\n";
	$ZENKAKEKKO .= "	var top  = pos.top + scrollTop;\n";
	$ZENKAKEKKO .= "	return {left:left, top:top};\n";
	$ZENKAKEKKO .= "}\n";


$ZENKAKEKKO .= "var ieflg=0;\n";
$ZENKAKEKKO .= "var nsflg=0;\n";
$ZENKAKEKKO .= "var foxflg=0;\n";


$ZENKAKEKKO .= "var ua = window.navigator.userAgent.toLowerCase();\n";
$ZENKAKEKKO .= "    var ver = window.navigator.appVersion.toLowerCase();\n";
$ZENKAKEKKO .= "    var name = 'unknown';\n";
$ZENKAKEKKO .= "\n";
$ZENKAKEKKO .= "    if (ua.indexOf(\"msie\") != -1){\n";
$ZENKAKEKKO .= "        if (ver.indexOf(\"msie 6.\") != -1){\n";
$ZENKAKEKKO .= "            name = 'ie6';\n";
$ZENKAKEKKO .= "        }else if (ver.indexOf(\"msie 7.\") != -1){\n";
$ZENKAKEKKO .= "            name = 'ie7';\n";
$ZENKAKEKKO .= "        }else if (ver.indexOf(\"msie 8.\") != -1){\n";
$ZENKAKEKKO .= "            name = 'ie8';\n";
$ZENKAKEKKO .= "        }else if (ver.indexOf(\"msie 9.\") != -1){\n";
$ZENKAKEKKO .= "            name = 'ie9';\n";
$ZENKAKEKKO .= "        }else if (ver.indexOf(\"msie 10.\") != -1){\n";
$ZENKAKEKKO .= "            name = 'ie10';\n";
$ZENKAKEKKO .= "        }else{\n";
$ZENKAKEKKO .= "            name = 'ie';\n";
$ZENKAKEKKO .= "        }\n";
$ZENKAKEKKO .= "    }else if(ua.indexOf('trident/7') != -1){\n";
$ZENKAKEKKO .= "        name = 'ie11';\n";
$ZENKAKEKKO .= "    }else if (ua.indexOf('chrome') != -1){\n";
$ZENKAKEKKO .= "        name = 'chrome';\n";
$ZENKAKEKKO .= "    }else if (ua.indexOf('safari') != -1){\n";
$ZENKAKEKKO .= "        name = 'safari';\n";
$ZENKAKEKKO .= "    }else if (ua.indexOf('opera') != -1){\n";
$ZENKAKEKKO .= "        name = 'opera';\n";
$ZENKAKEKKO .= "    }else if (ua.indexOf('firefox') != -1){\n";
$ZENKAKEKKO .= "        name = 'firefox';\n";

$ZENKAKEKKO .= "        foxflg =1;\n";

$ZENKAKEKKO .= "    }\n";



	$ZENKAKEKKO .= "umastart_x = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umastatic_y = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umastep = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umalast_x = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umaposi_x = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umatimerID = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "umastep2 = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umastep3 = new Array($AllSyussouCount1);\n";

	$ZENKAKEKKO .= "umadspname = new Array($AllSyussouCount1);\n";

	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "umlacemaxcount = $AllSyussouCount;\n";
	$ZENKAKEKKO .= "umlaceflg = new Array($AllSyussouCount1);\n";
	$ZENKAKEKKO .= "umlacecount =0;\n";
	$ZENKAKEKKO .= "umalacejyokyocount =0;\n";
	$ZENKAKEKKO .= "umalacejyokyostanbycount =0;\n";


	$umlaceflgif='';
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			break;
		}

		$ZENKAKEKKO .= " umastep2[$r]=$UMASOU2Oderrnd[$rd];\n";
		$ZENKAKEKKO .= " umastep3[$r]=$UMASOU3Oderrnd[$rd];\n";
		$ZENKAKEKKO .= " umadspname[$r]=\"$UMANAMOderrnd[$rd]\";\n";

		if (strlen($umlaceflgif) == 0){
			$umlaceflgif .= "umlaceflg[$r] == 1 ";
		}else{
			$umlaceflgif .= " && umlaceflg[$r] == 1 ";
		}

	}





//	$ZENKAKEKKO .= "function Init(){\n";
//	$ZENKAKEKKO .= "\n";
//	$ZENKAKEKKO .= " umastart_finish_Oldx =0;\n";
//	$ZENKAKEKKO .= " umastart_finish_OldWrkx =0;\n";
//	$ZENKAKEKKO .= "\n";


//$ZENKAKEKKO .= "alert(\"Init()-> Start\");\n";
//

//	$ZENKAKEKKO .= "}\n";

	$ZENKAKEKKO .= "function Init(){\n";

	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= " umastart_finish_Oldx =0;\n";
	$ZENKAKEKKO .= " umastart_finish_OldWrkx =0;\n";
	$ZENKAKEKKO .= "\n";

//$ZENKAKEKKO .= "alert(\"S!:\"+ieflg +\":\" +nsflg +\":\"+foxflg);\n";


##馬の数でループ


//$ZENKAKEKKO .= " alert(document.getElementById(\"baba\").style.offsetTop);\n";

//$ZENKAKEKKO .= " alert(document.getElementById(\"baba\").offsetTop);\n";  // vale=1
//$ZENKAKEKKO .= " alert(document.getElementById(\"baba\").offsetTop);\n";

	$ZENKAKEKKO .= "babaarray=getElementPosition(document.getElementById(\"baba\"));\n";


//$ZENKAKEKKO .= " alert(\"l:\"+babaarray.left + \"/t:\"+babaarray.top);\n";



	$ZENKAKEKKO .= " document.Form3.umalacejyokyo.value = \"まもなくレース開始です。！\";\n";

	$ZENKAKEKKO .= " for (i=1;i< $AllSyussouCount1 ;i++){\n";

	$ZENKAKEKKO .= " umastart_x[i] =".(620*$Dspbairitu).";\n";

/////////////////////php
//	$ZENKAKEKKO .= " umastatic_y[i] = 60+32*i+".$Pollposotiny.";\n";

//	$ZENKAKEKKO .= " umastatic_y[i] = 60+32*i+ document.getElementById(\"baba\").style.top; \n";
//	$ZENKAKEKKO .= " umastatic_y[i] = 60+(128*i)+ document.getElementById(\"baba\").style.offsetTop; \n";
	$ZENKAKEKKO .= " umastatic_y[i] = 20+(32*(i-1)); \n";
//	$ZENKAKEKKO .= " umastatic_y[i] = (32*(i-1)); \n";

	$ZENKAKEKKO .= " if (babaarray.top>0) umastatic_y[i] = umastatic_y[i] + babaarray.top;\n";



//	$ZENKAKEKKO .= " alert(umastatic_y[i]);\n";

/////////////////////php


	$ZENKAKEKKO .= " umastep[i]=2;\n";

	$ZENKAKEKKO .= " umaposi_x[i]= umastart_x[i];\n";
	$ZENKAKEKKO .= " umalast_x[i] = 0;\n";
	$ZENKAKEKKO .= " umlaceflg[i] = 0;\n";

	$ZENKAKEKKO .= " document.getElementsByName(\"uma\"+i+\"jyuni\")[0].value = \"-\";\n";

	$ZENKAKEKKO .= "   if(document.all){\n";
	$ZENKAKEKKO .= "    umalast_x[i] = ".(16*$Dspbairitu).";\n";
	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "   if(document.layers){\n";
	$ZENKAKEKKO .= "    umalast_x[i] = ".(16*$Dspbairitu).";\n";
	$ZENKAKEKKO .= "    document.layers[\"uma\"+i].left = umastart_x[i];\n";
	$ZENKAKEKKO .= "    document.layers[\"uma\"+i].ltop = umastatic_y[i];\n";
	$ZENKAKEKKO .= "    document.layers[\"uma\"+i].visibility = 'visible';\n";
	$ZENKAKEKKO .= "   }\n";


	$ZENKAKEKKO .= "   if(document.getElementById){\n";
	$ZENKAKEKKO .= "    umalast_x[i] = ".(16*$Dspbairitu).";\n";


	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	$ZENKAKEKKO .= "if(foxflg==1) {\n";

	##$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.visibility = \"visible\";\n";
	##$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.left = umastart_x[i];\n";
	##$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.top = umastart_y[i];\n";

	$ZENKAKEKKO .= "}else{\n";

	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.visibility = 'visible';\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.pixelLeft = umastart_x[i];\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.pixelTop = umastatic_y[i];\n";

	$ZENKAKEKKO .= "}\n";


##// Firefox で効かない $ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.visibility = \"visible\";\n";
##// Firefox で表示更新前に位置の更新をしようとすると失敗してスクリプトが停止する $ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.left = umastart_x[i];\n";
##// Firefox で表示更新前に位置の更新をしようとすると失敗してスクリプトが停止する $ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.top = umastart_y[i];\n";

	##$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	##$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	##$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";


#	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
#	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
#	$ZENKAKEKKO .= "    document.all[\"uma\"+i].style.visibility = 'visible';\n";


	$ZENKAKEKKO .= "   }\n";

	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " umaMainUmalaceStanby();\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "}\n";









	$ZENKAKEKKO .= "function umaMainUmalaceStanby()\n";
	$ZENKAKEKKO .= "{\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= " umalacejyokyostanbycount++; \n";
	$ZENKAKEKKO .= "  if (umalacejyokyostanbycount == 20 ){\n";
	$ZENKAKEKKO .= "   document.Form3.umalacejyokyo.value = \"皆\様、こんにちは。実況の「ツクル君」です。\";\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "  if (umalacejyokyostanbycount == 40 ){\n";
	$ZENKAKEKKO .= "   document.Form3.umalacejyokyo.value = \"いったい、どの獣が優勝を手にするのでしょうか・・・\";\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "  if (umalacejyokyostanbycount == 60 ){\n";
	$ZENKAKEKKO .= "   document.Form3.umalacejyokyo.value = \"さあ、各獣スタンバイＯＫです。\";\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "  if (umalacejyokyostanbycount == 100 ){\n";
	$ZENKAKEKKO .= "   document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "  if (umalacejyokyostanbycount > 120 ){\n";
	$ZENKAKEKKO .= "                 document.Form3.umalacejyokyo.value = \"さあ、各獣一斉にスタートしました！\";\n";
	$ZENKAKEKKO .= "   umaMainUmalace();\n";
	$ZENKAKEKKO .= "  }else{\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "                     setTimeout(\"umaMainUmalaceStanby()\", 30);\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "}\n";
	$ZENKAKEKKO .= "\n";

	$ZENKAKEKKO .= "function umaMainUmalace()\n";
	$ZENKAKEKKO .= "{\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= " umalacejyokyocount++;\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 20 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 40 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"まずは、順調なすべり出しです。\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 60 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"はたして優勝を手にするのはどの獣か？\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 90 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"さあ、一直線のライン上、ゴールめがけて\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 110 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"各獣、賢明に突っ込んでくる！！\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= " if (umalacejyokyocount == 140 ){\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= "\n";



	$ZENKAKEKKO .= " for (i=1;i< $AllSyussouCount1 ;i++){\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  if (umaposi_x[i] > 0 ){\n";
	$ZENKAKEKKO .= "   if( umaposi_x[i] < ".(401*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "    umaposi_x[i] -= (umastep3[i]*$Dspbairitu);\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  if (umaposi_x[i] > ".(400*$Dspbairitu)." ){\n";
	$ZENKAKEKKO .= "   if( umaposi_x[i] < ".(421*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "    umaposi_x[i] -= (umastep[i]*$Dspbairitu);\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  if (umaposi_x[i] > ".(420*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "   if (umaposi_x[i] < ".(451*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "    umaposi_x[i] -= (umastep2[i]*$Dspbairitu);\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  if (umaposi_x[i] > ".(450*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "   if( umaposi_x[i] < ".(621*$Dspbairitu)."){\n";
	$ZENKAKEKKO .= "    umaposi_x[i] -= (umastep[i]*$Dspbairitu);\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "   if( umaposi_x[i] < umalast_x[i]){\n";
	$ZENKAKEKKO .= "    if (umlaceflg[i] == 0){\n";
	$ZENKAKEKKO .= "     umlaceflg[i] = 1;\n";
	$ZENKAKEKKO .= "     umlacecount++;\n";
	$ZENKAKEKKO .= "     if (umlacecount == 1 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseisinkaa2.gif\";\n";
	$ZENKAKEKKO .= "                                  document.Form3.umalacejyokyo.value = \"１着は、\" + umadspname[i] + \" だ！\";\n";
	$ZENKAKEKKO .= "                                  document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"優勝！！\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount == 2 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiwaraua2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount == 3 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount == 4 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount == 5 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiomoibyokia2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount > 5 ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseinerua2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     if (umlacecount == $AllSyussouCount ){\n";
	$ZENKAKEKKO .= "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseieimina2.gif\";\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     document.getElementsByName(\"uma\"+i+\"jyuni\")[0].value = umlacecount + \"位\";\n";
	$ZENKAKEKKO .= "     if (umlacecount > 1 && umlacecount < 7){\n";
	$ZENKAKEKKO .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 9; \n";
	$ZENKAKEKKO .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$ZENKAKEKKO .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"アタマ差\";\n";
	$ZENKAKEKKO .= "      }\n";
	$ZENKAKEKKO .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 6; \n";
	$ZENKAKEKKO .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$ZENKAKEKKO .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"クビ差\";\n";
	$ZENKAKEKKO .= "      }\n";
	$ZENKAKEKKO .= "      umastart_finish_OldWrkx = umastart_finish_Oldx + 3; \n";
	$ZENKAKEKKO .= "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	$ZENKAKEKKO .= "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"ハナ差\";\n";
	$ZENKAKEKKO .= "      }\n";
	$ZENKAKEKKO .= "     }\n";
	$ZENKAKEKKO .= "     umastart_finish_Oldx = umalacejyokyocount;\n";
	$ZENKAKEKKO .= "    }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "   }\n";
	$ZENKAKEKKO .= "   else{\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "    if(document.all){\n";
	$ZENKAKEKKO .= "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";
	$ZENKAKEKKO .= "     document.all[\"uma\"+i].style.pixeltop = umastatic_y[i];\n"; //php add
	$ZENKAKEKKO .= "    }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "    if(document.layers){\n";
	$ZENKAKEKKO .= "     document.layers[\"uma\"+i].left = umaposi_x[i];\n";
	$ZENKAKEKKO .= "     document.layers[\"uma\"+i].top = umastatic_y[i];\n"; //php add
	$ZENKAKEKKO .= "    }\n";
	$ZENKAKEKKO .= "\n";

	$ZENKAKEKKO .= "    if(document.getElementById){\n";
##	$ZENKAKEKKO .= "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";


	$ZENKAKEKKO .= "if(foxflg==1){\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.left = umaposi_x[i] + 'px';\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.top = umastatic_y[i] + 'px';\n"; //php add
	$ZENKAKEKKO .= "}else{\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.pixelLeft = umaposi_x[i] ;\n";
	$ZENKAKEKKO .= "document.getElementById(\"uma\"+i).style.pixeltop = umastatic_y[i] ;\n"; //php add
	$ZENKAKEKKO .= "}\n";

	$ZENKAKEKKO .= "    }\n";

	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= "\n";

	$ZENKAKEKKO .= " if ($umlaceflgif){\n";
	$ZENKAKEKKO .= "\n";
//	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"各獣すべてゴールイン！１着は、まばゆい輝きをみせて喜んでいる！\";\n";
	$ZENKAKEKKO .= "  document.Form3.umalacejyokyo.value = \"各獣すべてゴールイン！１着は、輝いている！\";\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= " }else{\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "  setTimeout(\"umaMainUmalace()\", 30);\n";
	$ZENKAKEKKO .= " }\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "}\n";
	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "//-->\n";
	$ZENKAKEKKO .= "</SCRIPT>\n";















	$ZENKAKEKKO .= "<FORM name=Form2>\n";
	$ZENKAKEKKO .= "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF width=".(600*$Dspbairitu)." >\n";
	$ZENKAKEKKO .= "        <tr> \n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF rowspan=\"3\"> \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  順位\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "        </tr> \n";
	$ZENKAKEKKO .= "        <tr> \n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF colspan=\"2\"> \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣名称\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	//$ZENKAKEKKO .= "        </tr> \n";
	//$ZENKAKEKKO .= "        <tr> \n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  実績勝ち数\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣タイプ\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "        </tr> \n";
	$ZENKAKEKKO .= "        <tr> \n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣体調\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣脚力\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	//$ZENKAKEKKO .= "        </tr> \n";
	//$ZENKAKEKKO .= "        <tr> \n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣オッズ\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "          <td  bgcolor=#9999FF > \n";
	$ZENKAKEKKO .= "  <font size=\"1\">\n";
	$ZENKAKEKKO .= "  獣備考\n";
	$ZENKAKEKKO .= "  </font>\n";
	$ZENKAKEKKO .= "          </td>\n";
	$ZENKAKEKKO .= "        </tr>\n";

##馬の数でループ

	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			break;
		}

		$ZENKAKEKKO .= "        <tr> \n";
		$ZENKAKEKKO .= "          <td   rowspan=\"3\"> \n";
		$ZENKAKEKKO .= "  <input type=text name=uma".$r."jyuni size=4\n";
		$ZENKAKEKKO .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		$ZENKAKEKKO .= "  >\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "        </tr> \n";
		$ZENKAKEKKO .= "        <tr> \n";
		$ZENKAKEKKO .= "          <td colspan=\"2\" > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  $UMANAMOderrnd[$rd]\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		//$ZENKAKEKKO .= "        </tr> \n";
		//$ZENKAKEKKO .= "        <tr> \n";
		$ZENKAKEKKO .= "          <td  align=right > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  $UMAWINOderrnd[$rd] 勝\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "          <td   > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  $UMATYPENAMOderrnd[$rd]\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "        </tr> \n";
		$ZENKAKEKKO .= "        <tr> \n";
		$ZENKAKEKKO .= "          <td   > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  $UMACONNAMOderrnd[$rd]\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "          <td   > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  $UMALVNAMOderrnd[$rd]\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		//$ZENKAKEKKO .= "        </tr> \n";
		//$ZENKAKEKKO .= "        <tr> \n";
		$ZENKAKEKKO .= "          <td  align=right  > \n";
		$ZENKAKEKKO .= "  <font size=\"1\">\n";
		$ZENKAKEKKO .= "  × $UMAKITAIOZ3Oderrnd[$rd] 倍\n";
		$ZENKAKEKKO .= "  </font>\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "          <td  > \n";
		$ZENKAKEKKO .= "  <input type=text name=\"uma".$r."bikou\" size=8\n";
		$ZENKAKEKKO .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		$ZENKAKEKKO .= "  >\n";
		$ZENKAKEKKO .= "          </td>\n";
		$ZENKAKEKKO .= "        </tr>\n";
	}


	$ZENKAKEKKO .= "      </table>\n";
	$ZENKAKEKKO .= "</FORM>\n";



	$ZENKAKEKKO .= "\n";
	$ZENKAKEKKO .= "<br>\n";
	#$ZENKAKEKKO .= "<hr color=#6633FF>\n";

//	$ZENKAKEKKO .= "<a href=\"http://anetm.com/m/\">参加されたい場合は、ユーザールームからログインされて、次のレースへお申\し込みください。</a><br>\n";
//	$ZENKAKEKKO .= "<a href=\"http://anetm.com/m/kakekko.htm\">詳しくは、こちらをご覧ください。</a><br>\n";
	#$ZENKAKEKKO .= "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
//	$ZENKAKEKKO .= "<br>\n";


	$ZENKAKEKKO .= "<SCRIPT language=JavaScript>\n";
	$ZENKAKEKKO .= "<!--\n";

//$ZENKAKEKKO .= "alert(\"SIniy!:\"+ieflg +\":\" +nsflg +\":\"+foxflg);\n";
//$ZENKAKEKKO .= "alert(\"Init() Start\");\n";

	$ZENKAKEKKO .= " Init();\n";

//$ZENKAKEKKO .= "alert(\"Iniy!:\"+ieflg +\":\" +nsflg +\":\"+foxflg);\n";
//$ZENKAKEKKO .= "alert(\"Init() End\");\n";

	$ZENKAKEKKO .= "//-->\n";
	$ZENKAKEKKO .= "</SCRIPT>\n";

//	$ZENKAKEKKO .= "<font size=2 color=#0000FF><b>ツクル君の獣競争レース結果のハイライトです。</b></font>\n";
	$ZENKAKEKKO .= "<font size=2 color=#0000FF><b> $Keibanam </b></font><br><br>\n";
//	$ZENKAKEKKO .= "<font size=1 color=#FF0000>※ハイライトのアニメーションは、IE 4.0以上に対応しています。</font><br>\n";

///////////////////////

	$ZENKAKEKKO .= "<font size=\"3\" color=#FF6600><b>●過去５回分のレース結果を表\示しています</b></font><br>\n";
//	$ZENKAKEKKO .= "結果ハイライト(IE 4.0以上)<br>\n";
	$ZENKAKEKKO .= "結果ハイライト<br>\n";

	#現在行われているレースのＩＤを取得します。
	SQL_CHK_ANM3010_KEIBALACEIDALLORDERKEIBALACEID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		$sthm = $sth;
		$r=0;
		$ref = mysql_fetch_array($sthm);
		while($ref = mysql_fetch_array($sthm)) {

			$r++;

			if ($r > 5){
				break;
			}

			#最大シーケンス番号を取得します。
		       	$KeibalaceID = $ref['KEIBALACEID'];
		       	$Keibanam = $ref['KEIBANAM'];

			//$PistrNUMTOANGO=$KeibalaceID;
			//COV_NUMTOANGO();
			//$AOderID=$PistrNUMTOANGO;
			$AOderID=COV_NUMTOANGO($KeibalaceID);

			$ZENKAKEKKO .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon&o=$AOderID&SC=gn&x=$sec\"  target=\"_blank\"><font size=2>\n";
			$ZENKAKEKKO .= "● $Keibanam <br><br>\n";
			$ZENKAKEKKO .= "</font></a>\n";

		}
	}







//////////////////

	$ZENKAKEKKO .= " </td>\n";
	$ZENKAKEKKO .= "</tr>\n";
	$ZENKAKEKKO .= "</table>\n";







?>
