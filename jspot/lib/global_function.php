<?PHP

// 定義
// 
// システム共通処理部分
// ユーザー定義ファンクション

$_GET  = preInsertArray($_GET);
$_POST = preInsertArray($_POST);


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

//------------------------------------------------------
//
//   インサート前に値を正常化（タグを削除、特殊文字のエスケープ）
//
//------------------------------------------------------
function preInsert($string){
	
	//-----html特殊文字を処理
	$string = stripslashes($string);
	$string = htmlspecialchars($string,3);
	
	//-----SJISに変換
	//$string = mb_convert_encoding($string,'SJIS','UTF8');
	
	//-----タグの削除（fontとaは削除しないであげる）
	//$string = strip_tags($string,'<font><a>');
	
	//-----SQLエスケープ
	//$string = addslashes($string);
	//echo "htmlspecialchars->".$string."<br>\n";
	return $string;

}

function preInsertArray($string){
	
	//-----値をすべてチェック
	foreach ($string as $name => $value) {
	
		if(is_array($value)){
		
			foreach($value as $subname => $subvalue){
		
				$sanitized[$name][$subname]=preInsert($subvalue);
		
			}
		
		}else{
		
			$sanitized[$name] = preInsert($value);
		
		}
	}
	
	return $sanitized;

}


?>