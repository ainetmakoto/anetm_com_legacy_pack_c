<?php
//sc=chk_bingodata
//ビンゴデータを取得する

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM3410.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM3440.php");



$ZENLiBin='';
$ZENLiLc='';
$KONLiBin='';
$KONLiLc='';

$ZENTable='';
$KONTable='';
$ZENMsg='';
$KONMsg='';
$ZENTBMsg='';
$KONTBMsg='';

/////////////


//ビンゴの参加状態

//ビンゴ抽選状況


$ZENTable .= "<table width=\"320\">\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td width=\"160\">\n";
$ZENTable .= "<image src=\"smfimage/smfbcard.png\" />\n";
$ZENTable .= "  </td>\n";
$ZENTable .= "  <td width=\"160\">\n";
$ZENTable .= "<image src=\"smfimage/smfbclhead.png\" />\n";
$ZENTable .= "  </td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td width=\"160\">\n";


	//現在行われているビンゴのＩＤを取得します。
	SQL_CHK_RGM3410_BINGOIDDESC2($PiobjRDB_Database);
	if ($intRet == 0){
	//ビンゴは、行われていない

		$InputErrMsg1 = "ビンゴは、行われていません。<br>";
		//DSP_INPUTERRMSG();

		$Gamemsg ="開催されていません。";
		$ZENMsg="開催されていません。";

	}else{
	//ビンゴが行われていた。

//今回のビンゴカード
		//レース結果の作成を行います。
		$ref = mysql_fetch_array($sth);
		//最大シーケンス番号を取得します。
	       	$BingoID = $ref['BINGOID'];
	       	$Hcnt = $ref['HCNT'];
	       	$Maxhcnt = $ref['MAXHCNT'];
	       	$Fidn = $ref['FIDN'];
	       	$Lcline1 = $ref['LCLINE1'];
	       	$Lcline2 = $ref['LCLINE2'];

//ラッキーライン増設ここから
	       	$Lcline3 = $ref['LCLINE3'];
	       	$Lcline4 = $ref['LCLINE4'];
//ラッキーライン増設ここまで

	       	$TyusenF1 = $ref['F1'];
	       	$TyusenF2 = $ref['F2'];
	       	$TyusenF3 = $ref['F3'];
	       	$TyusenF4 = $ref['F4'];
	       	$TyusenF5 = $ref['F5'];
	       	$TyusenF6 = $ref['F6'];
	       	$TyusenF7 = $ref['F7'];
	       	$TyusenF8 = $ref['F8'];
	       	$TyusenF9 = $ref['F9'];
	       	$TyusenF10 = $ref['F10'];
	       	$TyusenF11 = $ref['F11'];
	       	$TyusenF12 = $ref['F12'];
	       	$TyusenF13 = $ref['F13'];
	       	$TyusenF14 = $ref['F14'];
	       	$TyusenF15 = $ref['F15'];

//前回のビンゴカード
		//レース結果の作成を行います。
		$ref = mysql_fetch_array($sth);
		//最大シーケンス番号を取得します。
	       	$ZENKAIBingoID = $ref['BINGOID'];
	       	$ZENKAIHcnt = $ref['HCNT'];
	       	$ZENKAIMaxhcnt = $ref['MAXHCNT'];
	       	$ZENKAIFidn = $ref['FIDN'];
	       	$ZENKAILcline1 = $ref['LCLINE1'];
	       	$ZENKAILcline2 = $ref['LCLINE2'];

//ラッキーライン増設ここから
	       	$ZENKAILcline3 = $ref['LCLINE3'];
	       	$ZENKAILcline4 = $ref['LCLINE4'];
//ラッキーライン増設ここまで


		$PistrBINGOID = $ZENKAIBingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_RGM3440_BINGOIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		//レースは、行われていない

			$Gamemsg = $ZENKAIBingoID."回 不参加。<br>\n";
			$ZENMsg=$ZENKAIBingoID."回 不参加。<br>\n";

			$ZENTBMsg="<font size=\"3\"><b>現在抽選中の七福神のメールでビンゴのビンゴカードは参加手続きしませんでした。</b></font><br>\n";
			$ZENTable .= $ZENTBMsg."\n";

		}else{

			$Gamemsg = $ZENKAIBingoID."回 抽選中。<br>\n";
			$ZENMsg=$ZENKAIBingoID."回 抽選中。<br>\n";

////////////////////////////////////////////
//////
////// 前回参加したビンゴの方
//////
///////////////////////////////////////////

/////////////////// ビンゴの設定状況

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

			while($ref = mysql_fetch_array($sth)) {

			       	$FID = $ref['FID'];
			       	$Fidn = $ref['FIDN'];
			       	$Fidh = $ref['FIDH'];
			       	////$Fidkitaigp = $ref['FIDKITAIGP'];

				//２桁に調整する
				$Fidn = substr($Fidn+100,1,2);
				$FIDZZ = substr($FID+100,1,2);

	////試験
	//if ($FID == '11' || $FID == '12' || $FID == '13' || $FID == '14' ){
	//	$Fidh=1;
	//}


				if ($Fidh == 0){
				//クローズ
					$Fidnx=$Fidn*1; 
					$Fidnopenx=$Fset2; 
					$Fidimg="<image src=\"smfimage/smfbingo_no_".$Fidn."_1.png\" width=\"30\"/>";
				}else{
				//オープン
					$Fidnx=200; 
					$Fidnopenx=$Fset4; 
					////$Fidnxximg=$Fset4;
					$Fidimg="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";

				}

				//ビンゴカードのオープン状況を作成します。
				if ($FID == 1){
					$Fidn01=$Fidnx;
					$Fidh01=$Fidh;
					$Fidimg01=$Fidimg;
					$Fidnxx01=$Fidn;
				}else if ($FID == 2){
					$Fidn02=$Fidnx;
					$Fidh02=$Fidh;
					$Fidimg02=$Fidimg;
					$Fidnxx02=$Fidn;
				}else if ($FID == 3){
					$Fidn03=$Fidnx;
					$Fidh03=$Fidh;
					$Fidimg03=$Fidimg;
					$Fidnxx03=$Fidn;
				}else if ($FID == 4){
					$Fidn04=$Fidnx;
					$Fidh04=$Fidh;
					$Fidimg04=$Fidimg;
					$Fidnxx04=$Fidn;
				}else if ($FID == 5){
					$Fidn05=$Fidnx;
					$Fidh05=$Fidh;
					$Fidimg05=$Fidimg;
					$Fidnxx05=$Fidn;
				}else if ($FID == 6){
					$Fidn06=$Fidnx;
					$Fidh06=$Fidh;
					$Fidimg06=$Fidimg;
					$Fidnxx06=$Fidn;
				}else if ($FID == 7){
					$Fidn07=$Fidnx;
					$Fidh07=$Fidh;
					$Fidimg07=$Fidimg;
					$Fidnxx07=$Fidn;
				}else if ($FID == 8){
					$Fidn08=$Fidnx;
					$Fidh08=$Fidh;
					$Fidimg08=$Fidimg;
					$Fidnxx08=$Fidn;
				}else if ($FID == 9){
					$Fidn09=$Fidnx;
					$Fidh09=$Fidh;
					$Fidimg09=$Fidimg;
					$Fidnxx09=$Fidn;
				}else if ($FID == 10){
					$Fidn10=$Fidnx;
					$Fidh10=$Fidh;
					$Fidimg10=$Fidimg;
					$Fidnxx10=$Fidn;
				}else if ($FID == 11){
					$Fidn11=$Fidnx;
					$Fidh11=$Fidh;
					$Fidimg11=$Fidimg;
					$Fidnxx11=$Fidn;
				}else if ($FID == 12){
					$Fidn12=$Fidnx;
					$Fidh12=$Fidh;
					$Fidimg12=$Fidimg;
					$Fidnxx12=$Fidn;
				}else if ($FID == 13){
					$Fidn13=$Fidnx;
					$Fidh13=$Fidh;
					$Fidimg13=$Fidimg;
					$Fidnxx13=$Fidn;
				}else if ($FID == 14){
					$Fidn14=$Fidnx;
					$Fidh14=$Fidh;
					$Fidimg14=$Fidimg;
					$Fidnxx14=$Fidn;
				}else if ($FID == 15){
					$Fidn15=$Fidnx;
					$Fidh15=$Fidh;
					$Fidimg15=$Fidimg;
					$Fidnxx15=$Fidn;
				}else if ($FID == 16){
					$Fidn16=$Fidnx;
					$Fidh16=$Fidh;
					$Fidimg16=$Fidimg;
					$Fidnxx16=$Fidn;
				}else if ($FID == 17){
					$Fidn17=$Fidnx;
					$Fidh17=$Fidh;
					$Fidimg17=$Fidimg;
					$Fidnxx17=$Fidn;
				}else if ($FID == 18){
					$Fidn18=$Fidnx;
					$Fidh18=$Fidh;
					$Fidimg18=$Fidimg;
					$Fidnxx18=$Fidn;
				}else if ($FID == 19){
					$Fidn19=$Fidnx;
					$Fidh19=$Fidh;
					$Fidimg19=$Fidimg;
					$Fidnxx19=$Fidn;
				}else if ($FID == 20){
					$Fidn20=$Fidnx;
					$Fidh20=$Fidh;
					$Fidimg20=$Fidimg;
					$Fidnxx20=$Fidn;
				}else if ($FID == 21){
					$Fidn21=$Fidnx;
					$Fidh21=$Fidh;
					$Fidimg21=$Fidimg;
					$Fidnxx21=$Fidn;
				}else if ($FID == 22){
					$Fidn22=$Fidnx;
					$Fidh22=$Fidh;
					$Fidimg22=$Fidimg;
					$Fidnxx22=$Fidn;
				}else if ($FID == 23){
					$Fidn23=$Fidnx;
					$Fidh23=$Fidh;
					$Fidimg23=$Fidimg;
					$Fidnxx23=$Fidn;
				}else if ($FID == 24){
					$Fidn24=$Fidnx;
					$Fidh24=$Fidh;
					$Fidimg24=$Fidimg;
					$Fidnxx24=$Fidn;
				}else if ($FID == 25){
					$Fidn25=$Fidnx;
					$Fidh25=$Fidh;
					$Fidimg25=$Fidimg;
					$Fidnxx25=$Fidn;
				}
			}


	////
			$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
			$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
			$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
			$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
			$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;


$ZENLiBin=$Li1;


$ZENMsg=$Gamemsg;

/////////////////////////リーチの表現

$xy1=$Fidn01;
$xy2=$Fidn02;
$xy3=$Fidn03;
$xy4=$Fidn04;
$xy5=$Fidn05;
$xy6=$Fidn06;
$xy7=$Fidn07;
$xy8=$Fidn08;
$xy9=$Fidn09;
$xy10=$Fidn10;
$xy11=$Fidn11;
$xy12=$Fidn12;
$xy13=$Fidn13;
$xy14=$Fidn14;
$xy15=$Fidn15;
$xy16=$Fidn16;
$xy17=$Fidn17;
$xy18=$Fidn18;
$xy19=$Fidn19;
$xy20=$Fidn20;
$xy21=$Fidn21;
$xy22=$Fidn22;
$xy23=$Fidn23;
$xy24=$Fidn24;
$xy25=$Fidn25;


//オープン箇所のラインであとひとつの場合は、リーチとします
$rci1  = 1* $xy1 + 1*$xy2 + 1*$xy3 + 1*$xy4 + 1*$xy5;
$rci2  = 1* $xy6 + 1*$xy7 + 1*$xy8 + 1*$xy9 + 1*$xy10;
$rci3  = 1* $xy11 + 1*$xy12 + 1*$xy13 + 1*$xy14 + 1*$xy15;
$rci4  = 1* $xy16 + 1*$xy17 + 1*$xy18 + 1*$xy19 + 1*$xy20;
$rci5  = 1* $xy21 + 1*$xy22 + 1*$xy23 + 1*$xy24 + 1*$xy25;
$rci6  = 1* $xy1 + 1*$xy6 + 1*$xy11 + 1*$xy16 + 1*$xy21;
$rci7  = 1* $xy2 + 1*$xy7 + 1*$xy12 + 1*$xy17 + 1*$xy22;
$rci8  = 1* $xy3 + 1*$xy8 + 1*$xy13 + 1*$xy18 + 1*$xy23;
$rci9  = 1* $xy4 + 1*$xy9 + 1*$xy14 + 1*$xy19 + 1*$xy24;
$rci10  = 1* $xy5 + 1*$xy10 + 1*$xy15 + 1*$xy20 + 1*$xy25;
$rci11  = 1* $xy1 + 1*$xy7 + 1*$xy13 + 1*$xy19 + 1*$xy25;
$rci12  = 1* $xy21 + 1*$xy17 + 1*$xy13 + 1*$xy9 + 1*$xy5;



if ($rci1 >= 800){
	if ($xy1 <= 25) $xy1 = 1*$xy1  + 25;
	if ($xy2 <= 25) $xy2 = 1*$xy2  + 25;
	if ($xy3 <= 25) $xy3 = 1*$xy3  + 25;
	if ($xy4 <= 25) $xy4 = 1*$xy4  + 25;
	if ($xy5 <= 25) $xy5 = 1*$xy5  + 25;
}
if ($rci2 >= 800){
	if ($xy6 <= 25) $xy6 = 1*$xy6  + 25;
	if ($xy7 <= 25) $xy7 = 1*$xy7  + 25;
	if ($xy8 <= 25) $xy8 = 1*$xy8  + 25;
	if ($xy9 <= 25) $xy9 = 1*$xy9  + 25;
	if ($xy10 <= 25) $xy10 = 1*$xy10 + 25;
}
if ($rci3 >= 800){
	if ($xy11 <= 25) $xy11 = 1*$xy11 + 25;
	if ($xy12 <= 25) $xy12 = 1*$xy12 + 25;
	if ($xy13 <= 25) $xy13 = 1*$xy13 + 25;
	if ($xy14 <= 25) $xy14 = 1*$xy14 + 25;
	if ($xy15 <= 25) $xy15 = 1*$xy15 + 25;
}
if ($rci4 >= 800){
	if ($xy16 <= 25) $xy16 = 1*$xy16 + 25;
	if ($xy17 <= 25) $xy17 = 1*$xy17 + 25;
	if ($xy18 <= 25) $xy18 = 1*$xy18 + 25;
	if ($xy19 <= 25) $xy19 = 1*$xy19 + 25;
	if ($xy20 <= 25) $xy20 = 1*$xy20 + 25;
}
if ($rci5 >= 800){
	if ($xy21 <= 25) $xy21 = 1*$xy21 + 25;
	if ($xy22 <= 25) $xy22 = 1*$xy22 + 25;
	if ($xy23 <= 25) $xy23 = 1*$xy23 + 25;
	if ($xy24 <= 25) $xy24 = 1*$xy24 + 25;
	if ($xy25 <= 25) $xy25 = 1*$xy25 + 25;
}
if ($rci6 >= 800){
	if ($xy1 <= 25) $xy1 = 1*$xy1  + 25;
	if ($xy6 <= 25) $xy6 = 1*$xy6  + 25;
	if ($xy11 <= 25) $xy11 = 1*$xy11 + 25;
	if ($xy16 <= 25) $xy16 = 1*$xy16 + 25;
	if ($xy21 <= 25) $xy21 = 1*$xy21 + 25;
}
if ($rci7 >= 800){
	if ($xy2 <= 25) $xy2 = 1*$xy2  + 25;
	if ($xy7 <= 25) $xy7 = 1*$xy7  + 25;
	if ($xy12 <= 25) $xy12 = 1*$xy12 + 25;
	if ($xy17 <= 25) $xy17 = 1*$xy17 + 25;
	if ($xy22 <= 25) $xy22 = 1*$xy22 + 25;
}
if ($rci8 >= 800){
	if ($xy3 <= 25) $xy3 = 1*$xy3  + 25;

	if ($xy8 <= 25) $xy8 = 1*$xy8  + 25;
	if ($xy13 <= 25) $xy13 = 1*$xy13 + 25;
	if ($xy18 <= 25) $xy18 = 1*$xy18 + 25;
	if ($xy23 <= 25) $xy23 = 1*$xy23 + 25;
}
if ($rci9 >= 800){
	if ($xy4 <= 25) $xy4 = 1*$xy4  + 25;
	if ($xy9 <= 25) $xy9 = 1*$xy9  + 25;
	if ($xy14 <= 25) $xy14 = 1*$xy14 + 25;
	if ($xy19 <= 25) $xy19 = 1*$xy19 + 25;
	if ($xy24 <= 25) $xy24 = 1*$xy24 + 25;
}
if ($rci10 >=800 ){
	if ($xy5 <= 25) $xy5 = 1*$xy5  + 25;
	if ($xy10 <= 25) $xy10 = 1*$xy10 + 25;
	if ($xy15 <= 25) $xy15 = 1*$xy15 + 25;
	if ($xy20 <= 25) $xy20 = 1*$xy20 + 25;
	if ($xy25 <= 25) $xy25 = 1*$xy25 + 25;
}
if ($rci11 >= 800){
	if ($xy1 <= 25) $xy1 = 1*$xy1  + 25;
	if ($xy7 <= 25) $xy7 = 1*$xy7  + 25;
	if ($xy13 <= 25) $xy13 = 1*$xy13 + 25;
	if ($xy19 <= 25) $xy19 = 1*$xy19 + 25;
	if ($xy25 <= 25) $xy25 = 1*$xy25 + 25;
}
if ($rci12 >= 800){
	if ($xy21 <= 25) $xy21 = 1*$xy21 + 25;
	if ($xy17 <= 25) $xy17 = 1*$xy17 + 25;
	if ($xy13 <= 25) $xy13 = 1*$xy13 + 25;
	if ($xy9 <= 25) $xy9 = 1*$xy9  + 25;
	if ($xy5 <= 25) $xy5 = 1*$xy5  + 25;
}

/////////////////////////////////////////////////////////////////////////////
/////////////////////////////////////////////////////////////////////////////


if ($xy1>25 && $xy1<=50) $Fidimg01="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx01."_1.gif\" width=\"30\"/>";
if ($xy2>25 && $xy2<=50) $Fidimg02="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx02."_1.gif\" width=\"30\"/>";
if ($xy3>25 && $xy3<=50) $Fidimg03="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx03."_1.gif\" width=\"30\"/>";
if ($xy4>25 && $xy4<=50) $Fidimg04="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx04."_1.gif\" width=\"30\"/>";
if ($xy5>25 && $xy5<=50) $Fidimg05="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx05."_1.gif\" width=\"30\"/>";
if ($xy6>25 && $xy6<=50) $Fidimg06="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx06."_1.gif\" width=\"30\"/>";
if ($xy7>25 && $xy7<=50) $Fidimg07="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx07."_1.gif\" width=\"30\"/>";
if ($xy8>25 && $xy8<=50) $Fidimg08="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx08."_1.gif\" width=\"30\"/>";
if ($xy9>25 && $xy9<=50) $Fidimg09="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx09."_1.gif\" width=\"30\"/>";
if ($xy10>25 && $xy10<=50) $Fidimg10="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx10."_1.gif\" width=\"30\"/>";
if ($xy11>25 && $xy11<=50) $Fidimg11="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx11."_1.gif\" width=\"30\"/>";
if ($xy12>25 && $xy12<=50) $Fidimg12="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx12."_1.gif\" width=\"30\"/>";
if ($xy13>25 && $xy13<=50) $Fidimg13="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx13."_1.gif\" width=\"30\"/>";
if ($xy14>25 && $xy14<=50) $Fidimg14="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx14."_1.gif\" width=\"30\"/>";
if ($xy15>25 && $xy15<=50) $Fidimg15="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx15."_1.gif\" width=\"30\"/>";
if ($xy16>25 && $xy16<=50) $Fidimg16="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx16."_1.gif\" width=\"30\"/>";
if ($xy17>25 && $xy17<=50) $Fidimg17="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx17."_1.gif\" width=\"30\"/>";
if ($xy18>25 && $xy18<=50) $Fidimg18="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx18."_1.gif\" width=\"30\"/>";
if ($xy19>25 && $xy19<=50) $Fidimg19="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx19."_1.gif\" width=\"30\"/>";
if ($xy20>25 && $xy20<=50) $Fidimg20="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx20."_1.gif\" width=\"30\"/>";
if ($xy21>25 && $xy21<=50) $Fidimg21="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx21."_1.gif\" width=\"30\"/>";
if ($xy22>25 && $xy22<=50) $Fidimg22="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx22."_1.gif\" width=\"30\"/>";
if ($xy23>25 && $xy23<=50) $Fidimg23="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx23."_1.gif\" width=\"30\"/>";
if ($xy24>25 && $xy24<=50) $Fidimg24="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx24."_1.gif\" width=\"30\"/>";
if ($xy25>25 && $xy25<=50) $Fidimg25="<image src=\"smfimageanime/rsmfbingo_no_".$Fidnxx25."_1.gif\" width=\"30\"/>";



/////////////////////////////////////////////////////////////////////////////
/////////////////////////////////////////////////////////////////////////////

/////////////////////////リーチの表現

/////////////////////////ビンゴの表現

if ($rci1 >= 1000){
	$Fidimg01="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg02="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg03="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg04="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg05="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci2 >= 1000){
	$Fidimg06="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg07="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg08="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg09="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg10="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci3 >= 1000){
	$Fidimg11="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg12="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg14="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg15="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci4 >= 1000){
	$Fidimg16="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg17="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg18="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg19="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg20="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci5 >= 1000){
	$Fidimg21="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg22="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg23="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg24="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg25="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci6 >= 1000){
	$Fidimg01="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg06="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg11="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg16="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg21="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci7 >= 1000){
	$Fidimg02="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg07="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg12="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg17="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg22="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci8 >= 1000){
	$Fidimg03="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg08="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg18="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg23="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci9 >= 1000){
	$Fidimg04="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg09="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg14="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg19="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg24="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci10 >=1000 ){
	$Fidimg05="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg10="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg15="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg20="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg25="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci11 >= 1000){
	$Fidimg01="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg07="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg19="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg25="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}
if ($rci12 >= 1000){
	$Fidimg21="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg17="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg09="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
	$Fidimg05="<image src=\"smfimageanime/bsmfbingo_no_bingo_1.gif\" width=\"30\"/>";
}

/////////////////////////ビンゴの表現


$ZENTable .= "<table width=\"150\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg01."</td>\n";
$ZENTable .= "  <td>".$Fidimg02."</td>\n";
$ZENTable .= "  <td>".$Fidimg03."</td>\n";
$ZENTable .= "  <td>".$Fidimg04."</td>\n";
$ZENTable .= "  <td>".$Fidimg05."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg06."</td>\n";
$ZENTable .= "  <td>".$Fidimg07."</td>\n";
$ZENTable .= "  <td>".$Fidimg08."</td>\n";
$ZENTable .= "  <td>".$Fidimg09."</td>\n";
$ZENTable .= "  <td>".$Fidimg10."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg11."</td>\n";
$ZENTable .= "  <td>".$Fidimg12."</td>\n";
$ZENTable .= "  <td>".$Fidimg13."</td>\n";
$ZENTable .= "  <td>".$Fidimg14."</td>\n";
$ZENTable .= "  <td>".$Fidimg15."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg16."</td>\n";
$ZENTable .= "  <td>".$Fidimg17."</td>\n";
$ZENTable .= "  <td>".$Fidimg18."</td>\n";
$ZENTable .= "  <td>".$Fidimg19."</td>\n";
$ZENTable .= "  <td>".$Fidimg20."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg21."</td>\n";
$ZENTable .= "  <td>".$Fidimg22."</td>\n";
$ZENTable .= "  <td>".$Fidimg23."</td>\n";
$ZENTable .= "  <td>".$Fidimg24."</td>\n";
$ZENTable .= "  <td>".$Fidimg25."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= "</table>\n";


/////////////////// ビンゴの設定状況
		}


