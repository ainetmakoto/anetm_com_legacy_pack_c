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


//20190725
/*
if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
    header("Location:iphone.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
    header("Location:iphone.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
    header("Location:iphone.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
    header("Location:iphone.php");  
    exit();  

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
    header("Location:tizen.php");  
    exit();  

}else{

    header("Location:/android/docomo/err.php");  

    exit();  

} 
*/ 
//20190725


//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//クッキーを確認して、購入済みのクッキーファイル一式の購入期限をすべて更新します。
//クッキーの読み込み


//20190725
require_once("/home/homepage/docomo/rp/lib5.6/Docomo.php");

use Docomo\Docomo;

$rpcnfpath="/home/homepage/docomo/rp/conf/rplib_androidgame.conf";
$docomo = new Docomo($rpcnfpath);
//20190725


//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");




try {
        $token = $docomo->checkResponseAndGetToken();

        // サンプルソースでは取得したトークン、取得した利用者情報（Json形式）を表示します
//        echo "Token: <br />";
//        print_r($token);
//        echo "<br />";

        $userDetails = $docomo->getUserDetails($token);

        $userInfo = (array)json_decode($userDetails);

//        if(isset($userInfo['family_name']) && !is_null($userInfo['family_name'])){
//            printf('Hello %s!<br />', $userInfo['family_name']);
//        }
//        echo "Result: <br/>";
//        echo $userDetails;
//        echo "<br />";
//        echo '<a href="refreshtoken.php?refresh_token='. $token->refreshToken .'">Go to refresh token.</a><br />';
//        echo '<a href="index.php">Go to Top page.</a>';
} catch (Exception $e) {
    // エラー情報の出力
    echo $e->getErrorCode();
    echo $e->getErrorMessage();
    $exception = $e->getPrevious();
    if (isset($exception)) {
        echo "<br/>";
        echo implode("<br />\n", exception_to_array($e));
    }
    echo "<br/>";
    echo $e->getTraceAsString();


exit;

}
function exception_to_array(Exception $e) {
    while ($e = $e->getPrevious()) {
        $errors[] = $e->getMessage();
    }
    return array_reverse($errors);
}






//JSONからres変数に再設定
$json = mb_convert_encoding($userDetails, 'UTF8', 'ASCII,JIS,UTF-8,EUC-JP,SJIS-WIN');
//次に、JSONデータを連想配列にします。
$arr = json_decode($json,true);
$res['SUID']=$arr['suid'];
$res['AUD']=$arr['aud'];
$res['SUB']=$arr['sub'];
$res['ISS']=$arr['iss'];

//$RETURN_MAINURL="index.php"."?a=".$trkymd.$trktim;
$RETURN_MAINURL = $_SESSION['RETURN_MAINURL'];

$SUID = $res['SUID'];
$GUID = $res['GUID'];

$_SESSION['SUID'] = $SUID;
$_SESSION['GUID'] = $GUID;

$Membsts=10;
$SuID=$SUID;
$GuID=$GUID;


require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

//購入ログを追加で登録しておきます。
	$PistrSUID="$SUID";
	$Hname="お客";
	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	if ($intRet ==0){
		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}else{
		$ref = mysql_fetch_array($sth);
		$Hname = $ref['HNAME'];
		//SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}

$Hname=COV_TAGSTR($Hname);

//名前を記憶します。
$_SESSION['HNAME'] = $Hname;


$htmldatas .= "<html>\n";
$htmldatas .= "<head>\n";
$htmldatas .= "        <meta http-equiv=\"Content-Type\" content=\"text/html; charset=UTF-8\" />\n";
$htmldatas .= "	<meta http-equiv=\"refresh\" content=\"3;URL=$RETURN_MAINURL\">\n";
$htmldatas .= "        <title>Ainetmakoto. Android Applications Thanks!</title>\n";
$htmldatas .= "</head>\n";
$htmldatas .= "<body>\n";

//SUID をもとに、ユーザーデータを検索します。
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "$Hname さん<br />\n";
$htmldatas .= "３秒後に切り替わります。切り替わらない場合は、<a href=\"$RETURN_MAINURL\">こちらをタップします<br /></a><br />\n";

$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";

//$htmldatas .= "t1=".$_SESSION['RETURN_MAINURL']."<br />\n";
//$htmldatas .= "t2=".$_SESSION['SUID']."<br />\n";
//$htmldatas .= "t3=".$SUID."<br />\n";
//$htmldatas .= "t4=".$GUID."<br />\n";


$htmldatas .= "</body>\n";
$htmldatas .= "</html>\n";


echo $htmldatas;



?>