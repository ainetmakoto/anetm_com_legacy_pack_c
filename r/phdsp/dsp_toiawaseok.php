<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");



//$htmlbody .= $Hname."様<br />\n";


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

//Q&Aの説明です。



	$Email=COV_TRIMSTR($Email);


	if(strlen($Email) == 0){
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}


	$Email=COV_SINGQSTR($Email);




	if (strlen($Email) == 0 ) {
		$InputErrMsg1 = "メールアドレスを入力してください。";
		//$InputErrMsg2 = "入力されるようお願いします。";
		DSP_INPUTERRMSG();
	}



//////メール送信

	//require_once("./phmail/mail_retpass.php");
	//mail_retpass($Email,$Hname,$url,$MembID,$Pass,$Email);

	require_once("./phmail/mail_batmail.php");

$from='ainetmakoto@gmail.com';
$fromname='七福神のメールでビンゴ！事務局';
$to=$Email;
$subject='七福神のメールでビンゴ！お問い合わせありがとうございました。';
$Mailbody='';
$attachfile='';


	$Mailbody = "  $Simei 様 \n";
	$Mailbody .= "\n";
	$Mailbody .= "こちらは、七福神のメールでビンゴ！運営事務局の鶴丸と申\します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "お問い合わせありがとうございました。 \n";
	$Mailbody .= "このメールは、お問い合わせの控えとなっております。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━\n";
	$Mailbody .= "●ご質問の日付： $now \n";
	$Mailbody .= "●ご質問のジャンル： $Janrunam \n";
	$Mailbody .= "\n";
	$Mailbody .= "●お名前： $Simei \n";
	$Mailbody .= "●メールアドレス： $Email \n";
	$Mailbody .= "\n";
	$Mailbody .= "●ご質問：$Mailnaiyo \n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "★こちら https://www.anetm.com/r/m.php?SC=dsp_qa へ\n";
	$Mailbody .= "  記載されております内容の場合は、ご回答しない場合があります。\n";
	$Mailbody .= "\n";
	$Mailbody .= "★お問合せの内容によっては、ご回答に、日数がかかる場合がございます。\n";
	$Mailbody .= "★予\めご諒承ください。 \n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "大変お手数をおかけいたします。\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "では、失礼致します。\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━\n";
	$Mailbody .= "アイネットマコト (Ainetmakoto)\n";
//	$Mailbody .= "バーチャルコネクション！\n";
//	$Mailbody .= "https://www.anetm.com/m/\n";
	$Mailbody .= "七福神のメールでビンゴ！\n";
	$Mailbody .= "https://www.anetm.com/r/\n";
	$Mailbody .= "━━━━━━━━━……‥‥・・・\n";
$Remote_addr = $_SERVER['REMOTE_ADDR'];
$Http_referer = $_SERVER['HTTP_REFERER'];
$Http_user_agent = $_SERVER['HTTP_USER_AGENT'];



	$Mailbody .= "プラットフォーム\n";
	$Mailbody .= "$Remote_addr\n";
//	#$Mailbody .= "$Http_referer\n";
	$Mailbody .= "$Http_user_agent\n";
 
	$Mailbody .= "\n";


	mail_batmail($from, $fromname, $to, $subject, $Mailbody, $attachfile);






$to='ainetmakoto@gmail.com';

	$Mailbody = "  $Simei 様 \n";
	$Mailbody .= "\n";
	$Mailbody .= "七福神の問い合わせフォームからの問い合わせ \n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "●ご質問の日付： $now \n";
	$Mailbody .= "●ご質問のジャンル： $Janrunam \n";
	$Mailbody .= "\n";
	$Mailbody .= "●お名前： $Simei \n";
	$Mailbody .= "●メールアドレス： $Email \n";
	$Mailbody .= "\n";
	$Mailbody .= "●ご質問：$Mailnaiyo \n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "プラットフォーム\n";
	$Mailbody .= "$Remote_addr\n";
	#$Mailbody .= "$Http_referer\n";
	$Mailbody .= "$Http_user_agent\n";

	mail_batmail($from, $fromname, $to, $subject, $Mailbody, $attachfile);


	$htmlbody .= "        <div align=\"center\"><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">メールでビンゴ！：お問い合わせありがとうございました。</font></b></font><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        <p><font color=\"#FF66CC\">お問い合わせ情報の控えメールを（$Email）宛てに送信いたしました。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	$htmlbody .= "      <br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";
	//$htmlbody .= "          <a href=\"index.htm\">戻る</a><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        </div>\n";



$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;


?>