$ZENTable .= "  </td>\n";
//$ZENTable .= " </tr>\n";


/////////////このビンゴのラッキーライン情報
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

	//全１２ライン
	$Bingolinenam=$Fset4;


	$Fidimg01="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg02="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg03="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg04="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg05="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg06="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg07="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg08="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg09="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg10="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg11="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg12="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg14="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg15="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg16="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg17="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg18="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg19="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg20="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg21="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg22="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg23="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg24="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg25="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";



////ラッキーライン増設ここから
////ラッキーライン増設ここから
	if ($ZENKAILcline1 == 1 || $ZENKAILcline2 == 1 || $ZENKAILcline3 == 1 || $ZENKAILcline4 == 1){
	//ビンゴ！
		$Bingonolc01=1;
		$Fidn01=200;
		$Fidn02=200;
		$Fidn03=200;
		$Fidn04=200;
		$Fidn05=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg02="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg03="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg04="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 2 || $ZENKAILcline2 == 2 || $ZENKAILcline3 == 2 || $ZENKAILcline4 == 2){
	//ビンゴ！
		$Bingonolc02=1;
		$Fidn06=200;
		$Fidn07=200;
		$Fidn08=200;
		$Fidn09=200;
		$Fidn10=200;
		$Fidimg06="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg08="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg10="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 3 || $ZENKAILcline2 == 3 || $ZENKAILcline3 == 3 || $ZENKAILcline4 == 3){
	//ビンゴ！
		$Bingonolc03=1;
		$Fidn11=200;
		$Fidn12=200;
		$Fidn13=200;
		$Fidn14=200;
		$Fidn15=200;
		$Fidimg11="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg12="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg14="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg15="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 4 || $ZENKAILcline2 == 4 || $ZENKAILcline3 == 4 || $ZENKAILcline4 == 4){
	//ビンゴ！
		$Bingonolc04=1;
		$Fidn16=200;
		$Fidn17=200;
		$Fidn18=200;
		$Fidn19=200;
		$Fidn20=200;
		$Fidimg16="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg18="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg20="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 5 || $ZENKAILcline2 == 5 || $ZENKAILcline3 == 5 || $ZENKAILcline4 == 5){
	//ビンゴ！
		$Bingonolc05=1;
		$Fidn21=200;
		$Fidn22=200;
		$Fidn23=200;
		$Fidn24=200;
		$Fidn25=200;
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg22="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg23="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg24="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 6 || $ZENKAILcline2 == 6 || $ZENKAILcline3 == 6 || $ZENKAILcline4 == 6){
	//ビンゴ！
		$Bingonolc06=1;
		$Fidn01=200;
		$Fidn06=200;
		$Fidn11=200;
		$Fidn16=200;
		$Fidn21=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg06="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg11="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg16="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 7 || $ZENKAILcline2 == 7 || $ZENKAILcline3 == 7 || $ZENKAILcline4 == 7){
	//ビンゴ！
		$Bingonolc07=1;
		$Fidn02=200;
		$Fidn07=200;
		$Fidn12=200;
		$Fidn17=200;
		$Fidn22=200;
		$Fidimg02="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg12="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg22="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 8 || $ZENKAILcline2 == 8 || $ZENKAILcline3 == 8 || $ZENKAILcline4 == 8){
	//ビンゴ！
		$Bingonolc08=1;
		$Fidn03=200;
		$Fidn08=200;
		$Fidn13=200;
		$Fidn18=200;
		$Fidn23=200;
		$Fidimg03="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg08="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg18="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg23="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 9 || $ZENKAILcline2 == 9 || $ZENKAILcline3 == 9 || $ZENKAILcline4 == 9){
	//ビンゴ！
		$Bingonolc09=1;
		$Fidn04=200;
		$Fidn09=200;
		$Fidn14=200;
		$Fidn19=200;
		$Fidn24=200;
		$Fidimg04="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg14="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg24="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 10 || $ZENKAILcline2 == 10 || $ZENKAILcline3 == 10 || $ZENKAILcline4 == 10){
	//ビンゴ！
		$Bingonolc10=1;
		$Fidn05=200;
		$Fidn10=200;
		$Fidn15=200;
		$Fidn20=200;
		$Fidn25=200;
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg10="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg15="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg20="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 11 || $ZENKAILcline2 == 11 || $ZENKAILcline3 == 11 || $ZENKAILcline4 == 11){
	//ビンゴ！
		$Bingonolc11=1;
		$Fidn01=200;
		$Fidn07=200;
		$Fidn13=200;
		$Fidn19=200;
		$Fidn25=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($ZENKAILcline1 == 12 || $ZENKAILcline2 == 12 || $ZENKAILcline3 == 12 || $ZENKAILcline4 == 12){
	//ビンゴ！
		$Bingonolc12=1;
		$Fidn21=200;
		$Fidn17=200;
		$Fidn13=200;
		$Fidn09=200;
		$Fidn05=200;
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}



////ラッキーライン増設ここまで


////
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;

$ZENLiLc=$Li1;


//$ZENTable .= " <tr>\n";
$ZENTable .= "  <td width=\"160\">\n";

$ZENTable .= "<table width=\"150\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg01."</td>\n";
$ZENTable .= "  <td>".$Fidimg02."</td>\n";
$ZENTable .= "  <td>".$Fidimg03."</td>\n";
$ZENTable .= "  <td>".$Fidimg04."</td>\n";
$ZENTable .= "  <td>".$Fidimg05."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg06."</td>\n";
$ZENTable .= "  <td>".$Fidimg07."</td>\n";
$ZENTable .= "  <td>".$Fidimg08."</td>\n";
$ZENTable .= "  <td>".$Fidimg09."</td>\n";
$ZENTable .= "  <td>".$Fidimg10."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg11."</td>\n";
$ZENTable .= "  <td>".$Fidimg12."</td>\n";
$ZENTable .= "  <td>".$Fidimg13."</td>\n";
$ZENTable .= "  <td>".$Fidimg14."</td>\n";
$ZENTable .= "  <td>".$Fidimg15."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg16."</td>\n";
$ZENTable .= "  <td>".$Fidimg17."</td>\n";
$ZENTable .= "  <td>".$Fidimg18."</td>\n";
$ZENTable .= "  <td>".$Fidimg19."</td>\n";
$ZENTable .= "  <td>".$Fidimg20."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= " <tr>\n";
$ZENTable .= "  <td>".$Fidimg21."</td>\n";
$ZENTable .= "  <td>".$Fidimg22."</td>\n";
$ZENTable .= "  <td>".$Fidimg23."</td>\n";
$ZENTable .= "  <td>".$Fidimg24."</td>\n";
$ZENTable .= "  <td>".$Fidimg25."</td>\n";
$ZENTable .= " </tr>\n";
$ZENTable .= "</table>\n";
$ZENTable .= "  </td>\n";
$ZENTable .= " </tr>\n";


//$ZENTable .= "  </td>\n";
//$ZENTable .= " </tr>\n";
$ZENTable .= "</table>\n";


$ZENTable = $ZENMsg."<br>\n".$ZENTable;


/////////////このビンゴのラッキーライン情報

////////////////////////////////////////////
//////
////// これから参加するビンゴの方
//////
///////////////////////////////////////////


$KONTable .= "<table width=\"320\">\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td width=\"160\">\n";
$KONTable .= "<image src=\"smfimage/smfbcard.png\" />\n";
$KONTable .= "  </td>\n";
$KONTable .= "  <td width=\"160\">\n";
$KONTable .= "<image src=\"smfimage/smfbclhead.png\" />\n";
$KONTable .= "  </td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td width=\"160\">\n";


		$PistrBINGOID = $BingoID;
		$PistrMEMBID = $MembID;
		SQL_CHK_RGM3440_BINGOIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		//レースは、行われていない

			$Gamemsg .= $BingoID."回 参加可能\。<br>\n";
			$KONMsg=$BingoID."回 参加可能\。<br>\n";

			$KONTBMsg .= "<font size=\"3\"><b>七福神のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
			$KONTBMsg .= "<font size=\"3\"><b>「参加する」をタッチして、参加手続きすることが可能\です。</b></font><br>\n";
			$KONTable .= $KONTBMsg."\n";

		}else{

			$Gamemsg .= $BingoID."回 参加済み。<br>\n";
			$KONMsg=$BingoID."回 参加済み。<br>\n";


/////////////////// ビンゴの設定状況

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

					$Fidimg="<image src=\"smfimage/smfbingo_no_".$Fidn."_1.png\" width=\"30\"/>";

				}else{
				//オープン
					$Fidnx=200; 
					$Fidnopenx=$Fset4; 
					////$Fidnxximg=$Fset4;

					$Fidimg="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";

				}

				//ビンゴカードのオープン状況を作成します。
				if ($FID == 1){
					$Fidn01=$Fidnx;
					$Fidh01=$Fidh;
					$Fidimg01=$Fidimg;
				}else if ($FID == 2){
					$Fidn02=$Fidnx;
					$Fidh02=$Fidh;
					$Fidimg02=$Fidimg;
				}else if ($FID == 3){
					$Fidn03=$Fidnx;
					$Fidh03=$Fidh;
					$Fidimg03=$Fidimg;
				}else if ($FID == 4){
					$Fidn04=$Fidnx;
					$Fidh04=$Fidh;
					$Fidimg04=$Fidimg;
				}else if ($FID == 5){
					$Fidn05=$Fidnx;
					$Fidh05=$Fidh;
					$Fidimg05=$Fidimg;
				}else if ($FID == 6){
					$Fidn06=$Fidnx;
					$Fidh06=$Fidh;
					$Fidimg06=$Fidimg;
				}else if ($FID == 7){
					$Fidn07=$Fidnx;
					$Fidh07=$Fidh;
					$Fidimg07=$Fidimg;
				}else if ($FID == 8){
					$Fidn08=$Fidnx;
					$Fidh08=$Fidh;
					$Fidimg08=$Fidimg;
				}else if ($FID == 9){
					$Fidn09=$Fidnx;
					$Fidh09=$Fidh;
					$Fidimg09=$Fidimg;
				}else if ($FID == 10){
					$Fidn10=$Fidnx;
					$Fidh10=$Fidh;
					$Fidimg10=$Fidimg;
				}else if ($FID == 11){
					$Fidn11=$Fidnx;
					$Fidh11=$Fidh;
					$Fidimg11=$Fidimg;
				}else if ($FID == 12){
					$Fidn12=$Fidnx;
					$Fidh12=$Fidh;
					$Fidimg12=$Fidimg;
				}else if ($FID == 13){
					$Fidn13=$Fidnx;
					$Fidh13=$Fidh;
					$Fidimg13=$Fidimg;
				}else if ($FID == 14){
					$Fidn14=$Fidnx;
					$Fidh14=$Fidh;
					$Fidimg14=$Fidimg;
				}else if ($FID == 15){
					$Fidn15=$Fidnx;
					$Fidh15=$Fidh;
					$Fidimg15=$Fidimg;
				}else if ($FID == 16){
					$Fidn16=$Fidnx;
					$Fidh16=$Fidh;
					$Fidimg16=$Fidimg;
				}else if ($FID == 17){
					$Fidn17=$Fidnx;
					$Fidh17=$Fidh;
					$Fidimg17=$Fidimg;
				}else if ($FID == 18){
					$Fidn18=$Fidnx;
					$Fidh18=$Fidh;
					$Fidimg18=$Fidimg;
				}else if ($FID == 19){
					$Fidn19=$Fidnx;
					$Fidh19=$Fidh;
					$Fidimg19=$Fidimg;
				}else if ($FID == 20){
					$Fidn20=$Fidnx;
					$Fidh20=$Fidh;
					$Fidimg20=$Fidimg;
				}else if ($FID == 21){
					$Fidn21=$Fidnx;
					$Fidh21=$Fidh;
					$Fidimg21=$Fidimg;
				}else if ($FID == 22){
					$Fidn22=$Fidnx;
					$Fidh22=$Fidh;
					$Fidimg22=$Fidimg;
				}else if ($FID == 23){
					$Fidn23=$Fidnx;
					$Fidh23=$Fidh;
					$Fidimg23=$Fidimg;
				}else if ($FID == 24){
					$Fidn24=$Fidnx;
					$Fidh24=$Fidh;
					$Fidimg24=$Fidimg;
				}else if ($FID == 25){
					$Fidn25=$Fidnx;
					$Fidh25=$Fidh;
					$Fidimg25=$Fidimg;
				}
			}




	////
			$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
			$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
			$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
			$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
			$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;

