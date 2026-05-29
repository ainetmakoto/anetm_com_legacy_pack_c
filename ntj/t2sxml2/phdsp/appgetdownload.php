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
if ($contentnum == "01"){
	$pkgname = "com.t2app1.www.mainapp";
	$apkname = "T2App1";
}
if ($contentnum == "02"){
	$pkgname = "com.t2app2.www.mainapp";
	$apkname = "T2App2";
}
if ($contentnum == "03"){
	$pkgname = "com.t2app3.www.mainapp";
	$apkname = "T2App3";
}
if ($contentnum == "04"){
	$pkgname = "com.t2app4.www.mainapp";
	$apkname = "T2App4";
}
if ($contentnum == "05"){
	$pkgname = "com.t2app5.www.mainapp";
	$apkname = "T2App5";
}
if ($contentnum == "06"){
	$pkgname = "com.t2app6.www.mainapp";
	$apkname = "T2App6";
}
if ($contentnum == "07"){
	$pkgname = "com.t2app7.www.mainapp";
	$apkname = "T2App7";
}
if ($contentnum == "08"){
	$pkgname = "com.t2app8.www.mainapp";
	$apkname = "T2App8";
}
if ($contentnum == "09"){
	$pkgname = "com.t2app9.www.mainapp";
	$apkname = "T2App9";
}
if ($contentnum == "10"){
	$pkgname = "com.t2app10.www.mainapp";
	$apkname = "T2App10";
}
if ($contentnum == "11"){
	$pkgname = "com.t2app11.www.mainapp";
	$apkname = "T2App11";
}
if ($contentnum == "12"){
	$pkgname = "com.t2app12.www.mainapp";
	$apkname = "T2App12";
}



$nextpagrfile=$pkgname;


	//ブックマークによる不正をなくすならば、ここで実績確認を行って支払済みであればＯＫ
	//もしくは、一時的なリンクファイル(シンボリックリンク)を作成して、
	//サイトをリダイレクトしてダウンロードさせる
	//シンボリックリンクは、１０分で消滅する
	//ファイルの先頭に 分_注文番号.apk としよう
	if ($min>=0 and $min<10){
		$minnam='00';
	}
	if ($min>=10 and $min<20){
		$minnam='10';
	}
	if ($min>=20 and $min<30){
		$minnam='20';
	}
	if ($min>=30 and $min<40){
		$minnam='30';
	}
	if ($min>=40 and $min<50){
		$minnam='40';
	}
	if ($min>=50 and $min<60){
		$minnam='50';
	}
	$linkpath = $minnam.'_'.$Vapkdumy.'_'.$nextpagrfile.'.apk';

//	$appapkpath = "/home/homepage/ntj_dl_apk/".$nextpagrfile.'.apk';
	$appapkpath = "/home/homepage/public_html/ntj/app/".$apkname.'.apk';
	$todlpath = "$PCMOJPATH/svo01/".$linkpath;

	$href_todlpath = 'svo01/'.$linkpath;

	//シンボリックリンク作成
	system ("/bin/ln -s $appapkpath $todlpath");
	//$htmldatas .= "ln -s $appapkpath $todlpath";
	system ("/bin/chmod 777 $todlpath ");

//	$htmlbodylist = $nextpagrfile."=".$PCSSL_20."/".$href_todlpath."\n";

//	$htmlbodylist = "<pkgurl>";
//	$htmlbodylist .= "<pkgurlpkgname>".$nextpagrfile."</pkgurlpkgname>";
//	$htmlbodylist .= "<pkgurladr>".$PCSSL_20."/".$href_todlpath."</pkgurladr>";  //非SSL
//	$htmlbodylist .= "<pkgurladr>".$PCSSL_10."/".$href_todlpath."</pkgurladr>";  //SSL
//	$htmlbodylist .= "</pkgurl>";
	$htmlbodylist .= "<url>".$PCSSL_10."/".$href_todlpath."</url>";  //SSL

$htmldatas = '';


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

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

//$htmlbody = "$href_todlpath"."\n";



///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
