<?php
//sc=anetm_to02
//２ 加盟店リダイレクトインターフェース
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

require_once("$PCMOJPATH/phdsp/get_trk.php");

$htmlbody = '';


//$htmlbody .= "<a href=\"kiyaku.html\">利用規約(spモード決済）</a><br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
$htmlbody .= "<form method=\"post\"\n";
//$htmlbody .= " action=\"$docomo_call_str\"\n";
$htmlbody .= " action=\"https://www.anetm.com/android/docomonew/spmode/docomo_m.php\"\n";
$htmlbody .= " name=\"form\">\n";

//$htmlbody .= "<image src=\"images/docomospdtlok_download.png\" onClick=\"form.submit();\" />\n";

$htmlbody .= "決済番号を入力して、「送信」ボタンを押してください。<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "<input type=\"hidden\" name=\"SC\" value=\"anetm_to16\" />\n";

$htmlbody .= "<input type=\"text\" name=\"sslcd1\" size=\"5\" value=\"\" />\n";
$htmlbody .= "-\n";
$htmlbody .= "<input type=\"text\" name=\"sslcd2\"  size=\"5\" value=\"\" />\n";
$htmlbody .= "-\n";
$htmlbody .= "<input type=\"text\" name=\"sslcd3\"  size=\"5\" value=\"\" />\n";

$htmlbody .= "<input type=\"submit\" name=\"sendbtn\" value=\"送信\" />\n";

$htmlbody .= "</form>\n";

	$htmlbody .= "\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";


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
