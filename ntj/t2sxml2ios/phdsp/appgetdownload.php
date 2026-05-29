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
	$pkgname = "App1";
	$apkname = "App1";
//20120904 テスト
//	$pkgname = "T2Project";
//	$apkname = "T2Project";

}
if ($contentnum == "02"){
	$pkgname = "App2";
	$apkname = "App2";
}
if ($contentnum == "03"){
	$pkgname = "App3";
	$apkname = "App3";
}
if ($contentnum == "04"){
	$pkgname = "App4";
	$apkname = "App4";
}
if ($contentnum == "05"){
	$pkgname = "App5";
	$apkname = "App5";
}
if ($contentnum == "06"){
	$pkgname = "App6";
	$apkname = "App6";
}
if ($contentnum == "07"){
	$pkgname = "App7";
	$apkname = "App7";
}
if ($contentnum == "08"){
	$pkgname = "App8";
	$apkname = "App8";
}
if ($contentnum == "09"){
	$pkgname = "App9";
	$apkname = "App9";
}
if ($contentnum == "10"){
	$pkgname = "App10";
	$apkname = "App10";
}
if ($contentnum == "11"){
	$pkgname = "App11";
	$apkname = "App11";
}
if ($contentnum == "12"){
	$pkgname = "App12";
	$apkname = "App12";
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
	$linkpath = $minnam.'_'.$Vapkdumy.'_'.$nextpagrfile.'.plist';

//	$appapkpath = "/home/homepage/ntj_dl_apk/".$nextpagrfile.'.apk';
	$appapkpath = "/home/homepage/public_html/ntj/ios/app/".$apkname.'.plist';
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
