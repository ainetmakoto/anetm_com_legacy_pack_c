<?php
//セッション
        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//docomo サーバへのコールストリング()()
$docomo_call_str = "";

////////////////////////////////////////////////////

$sscname='voicemusic';  //VoiceMusic のサブphp

////////////////////////////////////////////////////

$SC="mymenu_to06";

//$testflg=1;  //テスト
$testflg=0;  //本番



//サブ
require_once("./mainsub.php");

?>
