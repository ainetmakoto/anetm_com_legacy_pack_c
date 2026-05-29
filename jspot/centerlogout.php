<?php
// centerlogout.php
// 
// ログアウト処理後にindex.phpへリダイレクトする

//require_once "lib/db_ini.php";
require_once "AuthCenter.php";
require_once "centerlogin.php";
//グローバル変数の読み込み
require_once("./lib/global_values.php");

//未ログインフラグを立てます
//$_SESSION['ADMINLOGINFLG'];
$_SESSION['CENTERLOGINFLG']=0;  //0:未ログイン 1:ログインした 2:ログイン継続
	//if ($_GET['action'] == "logout" && $a->checkAuth()) {
?>
<?PHP if ($_GET['action'] == "logout" && $auth->checkAuth()) :?>
<?PHP $auth->logout();?>
<?PHP require_once "./lib/global_session_clear.php";?>
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="Shift-JIS">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">

    <title>本部</title>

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
            <div class="login-panel panel panel-green">
				<div class="panel-heading">
					<i class="fa fa-info-circle"></i><strong>ログアウトしました</strong>
				</div>
				<div class="panel-body">
					<p>お疲れ様でした、ログアウトしました。</p>
				</div>
				<div class="panel-footer">
					<a href="mmCenter.php?SC=dsp_centerhelplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-sign-in fa-fw"></i>再度ログイン</a>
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

<?PHP endif;?>    
