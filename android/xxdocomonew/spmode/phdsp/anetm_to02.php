<?php
//sc=anetm_to02
//２ 加盟店リダイレクトインターフェース
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

require_once("$PCMOJPATH/phdsp/get_trk.php");

$htmlbody = '';

//２ 加盟店リダイレクトインターフェース
//の内容で受け取った情報を元に
//３ 決済要求送信インターフェース の部分を作成します

//加盟店パラメータ
//$scptok = $sec.$hour.$min.$year.$mon.$mday;
//$scptok = $year.$mon.$mday.$hour.$min.$sec.$sspoppr;

//$hakkouymd = substr($sspoppr,0,14);
$sspopprno = substr($sspoppr,14,3);
$nextpagrfile = substr($sspoppr,17,(strlen($sspoppr)-17));
$wwwsspno = substr($sspoppr,14,(strlen($sspoppr)-14));

$hour1 = get_trk($hour);
$min1 = get_trk($min);
$sec1 = get_trk($sec);
//$scptok = $sec1.$hour1.$min1.$sspopprno;  //1+1+1+3=6   //
$scptok = $sec1.$hour1.$min1.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する


//妥当性チェック
//１．サイトＩＤが自サイトのものであること
//２．加盟店任意パラメータが存在すること
//３．加盟店任意パラメータの発行から５分以内であること

//１．サイトＩＤが自サイトのものであること
if (file_exists("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php")){
	//商品の簡易情報を表示します。
	//require("$PCMOJPATH/phdsp/dsp_appdtl_voicemusic_page.php");
	require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");
}else{

	//エラー画面
	$AppErrno = 'AER02001';
	require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
	exit;

}


//２．加盟店任意パラメータが存在すること
if ($sspoppr){

	if (file_exists("$PCMOJPATH/sspoppr/$sspoppr")){
	}else{

		//ファイルが存在しない場合５分経過とみなします
		//エラー画面
		//$AppErrno = 'AER02004';
		$AppErrno = 'AER02003';
		require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
		exit;
	}

}else{
//ない場合はエラー

	//エラー画面
	$AppErrno = 'AER02002';
	require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
	exit;

}

//３．加盟店任意パラメータの発行から５分以内であること
//$hkymd = substr($hakkouymd,0,4).'/'.substr($hakkouymd,4,2)'/'..substr($hakkouymd,6,2);
//$hktim = substr($hakkouymd,8,2).':'.substr($hakkouymd,10,2).':'.substr($hakkouymd,12,2);
//
//$dt1 = mktime(substr($hakkouymd,8,2), substr($hakkouymd,10,2), substr($hakkouymd,12,2), substr($hakkouymd,4,2), substr($hakkouymd,6,2), substr($hakkouymd,0,4));
//$dt2 = mktime($hour, $min, $sec, $mday, $mon, $year);
//$timesub = $dt1 - $dt2;
//$timesub /= 60; //分に直す
//$timesub = round($timesub); //四捨五入（切捨て）
//if ($timesub>5){
//５分経過
//
//	//エラー画面
//	$AppErrno = 'AER02003';
//	require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
//	exit;
//
//}

	$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td width=\"10%\">\n";
	$htmlbody .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td width=\"90%\">\n";
	$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "$appsuisyokisyu\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "$appkakaku\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "$appver\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";

$htmlbody .= "<a href=\"kiyaku.html\">利用規約(spモード決済）</a><br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
$htmlbody .= "<form method=\"post\"\n";
$htmlbody .= " action=\"$docomo_call_str\"\n";
$htmlbody .= " name=\"form\">\n";
$htmlbody .= "<image src=\"images/docomospdtlok_download.png\" onClick=\"form.submit();\" />\n";

$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"$sterkn\" />\n";
$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";
$htmlbody .= "<input type=\"hidden\" name=\"sCdno\" value=\"$scdno\" />\n";
$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
$htmlbody .= "</form>\n";

	$htmlbody .= "\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";

//再ダウンロードには、決済済み確認による方法を利用しません。どのみちクッキーが必要だからです
//	$htmlbody .= "すでに、DoCoMo spmode 決済で、ご購入済みのお客様は、以下より再ダウンロードできます。<br />\n";
//	$htmlbody .= "※再ダウンロードが可能な期間は、３０日間です。<br />\n";
//
//	$htmlbody .= "<form method=\"post\"\n";
//	$htmlbody .= " action=\"$docomo_call_str_jis\"\n";
//	$htmlbody .= " name=\"form_jis\">\n";
//	$htmlbody .= "<image src=\"images/docomospdtlok_download_jis.png\" onClick=\"form_jis.submit();\" />\n";
//
//	$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"$sterkn\" />\n";
//	$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";
//	$htmlbody .= "<input type=\"hidden\" name=\"sCdno\" value=\"$scdno\" />\n";
//	$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
//	$htmlbody .= "</form>\n";


	if ($testflg){
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
//		$htmlbody .= "<br />\n";
//		$htmlbody .= "$sc<br />\n";
//		$htmlbody .= "sTerkn: $sterkn<br />\n";
//		$htmlbody .= "sSpcd: $sspcd<br />\n";
//		$htmlbody .= "sCdno: $scdno<br />\n";
//		$htmlbody .= "sCptok: $scptok<br />\n";
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
		$htmlbody .= "test page.\n";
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

//加盟店トークンファイルを作成します。


//一括したデータ記述
$Fnamdocomo=$scptok;

$pointer2=fopen("$PCMOJPATH/scptok/$Fnamdocomo", "a");
flock($pointer2, LOCK_EX);
//fputs($pointer2, $logdatastr);
fflush($pointer2);
fclose($pointer2);

?>
