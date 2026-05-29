<?PHP
// 定義
// 本システムの編集は、このファイルのみの書き換えだけで可能とする
// システム定数部分

/////////////////////////////////////////////////
define("CHARSET", "SJIS");  // 文字セットの定義
//define("CHARSET", "UTF-8");  // 文字セットの定義

// ヘッダー送信
/////////////////////////////////////////////////
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
/////////////////////////////////////////////////
mb_language("Japanese");
mb_internal_encoding ("SJIS");
//mb_internal_encoding ("UTF-8");

//ドメイン
/////////////////////////////////////////////////
define ("LB_DOMAIN", "www.anetm.com");
define ("LB_SSLDOMAIN", "www.anetm.com");

//システムパス
/////////////////////////////////////////////////
define ("LB_PATH", "/home/homepage/public_html/");

//DB部
/////////////////////////////////////////////////
//データベース名（データベースホスト）
define ("LB_RDBDIRNAME", "jspot");
//データベース名（共通データベースホスト）
define ("LB_ALLRDBDIRNAME", "alldb");

//SQLファイルパス
/////////////////////////////////////////////////
define ("LB_SQLPATH", "/home/homepage/hdb");

//トランザクションの有無
/////////////////////////////////////////////////
//define ("LB_TRAFLG", "0"); //トランザクション機能なし
define ("LB_TRAFLG", "1"); //トランザクション機能あり

//画像パス
/////////////////////////////////////////////////
define ("LB_IMGURLPATH", "./images/");

//ログパス
/////////////////////////////////////////////////
define ("LB_LOGURLPATH", "./log/");

//テンポラリパス
/////////////////////////////////////////////////
define ("LB_TMPURLPATH", "./tmp/");


//ビュー定義phpディレクトリ
/////////////////////////////////////////////////
define ("LB_DSPURLPATH", "./phdsp/");

//ファンクション定義ディレクトリ
/////////////////////////////////////////////////
define ("LB_LIBURLPATH", "./lib/");

// URL
/////////////////////////////////////////////////
define ("LB_URL", "http://".LB_DOMAIN."/");
define ("LB_ADMIN_URL", "http://".LB_DOMAIN."/admin/");

//SSL URL
/////////////////////////////////////////////////
define ("LB_SSLURL", "https://".LB_SSLDOMAIN."/");
define ("LB_SSLADMIN_URL", "https://".LB_SSLDOMAIN."/admin/");


//TIME ZONE
/////////////////////////////////////////////////
date_default_timezone_set('Asia/Tokyo');

//IMAGE
/////////////////////////////////////////////////
$comn_image_type = array('','GIF','JPG','PNG');


//MySQLパス(docin.php に記述)
//MySQL テンポラリパス（アプリ独自）
/////////////////////////////////////////////////
define ("LB_BACKUPPATH", LB_PATH."/CT/");

//メール設定
/////////////////////////////////////////////////
//define ("LB_SENDMAIL", "/usr/lib/sendmail");
define ("LB_SENDMAIL", "/usr/sbin/sendmail");

//CGIの名称
/////////////////////////////////////////////////
define ("LB_CGINAME", "m.cgi");
define ("LB_PHPNAME", "m.php");


//稼働モード設定
/////////////////////////////////////////////////
//$testflg=1;  //テスト
$testflg=0;  //本番



									
?>