$KONLiBin=$Li1;


$KONTable .= "<table width=\"150\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg01."</td>\n";
$KONTable .= "  <td>".$Fidimg02."</td>\n";
$KONTable .= "  <td>".$Fidimg03."</td>\n";
$KONTable .= "  <td>".$Fidimg04."</td>\n";
$KONTable .= "  <td>".$Fidimg05."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg06."</td>\n";
$KONTable .= "  <td>".$Fidimg07."</td>\n";
$KONTable .= "  <td>".$Fidimg08."</td>\n";
$KONTable .= "  <td>".$Fidimg09."</td>\n";
$KONTable .= "  <td>".$Fidimg10."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg11."</td>\n";
$KONTable .= "  <td>".$Fidimg12."</td>\n";
$KONTable .= "  <td>".$Fidimg13."</td>\n";
$KONTable .= "  <td>".$Fidimg14."</td>\n";
$KONTable .= "  <td>".$Fidimg15."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg16."</td>\n";
$KONTable .= "  <td>".$Fidimg17."</td>\n";
$KONTable .= "  <td>".$Fidimg18."</td>\n";
$KONTable .= "  <td>".$Fidimg19."</td>\n";
$KONTable .= "  <td>".$Fidimg20."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg21."</td>\n";
$KONTable .= "  <td>".$Fidimg22."</td>\n";
$KONTable .= "  <td>".$Fidimg23."</td>\n";
$KONTable .= "  <td>".$Fidimg24."</td>\n";
$KONTable .= "  <td>".$Fidimg25."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= "</table>\n";

