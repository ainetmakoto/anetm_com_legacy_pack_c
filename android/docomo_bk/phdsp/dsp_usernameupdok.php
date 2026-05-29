<?php
//sc=dsp_usernameupd
//docomo id ログイン中の名前を変更する画面を表示

//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

if (strlen($SUID)>=29){

}else{

	//エラー
	exit;

}



$errno=0;
$errmsg="";

//空白除去
$Updhname=trim($Updhname);


//ソなどの化け対策
//$Updhname =  str_replace("\\","\\\\",$Updhname);

/*
$Updhname = strtr(
  mb_convert_kana($Updhname, 'AKV' ,'SJIS'),
  array(
    ' ' => '　', //半角空白→全角空白
    '!' => '！', //
    '"' => '”', //
    '#' => '＃', //
    '$' => '＄', //
    '%' => '％', //
    '&' => '＆', //
    "'" => '’', //
    '(' => '（', //
    ')' => '）', //
    '-' => '－', //
    '+' => '＋', //
    '[' => '［', //
    ']' => '］', //
    '{' => '｛', //
    '}' => '｝', //
    '*' => '＊', //
    '/' => '／', //
    '<' => '＜', //
    '>' => '＞', //
    ',' => '，', //
    '.' => '．', //
    '_' => '＿', //
    '^' => '＾', //
    '|' => '｜', //
    '=' => '＝', //
    ':' => '：', //
    ';' => '；', //
    '?' => '？', //
    '\\' => '￥', //
    '~' => '～' //半角チルダ→全角波ダッシュ（でいいのか？）
  )
);
*/



//エラーチェックを行います。
if (strlen($Updhname)==0 && $errno==0){
	$errno=1;
	$errmsg="文字の入力がありません。";
}

if (strlen($Updhname)>20 && $errno==0){
	$errno=2;
	$errmsg="文字の入力が文字数オーバーしています。";
}

/*
$len = strlen($Updhname);
$mblen = mb_strlen($Updhname, 'SJIS') * 2;
// UTF-8の場合は全角を3文字カウントするので「* 3」にする
// $mblen = mb_strlen($text, "UTF-8") * 3;

if($len != $mblen){
   // echo "半角が混ざっています。";

	$errno=3;
	$errmsg="使用できない文字 を入力しています。";

}else{
  //  echo "全角のみです。";
}
*/



//エラーが無ければ更新します
if ($errno==0){

//	$Updhname=COV_SINGQSTR22011($Updhname);  // \ マークがＤＢに記録されなくなってしまう
	$Updhname=COV_SINGQSTR2($Updhname);

	$Hname=$Updhname;

	$PistrSUID="$SUID";
	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	if ($intRet ==0){
		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}else{
		$ref = mysql_fetch_array($sth);
		SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	}


	$htmldatas = '';



	$htmlbody .= "<font color=\"#0000FF\" size=\"4\" ><b>有難うございます！</b></font><br />\n";
	$htmlbody .= "<br />\n";

	$htmlbody .= "お名前(ペンネーム、ハンドル名)<br />\n";
	$htmlbody .= "が更新登録されました。\n";
	$htmlbody .= "（docomo ID ログイン後に本サイトで表示されるお名前です。）<br />\n";
	$htmlbody .= "<br />\n";




	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";


	$PistrSUID="$SUID";
	$Hname="お客";
	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	if ($intRet ==0){
	}else{
		$ref = mysql_fetch_array($sth);
		$Hname = $ref['HNAME'];
	}

	$Hname=COV_TAGSTR($Hname);
	//$Hname=htmlspecialchars($Hname);

	//$Hname =  str_replace("\\'","'",$Hname);
	//名前を記憶します。
	$_SESSION['HNAME'] = $Hname;
	$HNAME = $Hname;


}else{
//エラーがありました。

	$htmldatas = '';



	$htmlbody .= "登録にエラーがあります。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<font color=\"#FF0000\" ><b>$errmsg</b></font><br />\n";
	$htmlbody .= "<br />\n";

	$htmlbody .= "<form method=\"post\"\n";
	$htmlbody .= " action=\"$docomo_call_str\"\n";
	$htmlbody .= " name=\"form\">\n";

	$htmlbody .= "<input type=\"hidden\" name=\"SC\" value=\"dsp_usernameupdok\" />\n";

	$htmlbody .= "お名前(ペンネーム、ハンドル名)<br />\n";
	$htmlbody .= "<input type=\"text\" name=\"UPDHNAME\" value=\"$Updhname\" />\n";
	$htmlbody .= "docomo ID ログイン後に本サイトで表示されるお名前です。<br />\n";
	$htmlbody .= "※半角、全角最大２０文字まで。半角英数字と全角文字が入力可能。記号や半角カナはダメです。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "本人確認の簡易的なものとなります。<br />\n";
	$htmlbody .= "今後ランキング等のサービスが開始された場合には、他の人に上記のお名前(ペンネーム、ハンドル名)が公開される場合があります。<br />\n";
	$htmlbody .= "空欄には出来ません。空欄の場合は、デフォルトの表示になります。<br />\n";

	$htmlbody .= "<image src=\"images/docomosp_myupdreg.png\" onClick=\"form.submit();\" />\n";


	$htmlbody .= "</form>\n";



	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";

}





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
