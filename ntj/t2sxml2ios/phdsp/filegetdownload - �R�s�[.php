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
//	$pkgname = "機種別ファイル/app1.txt";
	$pkgname = "kisyubetu_file/app1.txt";
}
if ($contentnum == "002"){
//	$pkgname = "機種別ファイル/app2.txt";
	$pkgname = "kisyubetu_file/app2.txt";
}
if ($contentnum == "003"){
//	$pkgname = "機種別ファイル/app3.txt";
	$pkgname = "kisyubetu_file/app3.txt";
}
if ($contentnum == "004"){
//	$pkgname = "画像ファイル/502135849.jpg";
	$pkgname = "image_file/502135849.jpg";
}
if ($contentnum == "005"){
//	$pkgname = "ＰＤＦファイル/abc.pdf";
	$pkgname = "pdf_file/abc.pdf";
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
