<?php
//sc=anetm_to02
//エラー
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

$htmlbody = '';


	$htmlbody .= "エラーが起こりました。($AppErrno)<br />\n";
	$htmlbody .= "途中で中断しました。恐れ入りますが、最初からやり直してください。<br />\n";

	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"../index.html\">トップへ戻る</a><br />\n";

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

	//エラーをファイルに記録します(終了しません)
	require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");


?>