/////////////////// ビンゴの設定状況


		}

	}
/////////////このビンゴのラッキーライン情報


$KONTable .= "  </td>\n";
//$KONTable .= " </tr>\n";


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


	//全１２ライン
	$Bingolinenam=$Fset4;

	$Fidimg01="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg02="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg03="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg04="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg05="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg06="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg07="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg08="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg09="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg10="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg11="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg12="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg13="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg14="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg15="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg16="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg17="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg18="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg19="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg20="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg21="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg22="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg23="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg24="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";
	$Fidimg25="<image src=\"smfimage/smfbingo_no_sp_1.png\" width=\"30\"/>";

////ラッキーライン増設ここから
	if ($Lcline1 == 1 || $Lcline2 == 1 || $Lcline3 == 1 || $Lcline4 == 1){
	//ビンゴ！
		$Bingonolc01=1;
		$Fidn01=200;
		$Fidn02=200;
		$Fidn03=200;
		$Fidn04=200;
		$Fidn05=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg02="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg03="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg04="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 2 || $Lcline2 == 2 || $Lcline3 == 2 || $Lcline4 == 2){
	//ビンゴ！
		$Bingonolc02=1;
		$Fidn06=200;
		$Fidn07=200;
		$Fidn08=200;
		$Fidn09=200;
		$Fidn10=200;
		$Fidimg06="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg08="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg10="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 3 || $Lcline2 == 3 || $Lcline3 == 3 || $Lcline4 == 3){
	//ビンゴ！
		$Bingonolc03=1;
		$Fidn11=200;
		$Fidn12=200;
		$Fidn13=200;
		$Fidn14=200;
		$Fidn15=200;
		$Fidimg11="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg12="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg14="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg15="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 4 || $Lcline2 == 4 || $Lcline3 == 4 || $Lcline4 == 4){
	//ビンゴ！
		$Bingonolc04=1;
		$Fidn16=200;
		$Fidn17=200;
		$Fidn18=200;
		$Fidn19=200;
		$Fidn20=200;
		$Fidimg16="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg18="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg20="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 5 || $Lcline2 == 5 || $Lcline3 == 5 || $Lcline4 == 5){
	//ビンゴ！
		$Bingonolc05=1;
		$Fidn21=200;
		$Fidn22=200;
		$Fidn23=200;
		$Fidn24=200;
		$Fidn25=200;
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg22="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg23="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg24="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 6 || $Lcline2 == 6 || $Lcline3 == 6 || $Lcline4 == 6){
	//ビンゴ！
		$Bingonolc06=1;
		$Fidn01=200;
		$Fidn06=200;
		$Fidn11=200;
		$Fidn16=200;
		$Fidn21=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg06="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg11="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg16="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 7 || $Lcline2 == 7 || $Lcline3 == 7 || $Lcline4 == 7){
	//ビンゴ！
		$Bingonolc07=1;
		$Fidn02=200;
		$Fidn07=200;
		$Fidn12=200;
		$Fidn17=200;
		$Fidn22=200;
		$Fidimg02="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg12="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg22="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 8 || $Lcline2 == 8 || $Lcline3 == 8 || $Lcline4 == 8){
	//ビンゴ！
		$Bingonolc08=1;
		$Fidn03=200;
		$Fidn08=200;
		$Fidn13=200;
		$Fidn18=200;
		$Fidn23=200;
		$Fidimg03="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg08="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg18="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg23="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 9 || $Lcline2 == 9 || $Lcline3 == 9 || $Lcline4 == 9){
	//ビンゴ！
		$Bingonolc09=1;
		$Fidn04=200;
		$Fidn09=200;
		$Fidn14=200;
		$Fidn19=200;
		$Fidn24=200;
		$Fidimg04="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg14="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg24="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 10 || $Lcline2 == 10 || $Lcline3 == 10 || $Lcline4 == 10){
	//ビンゴ！
		$Bingonolc10=1;
		$Fidn05=200;
		$Fidn10=200;
		$Fidn15=200;
		$Fidn20=200;
		$Fidn25=200;
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg10="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg15="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg20="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 11 || $Lcline2 == 11 || $Lcline3 == 11 || $Lcline4 == 11){
	//ビンゴ！
		$Bingonolc11=1;
		$Fidn01=200;
		$Fidn07=200;
		$Fidn13=200;
		$Fidn19=200;
		$Fidn25=200;
		$Fidimg01="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg07="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg19="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg25="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}
	if ($Lcline1 == 12 || $Lcline2 == 12 || $Lcline3 == 12 || $Lcline4 == 12){
	//ビンゴ！
		$Bingonolc12=1;
		$Fidn21=200;
		$Fidn17=200;
		$Fidn13=200;
		$Fidn09=200;
		$Fidn05=200;
		$Fidimg21="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg17="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg13="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg09="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
		$Fidimg05="<image src=\"smfimage/smfbingo_no_open_1.png\" width=\"30\"/>";
	}



