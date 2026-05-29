<?php
//携帯版ユーザーヘッダ


//SUID をもとに、ユーザーデータを検索します。
$htmldatas .= "<div align=\"right\">\n";
if (strlen($HNAME)>0){
	$htmldatas .= "$Aisatu <b><a href=\"$PCSSL_10/m.php?SC=dsp_usernameupd\"><font color=\"#ff1493\" size=\"4\">$HNAME</font></b></a>さん！ でログインしてます<br /><br />\n";
}else{
}
if (strlen($SUID)>0){
}else{
	//戻り先を登録します。
	$_SESSION['RETURN_MAINURL'] = $PCHOME_10;
	//DoCoMo ID ログイン
//	$htmldatas .= "        <form method=\"post\" action=\"../call_doAuth.php\" name=\"formdocomo\">\n";
//	$htmldatas .= "<image src=\"images/btn_docomoidLogin_r.gif\" onClick=\"formdocomo.submit();\" />\n";
//	$htmldatas .= "        </form>\n";

	$htmldatas .= "        <form method=\"post\" action=\"doauthopcngame.php\" name=\"formdocomo\">\n";
	$htmldatas .= "<image src=\"images/btn_docomoidLogin_r.gif\" onClick=\"formdocomo.submit();\" />\n";
	$htmldatas .= "        </form>\n";
}
$htmldatas .= "</div>\n";


?>
