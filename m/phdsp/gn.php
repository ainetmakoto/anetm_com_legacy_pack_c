<?php
//sc=chk_quizdata
//クイズデータを取得する


require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3030.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3100.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3110.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3120.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3200.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3210.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3220.php");



//$OderID=22418;
#暗号化されているＩＤを数値にします。
//	$OderID=$OyamembID;
	$OderID=$o;

//echo $OderID."<br>\n";

$OderID=COV_ANGOTONUM($OderID);

//echo $OderID."<br>\n";

	require_once("./phdsp/chk_kakekkodata.php");

	$htmlbody .= $ZENKAKEKKO."<br>\n";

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
