<?php
//sc=dsp_mangetdownload
//アプリ処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS8010.php");

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6011.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7010.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7011.php");

$htmlbody='';
$htmlbodylist='';
$pkgnameurl='';

//ダミー
//$Vapkdumy='dumy'.$year.$mon.$mday.$hour.$min.$sec;
$Vapkdumy=$min.$sec;

//コンテンツ番号によって、パッケージが決まります
if ($contentnum == "01"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app1.pdf";
}
if ($contentnum == "02"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app2.pdf";
}
if ($contentnum == "03"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app3.pdf";
}
if ($contentnum == "04"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app4.pdf";
}
if ($contentnum == "05"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app5.pdf";
}
if ($contentnum == "06"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app6.pdf";
}
if ($contentnum == "07"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app7.pdf";
}
if ($contentnum == "08"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app8.pdf";
}
if ($contentnum == "09"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app9.pdf";
}
if ($contentnum == "10"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app10.pdf";
}
if ($contentnum == "11"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app11.pdf";
}
if ($contentnum == "12"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app12.pdf";
}



		//あれば、
		if (strlen($pkgnameurl)>0){
			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ok</ret>";
			$htmlbody .= "<url>$pkgnameurl</url>";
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
