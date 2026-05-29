<?php
//sc=dsp_usernameupd
//アプリ処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS8010.php");

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6011.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7010.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7011.php");

$htmlbody='';
$htmlbodylist='';

//if (strlen($SUID)>=29){

	$PistrKENSAK="";
	$PistrKENSAK .= " TANID = '$tanid'";
	SQL_CHK_TSS6011_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){
		$htmlbody .="ret=ng\n";

	}else{

		//あれば、
		//$htmlbody .= "ret=ok\n";


		$sthTSS6011 = $sth;


		while($refTSS6011 = mysql_fetch_array($sthTSS6011)) {

			$Grpid = $refTSS6011['GRPID'];


			$PistrKENSAK="";
			$PistrKENSAK .= " GRPID = '$Grpid'";
			SQL_CHK_TSS7010_ALLKENSAK($PiobjT2SDB_Database);
			if ($intRet ==0){
			}else{


				$sthTSS7010 = $sth;


				while($refTSS7010 = mysql_fetch_array($sthTSS7010)) {

					$Grpid = $refTSS7010['GRPID'];


					$PistrKENSAK="";
					$PistrKENSAK .= " GRPID = '$Grpid'";
					SQL_CHK_TSS7011_ALLKENSAK($PiobjT2SDB_Database);
					if ($intRet ==0){
					}else{


						$sthTSS7011 = $sth;

	
						while($refTSS7011 = mysql_fetch_array($sthTSS7011)) {

							$Appid = $refTSS7011['APPID'];


							$PistrKENSAK="";
							$PistrKENSAK .= " APPID = '$Appid'";
							SQL_CHK_TSS8010_ALLKENSAK($PiobjT2SDB_Database);
							if ($intRet ==0){

							}else{

								$sthTSS8010 = $sth;

								$refTSS8010 = mysql_fetch_array($sthTSS8010);

								$Apppkgname = $refTSS8010['APPPKGNAME'];
								$Appver = $refTSS8010['APPVER'];

								$htmlbodylist .= "$Apppkgname=$Appver\n";


							}

						}
					}

				}



			}


		}

		//あれば、
		if (strlen($htmlbodylist)>0){
			$htmlbody .= "ret=ok\n";
			$htmlbody .= $htmlbodylist;
		}else{

			$htmlbody .= "ret=ng\n";
		}						


	}

//}else{

	//エラー
//	exit;

//}


$htmldatas = '';


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
