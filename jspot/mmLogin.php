<?PHP
//
//	メイン
//
////////////////////////////////////////////////////

// IE「ページの有効期限切れ」対策
//session_cache_limiter('private, must-revalidate');  //存在しないらしい(無効になるらしい)。
session_cache_limiter('private_no_expire'); //現在の推奨
//session_start(); //セッション //Authを使用するので、ここではコメントにする

$_SESSION['LOGINFLG']=0;
require_once "Auth.php";
$auth = new Auth( );// オブジェクト生成
if ($auth->checkAuth()){
 $auth->logout();
}

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./setting/system_ini.php");

//グローバル変数の読み込み
require_once(LB_LIBURLPATH."global_values.php");

//グローバルＤＢの読み込み
require_once(LB_LIBURLPATH."global_db.php");

//グローバル関数の読み込み
require_once(LB_LIBURLPATH."global_function.php");

//認証の照合
require_once("Verify.php");

//Notifycation
require_once("pageNotifycation.php");

//$SC='dsp_sp_sctop';
//$SC='dsp_centerlist';


//サブページの呼び出し
if (strlen($SC)){
	if (file_exists ( LB_DSPURLPATH.$SC.".php" )){
		require(LB_DSPURLPATH.$SC.".php");
	}else{
		echo "<a href=\"".LB_SSLURL."\" >".LB_SSLURL."(1)</a>"."\n";
	}
}else if (strlen($sc)){
	if (file_exists ( LB_DSPURLPATH.$sc.".php" )){
		require(LB_DSPURLPATH.$sc.".php");
	}else{
		echo "<a href=\"".LB_SSLURL."\" >".LB_SSLURL."(2)</a>"."\n";
	}
}else{
	echo "<a href=\"".LB_SSLURL."\" >".LB_SSLURL."(0)</a>"."\n";
}

?>