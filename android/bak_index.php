<?php
        require_once("Common.php");
        session_start();

//////////////////////////////////
//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");
//define("CHARSET", "UTF8");

$debug_sql='';

//$testflg=1;  //テスト
$testflg=0;  //本番


// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");
//////////////////////////////////


?>
<html>
<head>
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
        <meta http-equiv="x-xrds-location" content="https://www.anetm.com/android/xrds.php" />
        <title>疑似IPログイン画面</title>
</head>
<body>
        <h1>疑似IPログイン画面</h1>
        <form method="post" action="./call_doAuth.php">
                <input type="submit" value="docomoIDでログイン(POST)" />
        </form>


        <form method="get" action="./call_doAuth2.php">
                <input type="submit" value="docomoIDでログイン(GET)" />
        </form>
        <br>
</body>
</html>
