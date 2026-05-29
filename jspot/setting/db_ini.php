<?PHP
//-----データベース定義
require_once 'DB.php';

$DB_TYPE = 'mysql';
$DB_HOST = 'localhost';
$DB_NAME = 'jspot';
$DB_USER = 'homepage';
$DB_PASS = 'mako';

//-----PEAR用DSN
$DB_DSN = $DB_TYPE.'://'.$DB_USER.':'.$DB_PASS.'@'.$DB_HOST.'/'.$DB_NAME;

define ("DB_TP",$DB_DSN);

$db = DB::connect($DB_DSN);
$db->query('SET NAMES utf8');


//------------------------------------------------------
//
//  DBコネクト/ディスコネクト
//
//------------------------------------------------------
function DB_connect(){

	$conn = DB::connect(DB_TP);
	$conn->query("SET NAMES utf8");
	if (DB::isError($conn)) exit($conn->getMessage());
	return $conn;
}

function DB_disconnect($conn){
	$conn->disconnect();
}

?>