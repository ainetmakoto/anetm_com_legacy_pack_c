<?php
//sc=dsp_newreg
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");


$htmldatas = '';





$htmlbody .= "                <a name=\"NEWREG\">・</a>\n";
$htmlbody .= "\n";
$htmlbody .= "                <br>\n";
$htmlbody .= "                  はじてめご参加される方は、下記の登録を行ってください。<br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        ご登録されたメールアドレスへ、ビンゴの抽選状況をお知らせいたします。<br>\n";
$htmlbody .= "        また、ハンドル名は、ランキングで公開されます。賞品の当選案内にも利用いたします。<br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        ご登録いただいたお客様専用のユーザールームを設けております。<br>\n";
$htmlbody .= "        ユーザールームへログインする際、お客様の設定されましたパスワードで利用できる（ログインできる）ようになっておりますので、パスワードの設定も、下記でお願いいたします。<br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        必ず、<a href=\"m.php?SC=dsp_kiyaku\">規約</a>をお読みください。<a href=\"m.php?SC=dsp_kiyaku\">規約</a>に同意されました場合は、下記のご登録をお願いいたします。 \n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
$htmlbody .= "          <tr>\n";
$htmlbody .= "            <td>\n";
$htmlbody .= "			        <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
$htmlbody .= "          <tr> \n";
$htmlbody .= "            <td width=\"5%\">　 </td>\n";
$htmlbody .= "            <td width=\"95%\"> \n";
$htmlbody .= "              <form action=m.php method=POST name=Form>\n";
$htmlbody .= "                <input type=\"hidden\" name=AC value=\"\" >\n";
$htmlbody .= "                <input type=\"hidden\" name=SC value=\"dsp_newregkaku\" >\n";
$htmlbody .= "                <input type=\"hidden\" name=MEMBID value=\"ZZZZZZZZZZ\" >\n";
$htmlbody .= "                <input type=\"hidden\" name=OYAMEMBID value=\"\" >\n";
$htmlbody .= "                <input type=\"hidden\" name=\"SYID\" value=\"\" >\n";
$htmlbody .= "                <input type=\"hidden\" value =\"\"  name=\"NYMD\" >\n";
$htmlbody .= "                <input type=\"hidden\" value =\"\"  name=\"NTIM\" >\n";

//紹介用のクッキーがセットされている場合は、
if (strlen($o)>0){
	$htmlbody .= "                <input type=hidden name=\"age\" value=\"$o\">\n";
}else{
	$htmlbody .= "                <input type=hidden name=\"age\" >\n";
}

$htmlbody .= "                <input type=hidden name=\"adspd\" >\n";
$htmlbody .= "                <input type=\"hidden\" name=\"CKE\" size=60>\n";
//$htmlbody .= "              <input type=\"hidden\" name=\"devtkn\" value=\"\" />\n";
$htmlbody .= "        <input type=\"hidden\" name=\"z\" value=\"no\" ><br>\n";
$htmlbody .= "                <a name=\"NEWTRK\">七福神のメールでビンゴ！<br>\n";
$htmlbody .= "                <br>\n";
$htmlbody .= "                </a>\n";

$htmlbody .= "<strong>お名前(ペンネーム、ハンドル名)</strong><br>\n";
$htmlbody .= "<input type=\"text\" name=\"UPDHNAME\" value=\"\" size=\"40\" />\n";
$htmlbody .= "<br>\n";
//$htmlbody .= "例）ビンゴ太郎<br>\n";
$htmlbody .= "ログイン後に本サイトで表示されるお名前です。<br />\n";
//$htmlbody .= "※全角最大２０文字まで。<br />\n";
//$htmlbody .= "<br />\n";
//$htmlbody .= "本人確認の簡易的なものとなります。<br />\n";
//$htmlbody .= "ランキング等、他の人に上記のお名前(ペンネーム、ハンドル名)が公開されます。<br />\n";
//$htmlbody .= "空欄には出来ません。<br />\n";
$htmlbody .= "<br>\n";

$htmlbody .= "<strong>メールアドレス</strong><br>\n";
$htmlbody .= "<input type=\"text\" name=\"UPDEMAIL\" value=\"\" size=\"40\" />\n";
$htmlbody .= "<br>\n";
//$htmlbody .= "例）user@anetm.com<br>\n";
$htmlbody .= "パスワードの設定や賞品当選案内など諸連絡や本人所在確認で使用されます。<br>\n";
//$htmlbody .= "※全角最大２０文字まで。<br />\n";
//$htmlbody .= "<br />\n";
$htmlbody .= "一般公開されることはありません。<br>\n";
//$htmlbody .= "空欄には出来ません。存在するメールアドレスでなければなりません。存在しない場合は削除されます。<br />\n";
$htmlbody .= "<br>\n";

$htmlbody .= "<strong>パスワード</strong><br>\n";
$htmlbody .= "<input type=\"password\" name=\"UPDPASS\" value=\"\" size=\"16\" maxlength=\"8\" />\n";
$htmlbody .= "<br>\n";
$htmlbody .= "ログインする際に入力するパスワードをお決めください。<br>\n";
$htmlbody .= "半角英数字4桁～8桁 空欄には出来ません。<br>\n";
$htmlbody .= "<br>\n";

$htmlbody .= "                <br>\n";
$htmlbody .= "                <input type=\"checkbox\" name=\"YKOKUMGZ\" checked>\n";
$htmlbody .= "【予告】七福神のメールでビンゴ！を受け取る（事前にビンゴの抽選番号を３つお伝えします。ビンゴチャンス拡大！）\n";
$htmlbody .= "\n";
$htmlbody .= "                <p align=\"center\"><font size=\"2\"><br>\n";
$htmlbody .= "                  </font> \n";
$htmlbody .= "                  <input type=\"submit\" name=\"Submitm\" value=\"応募登録（無料）\" \n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009900; color:#FFFFFF\"\n";
$htmlbody .= ">\n";
$htmlbody .= "                  <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009900; color:#FFFFFF\"\n";
$htmlbody .= ">\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                </p>\n";
$htmlbody .= "              </form>\n";
$htmlbody .= "            </td>\n";
$htmlbody .= "          </tr>\n";
$htmlbody .= "        </table>\n";
$htmlbody .= "\n";



/*
$htmlbody .= "<form method=\"post\"\n";
$htmlbody .= " action=\"$docomo_call_str\"\n";
$htmlbody .= " name=\"form\">\n";

$htmlbody .= "<input type=\"hidden\" name=\"SC\" value=\"dsp_newregok\" />\n";

$htmlbody .= "お名前(ペンネーム、ハンドル名)<br />\n";
$htmlbody .= "<input type=\"text\" name=\"UPDHNAME\" value=\"$Hname\" />\n";
$htmlbody .= "docomo ID ログイン後に本サイトで表示されるお名前です。<br />\n";
$htmlbody .= "※全角最大２０文字まで。<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "本人確認の簡易的なものとなります。<br />\n";
$htmlbody .= "今後ランキング等のサービスが開始された場合には、他の人に上記のお名前(ペンネーム、ハンドル名)が公開される場合があります。<br />\n";
$htmlbody .= "空欄には出来ません。空欄の場合は、デフォルトの表示になります。<br />\n";

$htmlbody .= "<image src=\"images/docomosp_myupdreg.png\" onClick=\"form.submit();\" />\n";


$htmlbody .= "</form>\n";
*/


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