////ラッキーライン増設ここまで

////
		$Li1  = "xy1=".$Fidn01."&amp;xy2=".$Fidn02."&amp;xy3=".$Fidn03."&amp;xy4=".$Fidn04."&amp;xy5=".$Fidn05;
		$Li1 .= "&amp;xy6=".$Fidn06."&amp;xy7=".$Fidn07."&amp;xy8=".$Fidn08."&amp;xy9=".$Fidn09."&amp;xy10=".$Fidn10;
		$Li1 .= "&amp;xy11=".$Fidn11."&amp;xy12=".$Fidn12."&amp;xy13=".$Fidn13."&amp;xy14=".$Fidn14."&amp;xy15=".$Fidn15;
		$Li1 .= "&amp;xy16=".$Fidn16."&amp;xy17=".$Fidn17."&amp;xy18=".$Fidn18."&amp;xy19=".$Fidn19."&amp;xy20=".$Fidn20;
		$Li1 .= "&amp;xy21=".$Fidn21."&amp;xy22=".$Fidn22."&amp;xy23=".$Fidn23."&amp;xy24=".$Fidn24."&amp;xy25=".$Fidn25;

$KONLiLc=$Li1;

//$KONTable .= " <tr>\n";
$KONTable .= "  <td width=\"160\">\n";

