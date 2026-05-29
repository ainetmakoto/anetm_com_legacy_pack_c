<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";



if ( strpos("data".$Email,"freeuser@anetm.com") >0){

	//$Hname='';
	$Email='未設定';
	$Pass='';

}


	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=Action >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"dsp_membkaiyakuok\">\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=MEMBID value=$MembID >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	$htmlbody .= "      <center>\n";
	////$htmlbody .= "		<img src=$PCIMAGFILE/tittle.gif  border=0>\n";
	//$htmlbody .= "          <p><b><font color=\"#FF66CC\">退会処理最終確認です。</font></b></p>\n";
	//$htmlbody .= "          <p>本当に退会をお受けして宜しいでしょうか？<br>\n";
	//$htmlbody .= "            退会されると今までのＧＰが無効となります。 <br>\n";
	//$htmlbody .= "          </p>\n";
	//$htmlbody .= "          <p>　</p>\n";


	$htmlbody .= "<font size=\"3\" color=#FF6600><b>退会処理最終確認画面です。<br>\n";

	$htmlbody .= "退会されますと、現在遊戯中のビンゴゲーム等の記録が抹消されます。<br>\n";
	$htmlbody .= "また、同時にこれまで獲得頂きましたＢＰはすべて無効となり、<br>\n";
	$htmlbody .= "得られました賞品当選権利もなくなります。<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "退会することで、お客様のデータは安全に削除されます。<br>\n";
	$htmlbody .= "<br>\n";

	$htmlbody .= "退会でよろしければ「退会確定 します」ボタンをおしてねっ</b></font><br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";


	$htmlbody .= "            <input type=\"submit\" name=\"Submit\" value=\"退会確定 します\"  \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "            <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1) \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "          <p>　</p>\n";
	$htmlbody .= "      </center>\n";



	$htmlbody .= "</FORM>\n";
	//$htmlbody .= "<hr>\n";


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
