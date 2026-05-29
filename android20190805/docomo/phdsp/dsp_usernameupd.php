<?php
//sc=dsp_usernameupd
//docomo id ログイン中の名前を変更する画面を表示

//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

if (strlen($SUID)>=29){

	$PistrSUID="$SUID";
	$Hname="お客";
	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	if ($intRet ==0){
		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}else{
		$ref = mysql_fetch_array($sth);
		$Hname = $ref['HNAME'];
		//$Hname=COV_TAGSTR($Hname);
		//$Hname=COV_TAGSTR($Hname);
		$Hname=htmlspecialchars($Hname);
		//SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}

}else{

	//エラー
	exit;

}


$htmldatas = '';


$htmlbody .= "<form method=\"post\"\n";
$htmlbody .= " action=\"$docomo_call_str\"\n";
$htmlbody .= " name=\"form\">\n";

$htmlbody .= "<input type=\"hidden\" name=\"SC\" value=\"dsp_usernameupdok\" />\n";

$htmlbody .= "お名前(ペンネーム、ハンドル名)<br />\n";
$htmlbody .= "<input type=\"text\" name=\"UPDHNAME\" value=\"$Hname\" />\n";
$htmlbody .= "docomo ID ログイン後に本サイトで表示されるお名前です。<br />\n";
$htmlbody .= "※全角最大２０文字まで。<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "本人確認の簡易的なものとなります。<br />\n";
$htmlbody .= "今後ランキング等のサービスが開始された場合には、他の人に上記のお名前(ペンネーム、ハンドル名)が公開される場合があります。<br />\n";
$htmlbody .= "空欄には出来ません。空欄の場合は、デフォルトの表示になります。<br />\n";

$htmlbody .= "<image src=\"images/docomosp_myupdreg.png\" onClick=\"form.submit();\" />\n";


$htmlbody .= "</form>\n";

$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;


?>