$KONTable .= "<table width=\"150\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg01."</td>\n";
$KONTable .= "  <td>".$Fidimg02."</td>\n";
$KONTable .= "  <td>".$Fidimg03."</td>\n";
$KONTable .= "  <td>".$Fidimg04."</td>\n";
$KONTable .= "  <td>".$Fidimg05."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg06."</td>\n";
$KONTable .= "  <td>".$Fidimg07."</td>\n";
$KONTable .= "  <td>".$Fidimg08."</td>\n";
$KONTable .= "  <td>".$Fidimg09."</td>\n";
$KONTable .= "  <td>".$Fidimg10."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg11."</td>\n";
$KONTable .= "  <td>".$Fidimg12."</td>\n";
$KONTable .= "  <td>".$Fidimg13."</td>\n";
$KONTable .= "  <td>".$Fidimg14."</td>\n";
$KONTable .= "  <td>".$Fidimg15."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg16."</td>\n";
$KONTable .= "  <td>".$Fidimg17."</td>\n";
$KONTable .= "  <td>".$Fidimg18."</td>\n";
$KONTable .= "  <td>".$Fidimg19."</td>\n";
$KONTable .= "  <td>".$Fidimg20."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= " <tr>\n";
$KONTable .= "  <td>".$Fidimg21."</td>\n";
$KONTable .= "  <td>".$Fidimg22."</td>\n";
$KONTable .= "  <td>".$Fidimg23."</td>\n";
$KONTable .= "  <td>".$Fidimg24."</td>\n";
$KONTable .= "  <td>".$Fidimg25."</td>\n";
$KONTable .= " </tr>\n";
$KONTable .= "</table>\n";
$KONTable .= "  </td>\n";
$KONTable .= " </tr>\n";


