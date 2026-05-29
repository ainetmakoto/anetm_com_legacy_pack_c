<?php
//セッション
//20190525        require_once("Common.php");
        session_start();
//セッション

//新ＳＰインターフェースを使う場合は、セッションに使うフラグを記述するだけです。
//新ＳＰインターフェースを使うを記憶します。
$_SESSION['NEWIF'] = 1; //1:新ＳＰインターフェースを使う それ以外の値:使わない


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


if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
//    header("Location:iphone.php");  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
//    header("Location:iphone.php");  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
//    header("Location:iphone.php");  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
//    header("Location:iphone.php");  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
//    header("Location:tizen.php");  
    header("Location:/r/m.php?SC=dsp_top");  
    exit();  

}else{

    header("Location:/r/index.htm");  
//    header("Location:/r/m.php?SC=dsp_top");  

    exit();  

}  



?>