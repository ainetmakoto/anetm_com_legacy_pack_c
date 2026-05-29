<?php
//セッション
//        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "UTF-8");

$debug_sql='';

//$testflg=1;  //テスト
$testflg=0;  //本番

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("UTF-8");

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "$PCSSL_10/m.php";

//データベースへの接続
$PiobjRDB_Database=dbcon($PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password);


//デバイストークンをセッションで記憶します。]
/*
if (length($_SESSION['STARTTIME']) >18){
}else{
//初期化
	$_SESSION['STARTTIME'] = $dvtkn;
	$_SESSION['KEIKATIME'] = $dvtkntype;
	$_SESSION['STOPTIME'] = $dvtkntype;
	$_SESSION['TESTKEIKATIME'] = $dvtkntype;
}
*/


?><!DOCTYPE HTML>
<html lang="ja">
<head>
<title>試験サンプル</title>

<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="">
<meta name="author" content="">

<script language=JavaScript>
<!--


//初期配置
function umaStartUmalace(){




	//setTimeout("umaMainUmalace()", 30);
	//ImageStartTimer();
	setTimeout('umaStartUmalace()',1000);

}

//-->
</script>

</head>
<body onLoad="umaStartUmalace();" style="overflow: hidden;">

<form name=Form1>

<div id="start_datetime">
開始日時：<div id="start_datetime_val"></div>
</div>
<div id="keika_time">
経過時間：<div id="keika_time_val"></div>
</div>
<div id="stop_time">
中断時間：<div id="stop_time_val"></div>
</div>
<div id="testkeika_time">
中断を除く経過時間：<div id="testkeika_time_val"></div>
</div>

<div id="qno">
</div>

<div id="qtext">
</div>

<input button>

</form>

<?php


//データベース接続を切断
//dbdiscon(&$PiobjRDB_Database);
//dbdiscon(&$PiobjALLDB_Database);

?>
