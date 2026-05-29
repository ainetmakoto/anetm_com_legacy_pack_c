<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");



//$htmlbody .= $Hname."様<br />\n";


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

//ルールの説明です。

	$htmlbody .= "ルールの説明です。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "下記のゲームを御遊戯頂いて、ＧＰを獲得して下さい。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= "獲得されたＧＰは、ユーザー単位で月間ＧＰランキングとしてランキング公開されます。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"smfgprankvw.htm\" target=\"_blank\">\n";
	$htmlbody .= "月間ＢＰランキングは、こちらより確認が行えます。<br />\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "各時刻 15分,45分で 集計更新される形式です。順位で1000位を超える方は、「1000位超過」と表示します。\n";
	$htmlbody .= "締めである月末は23:59に集計され、下記のランキングで確認できます。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"smfgprankvwold.htm\" target=\"_blank\">\n";
	$htmlbody .= "前月の懸賞対象GPランキングTOP300\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\">\n";
	$htmlbody .= "前回のＧＰランキング当選者の発表 \n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "前回のＧＰランキング当選者への方へは、ユーザールームにて告知もあり、「賞品当選情報」のメニューより賞品のお受け取りへと進んでいきます。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "注意！！<br />\n";
	$htmlbody .= "※個人情報の取り扱いをより堅固に行うため、メールで住所等をお尋ねさせて頂く運用を廃止させて頂きました。ご協力をお願い致します。\n";
	$htmlbody .= "このため、弊社サービスより、メールでお客様の個人情報をお尋ねする事は一切ございません。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "本懸賞について、「アイネットマコト」が行うものであり、「米国アップル社」は、一切関係ありません。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"m.php?SC=dsp_qa\">\n";
	$htmlbody .= "■ＦＡＱ・お問い合わせ<br />\n";
	$htmlbody .= "</a><br />\n";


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
