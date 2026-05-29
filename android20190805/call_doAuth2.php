<?php
require_once "OpenIdAuth.php";
require_once "SpModuleException.php";
try{
        //モジュール呼出
        $res = doAuth();

        //リダイレクト先のURL・getパラメータ生成
        $r_path  = $res['url'] . "?";
        foreach($res as $key => $value){
                if($key == 'url') continue;
                $r_path .= $key . "=" . urlencode($value) . "&";
        }
        $r_path = rtrim($r_path, '&');

        //リダイレクト用のヘッダ生成及びリダイレクト
        header("HTTP/1.1 301 Moved Permanently");
        header("Location: " . $r_path);
}catch(SpModuleException $e) {
        //エラー発生時の処理
        //サンプルではエラー画面にエラーコードとエラーメッセージを表示
        print "<html>";
        print "<head>";
        print "  <meta http-equiv='Content-Type' content='text/html; charset=UTF-8' />";
        print "  <title>doAuth() エラー画面</title></head>";
        print "<body>";
        print "ERR_CODE=[". $e->getErrCode() ."]<br>";
        print "ERR_MSG=[". $e->getMessage() ."]<br>";
        print "</body>";
        print "</html>";
}
?>
