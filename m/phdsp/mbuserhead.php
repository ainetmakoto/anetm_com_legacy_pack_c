<?php
//携帯版ユーザーヘッダ

if (strlen($PC_MBUSERHEADIMAGE) == 0){
	//ヘッダ画像（携帯版）
	$PC_MBUSERHEADIMAGE = 'images/android_main.png';

}
//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  

	if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_main.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_main.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_main.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_main.png';
	}else{
	}  
	

//if (strlen($applino)=="1"){
//}

//アプリごとに読み込む初期データが違います
if ($Applino == "1"){
	//育てゲーム
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconsodatehead.png';
}
if ($Applino == "2"){
	//めくりっこ！
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconmekurikkohead.png';
}
if ($Applino == "3"){
	//めくりっこ！すーぱー！
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconmekurikkosuperhead.png';
}
if ($Applino == "4"){
	//クイズ
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconquizhead.png';
}
if ($Applino == "5"){
	//パネラー
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconpanelhead.png';
}
if ($Applino == "6"){
	//かけっこ！
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconkakekkohead.png';
}
if ($Applino == "7"){
	//世直し旅
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconyonaosihead.png';
}
if ($Applino == "8"){
	//ビンゴ
	$PC_MBUSERHEADIMAGE = 'smfimage_ori/smf_m_vconbingohead.png';
}



$htmlheaddatas ='';

$htmlheaddatas .= "";


//$htmlheaddatas .= "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
//$htmlheaddatas .= "<html lang=\"ja\">\n";
//$htmlheaddatas .= "<head>\n";
//$htmlheaddatas .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
//$htmlheaddatas .= "<title>$htmlheaddatatitle</title>\n";
//$htmlheaddatas .= "</head>\n";
//$htmlheaddatas .= "<body bgcolor=\"#ffffff\" text=\"#000000\" link=\"#DA0507\" vlink=\"#FF6666\">\n";
//$htmlheaddatas .= "\n";

//$htmlheaddatas .= "<br />\n";



$htmlheaddatas .= "<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Strict//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd\">\n";
$htmlheaddatas .= "<html>\n";
$htmlheaddatas .= "<head>\n";
$htmlheaddatas .= "<meta http-equiv=\"content-type\" content=\"text/html; charset=UTF-8\"/>\n";
$htmlheaddatas .= "<meta name=\"description\" content=\"\">\n";
$htmlheaddatas .= "<meta name=\"keywords\" content=\"Android,\">\n";




//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  

if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
//    header("Location:iphonetop.php");  
//    exit();  

//iPhone / Smartphone
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone;')>0)) {  
//    header("Location:iphonetop.php");  
//    exit();  

//iPhone / Smartphone
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod touch;')>0)) {  
//    header("Location:iphonetop.php");  
//    exit();  

//iPhone / Smartphone
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad;')>0)) {  
//    header("Location:iphonetop.php");  
//    exit();  

//iPad / Tabret
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=2.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
//    header("Location:iphonetop.php");  
//    exit();  

//iPhone / Smartphone
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 


}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
//    header("Location:tizentop.php");  
//    exit();  

//iPhone / Smartphone
$htmlheaddatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \">\n"; 

}





//新ＳＰモード対応
//$htmlheaddatas .= "<meta http-equiv=\"x-xrds-location\" content=\"https://www.anetm.com/android/xrds.php\" />\n";

$htmlheaddatas .= "<title>Android</title>\n";
$htmlheaddatas .= "<link rel=\"shortcut icon\" href=\"favicon.ico\" >\n";
$htmlheaddatas .= "<link rel=\"icon\" type=\"image/gif\" href=\"animated_favicon1.gif\" >\n";
$htmlheaddatas .= "</head>\n";

$htmlheaddatas .= "<body leftmargin=\"0\" topmargin=\"0\">\n";
$htmlheaddatas .= "<table border=\"0\" cellpadding=\"0\" cellspacing=\"0\" width=\"100%\" height=\"100%\">\n";
$htmlheaddatas .= " <tr>\n";
$htmlheaddatas .= "  <td valign=\"top\" bgcolor=\"#000099\">\n";   //#000000
$htmlheaddatas .= "<image src=\"$PC_MBUSERHEADIMAGE\" />\n";
$htmlheaddatas .= "  </td>\n";
$htmlheaddatas .= " </tr>\n";
$htmlheaddatas .= " <tr>\n";
$htmlheaddatas .= "  <td valign=\"top\" >\n";

$htmlheaddatas .= "<br />\n";

/*

//$htmlheaddatas .= "ainetmakoto android アプリケーション！\n";
//$htmlheaddatas .= "<br />\n";

//新ＳＰモード対応
//////////////////////////////////////////////////////////
//SUID をもとに、ユーザーデータを検索します。
$htmlheaddatas .= "<div align=\"right\">\n";
if (strlen($HNAME)>0){
	$htmlheaddatas .= "$Aisatu <a href=\"$PCSSL_10/m.php?SC=dsp_usernameupd\"><b><font color=\"#ff1493\" size=\"4\">$HNAME</font></b></a>さん！でログインしてます<br /><br />\n";
}else{
}
if (strlen($SUID)>0){
}else{
	//戻り先を登録します。
	$_SESSION['RETURN_MAINURL'] = $PCHOME_10;
	//DoCoMo ID ログイン
	$htmlheaddatas .= "        <form method=\"post\" action=\"../../call_doAuth.php\" name=\"formdocomo\">\n";
	$htmlheaddatas .= "<image src=\"images/btn_docomoidLogin_r.gif\" onClick=\"formdocomo.submit();\" />\n";
	$htmlheaddatas .= "        </form>\n";
}
$htmlheaddatas .= "</div>\n";
//////////////////////////////////////////////////////////

*/


?>
