<?php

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

// TODO 環境に合わせて修正してください
header("X-XRDS-Location: http://www.anetm.com/android/openidsample/xrds.php");
echo "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n";
?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<title>index page.</title>
</head>
<body>
<?php
// TODO 環境に合わせてactionの値を修正してください
?>
<form action="http://www.anetm.com/android/openidsample/login.php" method="post">
<div>
docomo IDでログイン
<input type="hidden" name="loginop" value="docomo" /><br /> 
<input type="submit" value="docomo IDでログイン" /><br />

<?php
if (isset($errMsg)) {
print "<div>エラー：$errMsg</div>";
}
?>
</div>
</form>
</body>
</html>

