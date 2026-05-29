<?php
//sc=chk_quizdata
//クイズデータを取得する

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3410.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3440.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8120.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8020.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8080.php");

//本日のクイズ５問デフォルト表示
//最新クイズボタンからも呼ばれる

$QUIZCON='';

	$QUIZCON .= "問題をタッチするとテストが開始できます。さあ、あなたの実力は・・・<br>\n";



##掲載開始日付で取得することとなりました。
	$StrymdsY=$year;
	$StrymdsM=$mon;
	$StrymdsM--;
	if ($StrymdsM<1){
		$StrymdsM=12;
		$StrymdsY--;
	}
	$StrymdsY=substr($StrymdsY+10000,1,4);
	$StrymdsM=substr($StrymdsM+100,1,2);

	##$Strymds=$StrymdsY.$StrymdsM.'23';
	$Strymds=$StrymdsY.$StrymdsM.'01';

	$PistrSTRYMDS=$Strymds;
	$PistrSTRYMD=$Trkymd;
##	SQL_CHK_8020_STRYMDDESC20();
//	SQL_CHK_8120_STRYMDDESC20();

	//SQL_CHK_WEB8120_STRYMDDESC20($PiobjRDB_Database);
	$PistrKENSAK = " STRYMD>= '".$PistrSTRYMDS."'";
	$PistrKENSAK.= " and STRYMD <= '".$PistrSTRYMD."'";
	$PistrGROUPBY='';
	$PistrORDERBY=" STRYMD desc ";
	$PistrLIMIT=' 20 ';
	SQL_CHK_WEB8120_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';


	$sthm = $sth;

	$r=0;

	if ($intRet == 0){
	}else{


		$QUIZCON .= "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		$QUIZCON .= " <tr> \n";
		$QUIZCON .= " <td align=center bgcolor=#9966FF width=\"20%\"> \n";
		$QUIZCON .= " <font size=\"3\" color=#FFFFFF><b>分類 </b></font>\n";
		$QUIZCON .= " </td> \n";
		$QUIZCON .= " <td align=center bgcolor=#9966FF width=\"80%\"> \n";
		$QUIZCON .= " <font size=\"3\" color=#FFFFFF><b>問題 </b></font>\n";
		$QUIZCON .= " </td> \n";
		$QUIZCON .= " </tr> \n";

		while($ref = mysql_fetch_array($sthm)) {

	        	$MonsyuID = $ref['MONSYUID'];
	        	$MakmembID = $ref['MAKMEMBID'];

			//$PistrMAKMEMBID=$MakmembID;
			//$PistrMONSYUID=$MonsyuID;
			//SQL_CHK_WEB8020_MONSYUIDMAKMEMBID($PiobjRDB_Database);
			$PistrKENSAK = " MAKMEMBID = '".$MakmembID."'";
			$PistrKENSAK.= " and MONSYUID = '".$MonsyuID."'";
			$PistrGROUPBY='';
			$PistrORDERBY="";
			$PistrLIMIT='';
			SQL_CHK_WEB8020_ALLKENSAK($PiobjRDB_Database);
			$PistrKENSAK='';
			$PistrGROUPBY='';
			$PistrORDERBY='';
			$PistrLIMIT='';
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);
		        	$Monsyunam = $ref['MONSYUNAM'];
		        	$SbtID = $ref['SBTID'];
		        	$SecID = $ref['SECID'];
		        	//$Secnam = $ref['SECNAM'];
		        	$Monsyumemo = $ref['MONSYUMEMO'];
		        	$Allpoint = $ref['ALLPOINT'];
		        	$Maxrec = $ref['MAXREC'];


				$TRYMS = $MonsyuID.$MakmembID;



				$r++;
				if ($r>5){
					break;
				}


				$PistrMAKMEMBID=$MakmembID;
				$PistrMONSYUID=$MonsyuID;
				//$PistrKENSAK = " MAKMEMBID = '".$MakmembID."'";
				//$PistrKENSAK.= " and MONSYUID = '".$MonsyuID."'";
				//$PistrGROUPBY='';
				//$PistrORDERBY="";
				//$PistrLIMIT='';
				SQL_CHK_WEB8080_MONSYUIDMAKMEMBID($PiobjRDB_Database);
				//SQL_CHK_WEB8080_ALLKENSAK($PiobjRDB_Database);
				//$PistrKENSAK='';
				//$PistrGROUPBY='';
				//$PistrORDERBY='';
				//$PistrLIMIT='';
				if ($intRet == 0){
			        	$Questext = '';
				}else {

					while($ref = mysql_fetch_array($sth)) {
				        	$MonsyuID = $ref['MONSYUID'];
				        	$MakmembID = $ref['MAKMEMBID'];
				        	$QuesID = $ref['QUESID'];
				        	$Questext = $ref['QUESTEXT'];
				        	$SelID = $ref['SELID'];
				        	$Seltext = $ref['SELTEXT'];

				        	$Queskst = $ref['QUESKST'];
					}

				}



				$QUIZCON .= " <tr height=\"50\"> \n";
				$QUIZCON .= " <td bgcolor=\"$Mbgcolor\" > \n";
				$QUIZCON .= " <font color=\"$MFfont\" size=\"3\"><b> $Monsyunam </b></font>\n";
				$QUIZCON .= " </td> \n";
				$QUIZCON .= " <td> \n";
				##$QUIZCON .= "<a href=\"$PCCGINAME_00?SC=W&AC=$TRYMS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\">$Questext</font></a>\n";
				$QUIZCON .= "<a href=\"".$PCPHPNAME_00."?SC=w&AC=$TRYMS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\">$Questext</font></a>\n";
				$QUIZCON .= " </td> \n";

				$QUIZCON .= " </tr> \n";

			}



		}


		$QUIZCON .= "</table> \n";

	}


	$QUIZCON .= "<br>\n";
	$QUIZCON .= "<font size=\"2\"><b>クイズにご回答いただくと、ランキング懸賞の入賞に必要なＧＰが加算されます。</b></font><br>\n";
	$QUIZCON .= "<font size=\"2\"><b>参加ＧＰ： $PCWEB_SAN GP</b></font><br>\n";
	$QUIZCON .= "<font size=\"2\"><b>正解ＧＰ： $PCWEB_SEI GP</b></font><br>\n";
	$QUIZCON .= "<font size=\"2\"><b>クイズに正解しなくとも参加ＧＰは加算されます。</b></font><br>\n";

	$QUIZCON .= "<br>\n";
	$QUIZCON .= "※問題は、最新から最大５件まで表\示しています。月間で解ける問題は、最大で３５問までです。一度解いた問題は解く事が出来ません。<br>また、問題は連日更新しています！お見逃し無く！<br>\n";
	$QUIZCON .= "<br>\n";

?>
