<?php
//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

//ランキングプログラム

//更新許可コードの発行です。

$htmlbody = '';


//送られてきた、端末ＩＤとプラットフォームが登録されているかをまず、調べます。


$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;


$PistrKENSAK = "";
$PistrGROUPBY = "";
$PistrORDERBY = "";
$PistrLIMIT = "";
SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
$PistrKENSAK = "";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
if ($intRet ==0){

	$Nowrank = -1;

	$Hname = "";

	$Nowgp = 0;
	$Nowrank = -1;

	$Zengp = 0;
	$Zenrank = -1;

	$Oldgp = 0;
	$Oldrank = -1;

	//デフォルト
	$Acval = $hour.$sec.$year.$mon.$mday.$min;

	SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);

}else{


	$ref = mysql_fetch_array($sth);

		//取得します。
		$Tancd = $ref['TANCD'];
		$Pratfrom = $ref['PRATFROM'];
		$Systemname = $ref['SYSTEMNAME'];

		$Hname = $ref['HNAME'];
		$Systemver = $ref['SYSTEMVER'];
		$Model = $ref['MODEL'];
		$Localmodel = $ref['LOCALMODEL'];

		$Kurosu = $ref['KUROSU'];
		$Sirosu = $ref['SIROSU'];
		$Win = $ref['WIN'];

		$Lose = $ref['LOSE'];
		$Drow = $ref['DROW'];
		$Allwar = $ref['ALLWAR'];
		$Perwin = $ref['PERWIN'];
		$Perlose = $ref['PERLOSE'];
		$Langueg = $ref['LANGUEG'];

		$Nowgp = $ref['NOWGP'];
		$Nowrank = $ref['NOWRANK'];

		$Zengp = $ref['ZENGP'];
		$Zenrank = $ref['ZENRANK'];

		$Oldgp = $ref['OLDGP'];
		$Oldrank = $ref['OLDRANK'];

		$Botnkyymd = $ref['NKYYMD'];
		$Botnkytim = $ref['NKYTIM'];

		$Acval = $ref['ACVAL'];


}




$htmldatas = "OK\n$Acval";

echo $htmldatas;


?>