$KONTable .= "  </td>\n";
$KONTable .= " </tr>\n";
$KONTable .= "</table>\n";

$KONTable = $KONMsg."<br>\n".$KONTable;

/////////////このビンゴのラッキーライン情報



//カスタム
//有利なビンゴオプションの表示
//
//if ($_SESSION['SV2']==1 ){
//	$Coinhatudo = 5;
//}
if ($SecureSv2==1 ){
	$Coinhatudo = 5;
}


$KONYokokutable = '';

//$YOKOKUFidimg="<image src=\"smfimage/smfbingo_no_".$Fidn."_1.png\" width=\"30\"/>";
$YOKOKUFidimg01="<image src=\"smfimage/smfbingo_no_".substr($TyusenF1+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg02="<image src=\"smfimage/smfbingo_no_".substr($TyusenF2+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg03="<image src=\"smfimage/smfbingo_no_".substr($TyusenF3+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg04="<image src=\"smfimage/smfbingo_no_".substr($TyusenF4+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg05="<image src=\"smfimage/smfbingo_no_".substr($TyusenF5+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg06="<image src=\"smfimage/smfbingo_no_".substr($TyusenF6+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg07="<image src=\"smfimage/smfbingo_no_".substr($TyusenF7+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg08="<image src=\"smfimage/smfbingo_no_".substr($TyusenF8+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg09="<image src=\"smfimage/smfbingo_no_".substr($TyusenF9+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg10="<image src=\"smfimage/smfbingo_no_".substr($TyusenF10+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg11="<image src=\"smfimage/smfbingo_no_".substr($TyusenF11+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg12="<image src=\"smfimage/smfbingo_no_".substr($TyusenF12+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg13="<image src=\"smfimage/smfbingo_no_".substr($TyusenF13+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg14="<image src=\"smfimage/smfbingo_no_".substr($TyusenF14+100,1,2)."_1.png\" width=\"30\"/>";
$YOKOKUFidimg15="<image src=\"smfimage/smfbingo_no_".substr($TyusenF15+100,1,2)."_1.png\" width=\"30\"/>";

//今回の抽選番号をお知らせする機能
	if ($Coinhatudo == 4){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";

		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";

	}
	if ($Coinhatudo == 5){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";

		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;
		$KONYokokutable .= $YOKOKUFidimg05;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";

	}
	if ($Coinhatudo == 6){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";

		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;
		$KONYokokutable .= $YOKOKUFidimg05;
		$KONYokokutable .= $YOKOKUFidimg06;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";

	}
	if ($Coinhatudo == 7){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";

		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;
		$KONYokokutable .= $YOKOKUFidimg05;
		$KONYokokutable .= $YOKOKUFidimg06;
		$KONYokokutable .= $YOKOKUFidimg07;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";

	}
	if ($Coinhatudo == 12){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";


		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;
		$KONYokokutable .= $YOKOKUFidimg05;
		$KONYokokutable .= $YOKOKUFidimg06;
		$KONYokokutable .= $YOKOKUFidimg07;

		$KONYokokutable .= "<br>\n";

		$KONYokokutable .= $YOKOKUFidimg08;
		$KONYokokutable .= $YOKOKUFidimg09;
		$KONYokokutable .= $YOKOKUFidimg10;
		$KONYokokutable .= $YOKOKUFidimg11;
		$KONYokokutable .= $YOKOKUFidimg12;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";


	}

	if ($Coinhatudo == 15){
		$KONYokokutable .= "$Ksanmsg<br>\n";
		$KONYokokutable .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";


		$KONYokokutable .= $YOKOKUFidimg01;
		$KONYokokutable .= $YOKOKUFidimg02;
		$KONYokokutable .= $YOKOKUFidimg03;
		$KONYokokutable .= $YOKOKUFidimg04;
		$KONYokokutable .= $YOKOKUFidimg05;
		$KONYokokutable .= $YOKOKUFidimg06;
		$KONYokokutable .= $YOKOKUFidimg07;

		$KONYokokutable .= "<br>\n";

		$KONYokokutable .= $YOKOKUFidimg08;
		$KONYokokutable .= $YOKOKUFidimg09;
		$KONYokokutable .= $YOKOKUFidimg10;
		$KONYokokutable .= $YOKOKUFidimg11;
		$KONYokokutable .= $YOKOKUFidimg12;
		$KONYokokutable .= $YOKOKUFidimg13;
		$KONYokokutable .= $YOKOKUFidimg14;

		$KONYokokutable .= "<br>\n";

		$KONYokokutable .= $YOKOKUFidimg15;

		$KONYokokutable .= "<br>\n";
		//$KONYokokutable .= "$TyusenF1 <br>\n";
		$KONYokokutable .= "<br>\n";

	}


?>
