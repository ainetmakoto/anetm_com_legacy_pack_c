<?php
//sc=dsp_newreg
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");


$htmldatas = '';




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
