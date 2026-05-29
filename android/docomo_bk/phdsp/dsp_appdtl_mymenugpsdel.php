<?php
//sc=anetm_to02
//２ 加盟店リダイレクトインターフェース
//の内容で受け取った情報を元に
//３ 決済要求送信インターフェース の部分を作成します

//注文番号を生成するための一時キーを生成します
/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

$appname='mymenugps';

///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////



//クッキーの読み込み
$sspnm = '';
if (isset($_COOKIE[$appname."sspnm"])){
	$sspnm = $_COOKIE[$appname."sspnm"];
}
require("$PCMOJPATH/spmode/phdsp/chk_appdata_$appname.php");




require_once("$PCMOJPATH/spmode/phdsp/get_trk.php");
$hour1 = get_trk($hour);
$min1 = get_trk($min);
$sec1 = get_trk($sec);


//新ＳＰモード対応
//登録はreg 解除はdel を付与して識別する(+3桁）
mt_srand( time() );
//乱数
$RndmsgID = mt_rand(0,500);
$RndmsgID = $RndmsgID+100;


//$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;
$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$RndmsgID.$sscname;
//新ＳＰモード対応

$htmlbody = '';


//$sSpoppr = '';


	$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td width=\"10%\">\n";
	//$htmlbody .= "   <img src=\"../../vml/images/voicemusiclite.jpg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "   <img src=\"$apptitkeimg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td width=\"90%\">\n";
	$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
	//$htmlbody .= "<a href=\"$appmarkethtml\"><image src=\"images/docomosp_mydel.png\"  border=\"0\" /></a><br />\n";


//本番にするときにコメントをはずす

	$htmlbody .= "<form method=\"post\"\n";
	$htmlbody .= " action=\"$docomo_call_str\"\n";
	$htmlbody .= " name=\"form\">\n";
	$htmlbody .= "<image src=\"images/docomosp_mydel.png\" onClick=\"form.submit();\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"01\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";


//	$htmlbody .= "<input type=\"hidden\" name=\"sSpoppr\" value=\"$sspoppr\" />\n";

//加盟店パラメータ
//$scptok = $sec.$hour.$min.$year.$mon.$mday;
//$scptok = $year.$mon.$mday.$hour.$min.$sec.$sspoppr;

//$hakkouymd = substr($sspoppr,0,14);
$sspopprno = substr($sspoppr,14,3);
$nextpagrfile = substr($sspoppr,17,(strlen($sspoppr)-17));
//新ＳＰモード対応
//$wwwsspno = substr($sspoppr,14,(strlen($sspoppr)-14));
$wwwsspno = substr($sspoppr,17,(strlen($sspoppr)-17));
//新ＳＰモード対応

$hour1 = get_trk($hour);
$min1 = get_trk($min);
$sec1 = get_trk($sec);
//$scptok = $sec1.$hour1.$min1.$sspopprno;  //1+1+1+3=6   //
//$scptok = $sec1.$hour1.$min1.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する

//新ＳＰモードでは、$SUIDをからめます(29桁)
//$scptok = $sec1.$hour1.$min1.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する
//$scptok = $sec1.$hour1.$min1.$SUID.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する

//登録はreg 解除はdel を付与して識別する(+3桁）
$scptok = $sec1.$hour1.$min1.$RndmsgID.$SUID.'del'.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する

	$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sNuidset\" value=\"1\" />\n";


	$htmlbody .= "</form>\n";

//本番にするときにコメントをはずす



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
	$htmlbody .= $appdtlhtml;
	$htmlbody .= $appscrhtml;
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= $appdtlhtml2;
	$htmlbody .= "<br />\n";




	if ($testflg){
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
//		$htmlbody .= "<br />\n";
//		$htmlbody .= "$sc<br />\n";
//		$htmlbody .= "sSpcd: $sspcd<br />\n";
//		$htmlbody .= "sSpoppr: $sspoppr<br />\n";
//		$htmlbody .= "sspnm:$sspnm<br />\n";
//		$htmlbody .= "scptok:$scptok<br />\n";
//		$htmlbody .= "wwwsspno:$wwwsspno<br />\n";

		//$htmlbody .= "<br />\n";
		//$htmlbody .= "この商品の購入情報を消去する（Cookie 削除）<br />\n";
		//$htmlbody .= "<br />\n";

//		$htmlbody .= "test page.\n";

		//削除クッキーの書き込み
		$cok_ret=0;
		$cok_name = $nextpagrfile."sspnm";
		$cok_rimit=time() - 1800;  //昔の値にして削除します。
		//$cok_ret = setcookie ($cok_name,"$VSspnm",$cok_rimit,"/android/",".anetm.com");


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


//加盟店任意パラメータファイルを作成します。


		//一括したデータ記述
		$Fnamdocomo=$scptok; //こちらは廃止→ $sspoppr;

		$pointer2=fopen("$PCMOJPATH/spmode/sspoppr/$Fnamdocomo", "a");
		flock($pointer2, LOCK_EX);
		//fputs($pointer2, $logdatastr);

//新ＳＰモード対応。ドコモとanetm.comのサーバー間通信時は、クッキーなし。セッション情報は、ユーザーとは共有できないからです。
//テキストファイルにSUIDを記録します。
		fputs($pointer2, $SUID);

		fflush($pointer2);
		fclose($pointer2);


?>
