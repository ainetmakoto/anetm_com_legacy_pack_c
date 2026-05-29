<?php
//sc=dsp_retpassok
//パスワード通知完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");


$htmldatas = '';


/////////////


$url= $PCSSL_10."/".$PCPHPNAME_00."?SC=dsp_appstart";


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




	//引数に値をセット
	$PistrEMAIL = $Email;		  
	//メンバーＩＤのチェック
	SQL_CHK_RGM6010_EMAIL($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

		$InputErrMsg1 = "メールアドレスが登録されていません。";
		DSP_INPUTERRMSG();

	}else{
	//検索ＯＫ

		//脱会後、同じメールアドレスと同じパスワードでやった場合を考慮していなかった。
		
		while($ref = mysql_fetch_array($sth)) {

		       	$MembID = $ref['MEMBID'];
		       	$Email = $ref['EMAIL'];
		       	$Hname = $ref['HNAME'];
		       	$Login = $ref['LOGIN'];
		       	$Membsts = $ref['MEMBSTS'];
		       	$Ybnno = $ref['YBNNO'];
		       	$Pass = $ref['PASS'];

			if ($Membsts == $PCMEMBSTS_10){

				//同時に、このユーザー宛てにパスワードメールを配信する
				//require "$PCMOJPATH/MAIL/MAIL_RETPASS.CGI";
				//MAIL_RETPASS();
				require_once("./phmail/mail_retpass.php");
				mail_retpass($Email,$Hname,$url,$MembID,$Pass,$Email);

				break;
			}

		}


	}


	if ($Membsts == $PCMEMBSTS_30){
	//解約されています


		//メンバーｽﾃｰﾀｽチェック
		//$PistrMEMBSTS = $Membsts;
		//CHK_DUPMEMBSTSCHK();
		//開発中。本来なら、解約状態から復帰できるようにする


		$InputErrMsg1 = "メールアドレスまたはパスワード登録されていません。";
		//$InputErrMsg2 = "不正なオペレーションが実行されています。";
		//$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();

	

	}
	else{


	}





	$htmlbody .= "        <div align=\"center\"><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご利用ありがとうございました。</font></b></font><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        <p><font color=\"#FF66CC\">確認メールを（".$Email."）宛てに送信いたしました。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	$htmlbody .= "      <br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <a href=\"index.php\">戻る</a><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        </div>\n";



/////////////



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
