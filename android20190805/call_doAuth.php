<?php
require_once "OpenIdAuth.php";
require_once "SpModuleException.php";
try{
        //モジュール呼出

        $res = doAuth();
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
        exit(1);
}
//以下は正常時の処理
//ドコモ認証基盤へPOSTリダイレクトを行う為のHTML
?>
<html>
<head>
<title>OpenId transaction in progress</title>
</head>
<body onload='document.forms[0].submit();'>
<form accept-charset='UTF-8' enctype='application/x-www-form-urlencoded' action='<?php echo $res['url']; ?>' method='post'>
<?php
//ドコモ認証基盤へ送信するパラメータ生成
foreach($res as $key => $value){
        if($key == 'url') continue;
        echo "<input type='hidden' name='$key' value='$value' />\n";
}
?>
</form>
</body>
</html>
