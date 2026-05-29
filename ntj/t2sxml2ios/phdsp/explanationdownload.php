<?php
//sc=dsp_usernameupd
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
if ($contentnum === "01"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app1.html";
}
if ($contentnum === "02"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app2.html";
}
if ($contentnum === "03"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app3.html";
}
if ($contentnum === "04"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app4.html";
}
if ($contentnum === "05"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app5.html";
}
if ($contentnum === "06"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app6.html";
}
if ($contentnum === "07"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app7.html";
}
if ($contentnum === "08"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app8.html";
}
if ($contentnum === "09"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app9.html";
}
if ($contentnum === "10"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app10.html";
}
if ($contentnum === "11"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app11.html";
}
if ($contentnum === "12"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/app12.html";
}


if ($contentnum === "001"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file01.html";
}
if ($contentnum === "002"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file02.html";
}
if ($contentnum === "003"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file03.html";
}
if ($contentnum === "004"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file04.html";
}
if ($contentnum === "005"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file05.html";
}
if ($contentnum === "006"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file06.html";
}
if ($contentnum === "007"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file07.html";
}
if ($contentnum === "008"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file08.html";
}
if ($contentnum === "009"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file09.html";
}
if ($contentnum === "010"){
	$pkgnameurl = "https://www.anetm.com/ntj/t2sxml2ios/setumei/file10.html";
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
