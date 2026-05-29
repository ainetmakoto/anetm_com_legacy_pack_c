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

$maindir = $_POST['MAINDIR'];
$subdir = $_POST['SUBDIR'];
$fname = $_POST['FNAME'];


	if (is_uploaded_file($_FILES["CAMERAIMG"]["tmp_name"])) {

		$filename=$_FILES["CAMERAIMG"]["name"];
		$kakutyosi=substr(strrchr($filename, '.'), 1);

		if (file_exists("uptmp/$maindir")){
		}else{
			mkdir("uptmp/$maindir", 0777);
		}
		if (file_exists("uptmp/$maindir/$subdir")){
		}else{
			mkdir("uptmp/$maindir/$subdir", 0777);
		}

		//$Tmpimgpath = "uptmp/$maindir/$subdir/".$filename.".".$kakutyosi;
		$Tmpimgpath = "uptmp/$maindir/$subdir/".$filename;

		  if (move_uploaded_file($_FILES["CAMERAIMG"]["tmp_name"], $Tmpimgpath )) {
//		    chmod($Qponimgurl, 0644);
		    chmod($Qponimgurl, 0777);
		    //echo $_FILES["CAMERAIMG"]["name"] . "をアップロードしました。";
		    chmod($Tmpimgpath, 0777);
		  } else {
		    echo "ファイルをアップロードできません。";
		  }

	}

//$savepath = $PCMOJPATH."/upimg/"."jspot_img".$tfdname.".".$kakutyosi;




?>