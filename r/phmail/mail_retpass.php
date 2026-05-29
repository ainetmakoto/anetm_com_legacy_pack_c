<?php
//ライブラリ読み込み
require_once("Mail.php");
require_once("Mail/mime.php");
mb_language("Japanese");
mb_internal_encoding ("SJIS");
 
function mail_retpass ($to,$hname,$url,$id,$pass,$email) {

require_once("./phmail/mail_batmail.php");

$from='reg@anetm.com';
$fromname='七福神のメールでビンゴ！事務局';
//$to;
$subject='七福神のメールでビンゴ！ユーザー情報のご確認です。';
$body='';
$attachfile='';

	$body .= "$hname 様。\n";
	$body .= "\n";
	$body .= "ご利用ありがとうございます。\n";
	$body .= "七福神のメールでビンゴ！ユーザー情報のご確認です。\n";
	$body .= "※この情報は、$Email 宛てのみ配信されています。\n";
	$body .= "\n";
	$body .= "メールアドレス $email \n";
	$body .= "パスワード $pass\n";
	$body .= "ログイン先 $url\n";
	$body .= "\n";
	$body .= "メールアドレスとパスワードは大事にお控え下さい。\n";
	$body .= "\n";

	$body .= "\n";
	$body .= "iPhone/iPad アプリ版のダウンロード先\n";
	//$body .= "http://itunes.apple.com/jp/app/gps-recorder-x/id781319600?mt=8\n";
	$body .= "http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\n";
	$body .= "\n";
	$body .= "\n";
	$body .= "Android アプリ版のダウンロード先\n";
	//$body .= "http://itunes.apple.com/jp/app/gps-recorder-x/id781319600?mt=8\n";
	$body .= "https://market.android.com/details?id=com.anetm.www.sevenbingo&feature=search_result \n";
	$body .= "\n";

	$body .= "宜しくお願いします。\n";


	mail_batmail($from, $fromname, $to, $subject, $body, $attachfile);


}


?>

