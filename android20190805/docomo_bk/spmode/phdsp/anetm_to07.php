<?php
//sc=anetm_to07
//７　エラー通知インターフェイス
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

$htmlbody = '';

	
//	$htmlbody .= "決済中にエラーが発生しました<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "今回の手続きがキャンセルされました。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "ご購入なされます場合は、<br />\n";
	$htmlbody .= "恐れ入りますが、最初からやり直してください。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"../index.html\">トップへ戻る</a><br />\n";

	//エラー画面
	$AppErrno = 'AER07001';
	//エラーをファイルに記録します(終了しません)
	require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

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
