<?php
// 管理者ログイン
////////////////////////////////////////
require_once "AuthAdmin.php";

$params = array(
"dsn"         => DB_TP, // PEAR::DB参照
"table"       => "SPS_ADMIN_KHN", // テーブル名
"usernamecol" => "loginid", // ユーザー名にあたるカラム名
"passwordcol" => "pass", // パスワードにあたるカラム名
"cryptType"   => "none" // 暗号化(デフォルトはMD5)
);
	
$auth = new Auth("DB", $params,"Saplis_AdminLogin_Function" );// オブジェクト生成
$auth->start();// 認証開始
if (!$auth->getAuth()){// 結果を判別

	exit();
}



//----------------------------------------------
//
// ログインフォーム表示
// adminAuthから呼び出される
//----------------------------------------------
function Saplis_AdminLogin_Function($username,$status){
	
//	$target = $_SERVER['PHP_SELF'];    //XSS(クロスサイトスクリプティング)というセキュリティーホール対策
	$target = $_SERVER['SCRIPT_NAME']; //参考: http://itpro.nikkeibp.co.jp/article/COLUMN/20070227/263356/
	
//	echo 'STATUS='.$status;

	//Auth用にセッションに保存
//	$array_dspformdata = $_SESSION['AUTHPOSTGET'];
	$array_dspformdata = $GLOBALS['array_dspformdata'];

	//echo count($array_dspformdata)."\n";
	//再送信用
	$htmlinput='';
	foreach($array_dspformdata as $val) { 
//echo $val;
		//echo $val["varname"];
		//echo $val["varnamevalue"];

		$htmlinput .="<input type=\"hidden\" name=\"".$val["varname"]."\" value=\"".$val["varnamevalue"]."\" >";
	}

	/*
	switch($status){

	case AUTH_IDLED :
		//アイドル時間による認証切れ

		break;

	case AUTH_EXPIRED :
		//有効期限切れによる認証切れ

		$err="ログイン期限が過ぎています。再ログインしてください。";
		break;
        
	case AUTH_WRONG_LOGIN :
		//認証エラー(ユーザー名又はパスワードが異なっている)

		$err="ユーザーID/パスワードが間違っています。";
		break;
	}
	*/

	
	if($status != AUTH_WRONG_LOGIN ){
	
		//アイドル時間による認証切れ
		//有効期限切れによる認証切れ

		//未ログインフラグを立てます
		//$_SESSION['ADMINLOGINFLG'];
		$_SESSION['ADMINLOGINFLG']=0;  //0:未ログイン 1:ログインした 2:ログイン継続


		print '
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">

    <title>管理者コントロールパネル</title>

    <!-- Bootstrap Core CSS -->
    <link href="css/bootstrap.min.css" rel="stylesheet">

    <!-- MetisMenu CSS -->
    <link href="css/plugins/metisMenu/metisMenu.min.css" rel="stylesheet">

    <!-- Custom CSS -->
    <link href="css/sb-admin-2.css" rel="stylesheet">

    <!-- Custom Fonts -->
    <link href="font-awesome-4.3.0/css/font-awesome.min.css" rel="stylesheet" type="text/css">

    <!-- HTML5 Shim and Respond.js IE8 support of HTML5 elements and media queries -->
    <!-- WARNING: Respond.js doesnt work if you view the page via file:// -->
    <!--[if lt IE 9]>
        <script src="https://oss.maxcdn.com/libs/html5shiv/3.7.0/html5shiv.js"></script>
        <script src="https://oss.maxcdn.com/libs/respond.js/1.4.2/respond.min.js"></script>
    <![endif]-->

</head>

<body>

    <div class="container">
        <div class="row">
            <div class="col-md-4 col-md-offset-4">
                <div class="login-panel panel panel-default">
                    <div class="panel-heading">
                        <img src="img/page/logo.png">
                    </div>
                    <div class="panel-body">
                        <form role="form" action="'.$target.'" method="post">
                            
                            <h4>管理者コントロールパネル</h4>
                            <p class="text-success">ログインしてください</p>
                            <fieldset>
                                <div class="form-group">
                                    <input class="form-control" placeholder="管理者ID" name="username" type="text" autofocus>
                                </div>
                                <div class="form-group">
                                    <input class="form-control" placeholder="管理者パスワード" name="password" type="password" value="">
                                </div>
                                <!-- Change this to a button or input when using this as a form -->
								<button class="btn btn-lg btn-success btn-block" type="submit">ログイン</button>
                            </fieldset>
'.$htmlinput.'
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- jQuery Version 1.11.0 -->
    <script src="js/jquery-1.11.0.js"></script>

    <!-- Bootstrap Core JavaScript -->
    <script src="js/bootstrap.min.js"></script>

    <!-- Metis Menu Plugin JavaScript -->
    <script src="js/plugins/metisMenu/metisMenu.min.js"></script>

    <!-- Custom Theme JavaScript -->
    <script src="js/sb-admin-2.js"></script>

</body>

</html>
';
	}
}


//認証エラー(ユーザー名又はパスワードが異なっている)
///////////////////////////////////////////////////////////
function Saplis_AdminLogin_failed(){

//グローバル変数の読み込み
require_once("./lib/global_values.php");

//未ログインフラグを立てます
//$_SESSION['ADMINLOGINFLG'];
$_SESSION['ADMINLOGINFLG']=0;  //0:未ログイン 1:ログインした 2:ログイン継続

print '
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">

    <title>管理者コントロールパネル</title>

    <!-- Bootstrap Core CSS -->
    <link href="css/bootstrap.min.css" rel="stylesheet">

    <!-- MetisMenu CSS -->
    <link href="css/plugins/metisMenu/metisMenu.min.css" rel="stylesheet">

    <!-- Custom CSS -->
    <link href="css/sb-admin-2.css" rel="stylesheet">

    <!-- Custom Fonts -->
    <link href="font-awesome-4.3.0/css/font-awesome.min.css" rel="stylesheet" type="text/css">

    <!-- HTML5 Shim and Respond.js IE8 support of HTML5 elements and media queries -->
    <!-- WARNING: Respond.js doesnt work if you view the page via file:// -->
    <!--[if lt IE 9]>
        <script src="https://oss.maxcdn.com/libs/html5shiv/3.7.0/html5shiv.js"></script>
        <script src="https://oss.maxcdn.com/libs/respond.js/1.4.2/respond.min.js"></script>
    <![endif]-->

</head>

<body>

    <div class="container">
        <div class="row">
            <div class="col-md-4 col-md-offset-4">
            <div class="login-panel panel panel-red">
				<div class="panel-heading">
					<i class="fa fa-warning"></i><strong>ログインに失敗しました</strong>
				</div>
				<div class="panel-body">
					<p>このページへのログインは出来ません。<br />
					ユーザーIDまたはパスワードをお確かめの上、<br />
					もう一度入力してください。</p>
				</div>
				<div class="panel-footer">
					<a href="mmAdmin.php?SC=dsp_centerlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-sign-in fa-fw"></i>再度ログイン</a>
				</div>
            </div>
            </div>
        </div>
    </div>

    <!-- jQuery Version 1.11.0 -->
    <script src="js/jquery-1.11.0.js"></script>

    <!-- Bootstrap Core JavaScript -->
    <script src="js/bootstrap.min.js"></script>

    <!-- Metis Menu Plugin JavaScript -->
    <script src="js/plugins/metisMenu/metisMenu.min.js"></script>

    <!-- Custom Theme JavaScript -->
    <script src="js/sb-admin-2.js"></script>

</body>
</html>
';

}

?>