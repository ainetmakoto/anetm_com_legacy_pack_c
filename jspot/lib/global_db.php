<?php

// 定義
// 原則、この定義ファイルは書き換えません。
// システム共通変数部分
// 共通変数はPCから始まり大文字で記述する。

//データベースパスワード、接続モジュールのロード
require(LB_SQLPATH."/".LB_RDBDIRNAME."/mysqlhead.php");
//20171119require(LB_SQLPATH."/".LB_ALLRDBDIRNAME."/mysqlhead.php");
require_once(LB_SQLPATH."/dbcon.php");

//メインのデータベース
$PC_RDB_Databasedirname=LB_RDBDIRNAME;

//メインのデータベース
$PC_strDatabase=$PC_RDB_Databasedirname;

//データベース名（共通データベースホスト）
//20171119$PC_ALLDB_Databasedirname=LB_ALLRDBDIRNAME;

//echo "rdb:$PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password\n";
//echo "alldb:$PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password\n";

//データベースへの接続
$PiobjRDB_Database=dbcon($PC_strRDB_Database,$PC_strRDB_hostname,$PC_strRDB_User,$PC_strRDB_Password);

//共通データベースへの接続
//20171119$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//-----PEAR用DSN
$DB_DSN = "mysql".'://'.$PC_strRDB_User.':'.$PC_strRDB_Password.'@'.$PC_strRDB_hostname.'/'.$PC_strRDB_Database;

define ("DB_TP",$DB_DSN);

//$Sql_result = mysql_query("SET NAMES UTF8",$PiobjRDB_Database);

?>