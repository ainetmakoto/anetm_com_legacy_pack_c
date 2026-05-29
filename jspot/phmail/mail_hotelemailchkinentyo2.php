<?php
//ライブラリ読み込み
require_once("Mail.php");
require_once("Mail/mime.php");
mb_language("Japanese");
//mb_internal_encoding ("SJIS");
mb_internal_encoding ("UTF-8");
 
function mail_jspotemailchkinentyo2 ($to,$hname,$url,$id,$pass,$email,$reservorder,$daystrnowfull,$strtime,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime,$yoyakuymdtime) {

require_once("./phmail/mail_batmail.php");

$from='jspot@s17.valueserver.jp';
//$from='reg@jspotnow.jp'; //spf
//$from='reg@s17.valueserver.jp';  //spf
//$from='jspot.system.fukuoka@gmail.com'; //spf
$fromname='ホテル';
//$to;
//$subject='ホテルご予約のご確認です。';
$subject=$jspotname.'のホテルのチェックイン予定時刻を再延長いたしました。';

$body='';
$attachfile='';

	$body .= "ご利用ありがとうございます。\n";
	//$body .= "ホテルご予約のご確認です。\n";
	$body .= "\n";
	$body .= "チェックイン予定時間から追加 1 時間遅らせる変更承りました。\n";
	$body .= "予約時間帯から追加 1 時間以内のご来店をお願い致します。\n";
	$body .= "\n";
	$body .= "※尚予定時間を過ぎてもご来店されなかった場合は、ご予約は自動キャンセルとなります。\n";
	$body .= "\n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "■予約ID $reservorder\n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "予約日         $daystrnowfull\n";
	$body .= "予約時間帯     $strtime (受付時)\n";
	$body .= "予約プラン     $svstimekbnname\n";
	$body .= "予約メニュー   $svstimename\n";
	$body .= "予約タイプ     $svstypename\n";
	$body .= "予約メール     $useremail\n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "\n";
	$body .= "ホテル名       $jspotname\n";
	$body .= "ホテル住所     $jspotadr\n";
	$body .= "ホテル電話番号 $jspottelno\n";
	$body .= "\n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "予約IDは大事にお控え下さい。\n";
	$body .= "\n";
	$body .= "手続きされた日時：$yoyakuymdtime\n";
	$body .= "管理日時：$now\n";


	$body .= "宜しくお願いします。\n";


	mail_batmail($from, $fromname, $to, $subject, $body, $attachfile);


}


?>

