<?php
//
//	メイン
//
////////////////////////////////////////////////////
//セッション
//        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "Shift-JIS");

$debug_sql='';

//$testflg=1;  //テスト
$testflg=0;  //本番

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("Shift-JIS");

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "$PCSSL_10/m.php";

//データベースへの接続
$PiobjRDB_Database=dbcon($PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password);


//デバイストークンをセッションで記憶します。
if (strlen($_SESSION['STARTTIME']) >18){
}else{
//初期化
	$_SESSION['STARTTIME'] = $dvtkn;
	$_SESSION['KEIKATIME'] = $dvtkntype;
	$_SESSION['STOPTIME'] = $dvtkntype;
	$_SESSION['TESTKEIKATIME'] = $dvtkntype;
}

//サブページの呼び出し
if (strlen($SC)){
	if (file_exists ( "./phdsp/".$SC.".php" )){
		require("./phdsp/".$SC.".php");
	}else{
		echo "<a href=\"".$PCSSL_10."\" >".$PCSSL_10."(1)</a>"."\n";
	}
}else if (strlen($sc)){
	if (file_exists ( "./phdsp/".$sc.".php" )){
		require("./phdsp/".$sc.".php");
	}else{
		echo "<a href=\"".$PCSSL_10."\" >".$PCSSL_10."(2)</a>"."\n";
	}
}else{
	echo "<a href=\"".$PCSSL_10."\" >".$PCSSL_10."(0)</a>"."\n";
}




?>