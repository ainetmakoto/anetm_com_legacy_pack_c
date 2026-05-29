<?php
//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

//ランキングプログラム

$htmlbody = '';


//送られてきた、端末ＩＤとプラットフォームが登録されているかをまず、調べます。
$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;

//ダウンロードカウンタをプラス１
SQL_UPD_DCM6010_MEMBSCRDOWNLOADCNTADD($PiobjDCMDB_Database);


$PistrTANCD = $Dltancd;
$PistrPRATFROM = $Dlpratfrom;
$PistrFILENAME = $Filename;

//ダウンロードカウンタをプラス１
SQL_UPD_DCM6012_MEMBDOWNLOADCNTADD($PiobjDCMDB_Database);




$htmldatas = "OK\nAcval $Acval";

echo $htmldatas;



?>
