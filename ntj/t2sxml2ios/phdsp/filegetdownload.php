<?php
//sc=dsp_usernameupd
//アプリ処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS8010.php");

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6011.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7010.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7011.php");

$htmlbody='';
$htmlbodylist='';

//ダミー
//$Vapkdumy='dumy'.$year.$mon.$mday.$hour.$min.$sec;
$Vapkdumy=$min.$sec;

//コンテンツ番号によって、パッケージが決まります
if ($contentnum == "001"){
	$pkgname = "setumei/file01.JPG";
}
if ($contentnum == "002"){
	$pkgname = "setumei/file02.JPG";
}
if ($contentnum == "003"){
	$pkgname = "setumei/file03.JPG";
}
if ($contentnum == "004"){
	$pkgname = "setumei/file04.JPG";
}
if ($contentnum == "005"){
	$pkgname = "setumei/file05.JPG";
//	$pkgname = "setumei/misionshot_vol1_114.xxx";
	$pkgname = "setumei/IMG_0417.MOV";
}
if ($contentnum == "006"){
	$pkgname = "setumei/file06.JPG";
}
if ($contentnum == "007"){
	$pkgname = "setumei/file07.txt";
}
if ($contentnum == "008"){
	$pkgname = "setumei/file08.txt";
}
if ($contentnum == "009"){
	$pkgname = "setumei/file09.pdf";
}
if ($contentnum == "010"){
	$pkgname = "setumei/file10.pdf";
}


	$htmlbodylist .= "<url>".$PCSSL_10."/".$pkgname."</url>";  //SSL

$htmldatas = '';


		//あれば、
		if (strlen($htmlbodylist)>0){
			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ok</ret>";
			$htmlbody .= $htmlbodylist;
			$htmlbody .= "</data>";
		}else{

			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ng</ret>";
			$htmlbody .= "</data>";
		}						



///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
