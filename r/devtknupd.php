<?php
//セッション
//20190525        require_once("Common.php");
        session_start();
//セッション

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';


//$testflg=1;  //テスト
$testflg=0;  //本番

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");

//docomo サーバへのコールストリング(試験)(都度)
$docomo_call_str = "$PCSSL_10/m.php";

//データベースへの接続
$PiobjRDB_Database=dbcon($PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);


///////////////////////////////////////////////////////
//echo "Dvtkn=".$dvtkn."<br><br>";
//echo "Dvtkntype=".$dvtkntype."<br><br>";

//デバイストークンをセッションで記憶します。
$_SESSION['DVTKN'] = $dvtkn;
$_SESSION['DVTKNTYPE'] = $dvtkntype;

$_SESSION['ADS'] = $ads;
$_SESSION['SV1'] = $optional1;
$_SESSION['SV2'] = $optional2;

//アプリから引数で渡します。
//$Guest=1;
//ここで無理にセットすると、ゲスト対応版リリース前に、ゲスト参加できて、ゲスト継続ができない障害が発生してしまう。


//ログインか新規登録かのページへ誘導します。
require("./phdsp/dsp_top.php");

//echo "Dvtkn=".$Dvtkn."<br><br>";
//echo "Dvtkntype=".$Dvtkntype."<br><br>";

///////////////////////////////////////////////////////

//データベース接続を切断
//dbdiscon(&$PiobjRDB_Database);
//dbdiscon(&$PiobjALLDB_Database);

?>
