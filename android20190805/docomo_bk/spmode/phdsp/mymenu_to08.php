<?php
//sc=anetm_to08
//８ 決済中断処理フロー
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

$htmlbody = '';

//$sspopprno = substr($scptok,0,6);
//$nextpagrfile = substr($scptok,6,(strlen($scptok)-6));

//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
$sspopprno = substr($scptok,0,6);
//$sspopprno = substr($scptok,0,(6+29));

//登録か解除かを文字列
$mymenuflg=substr($scptok,(6+29),3);

$nextpagrfile = substr($scptok,(6+29+3),(strlen($scptok)-(6+29+3)));

//if ($mymenuflg == 'del'){
//	$nextpagrfile=$nextpagrfile.'del';
//}

//SUIDが仕込まれている
//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
$SUID=substr($scptok,6,29);
$SuID=$SUID;
	

//require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");
	if ($mymenuflg == 'del'){
		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile"."del.php");
	}else{
		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");
	}

require_once("$PCMOJPATH/phdsp/get_trk.php");
$hour1 = get_trk($hour);
$min1 = get_trk($min);
$sec1 = get_trk($sec);

//$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;
//$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;
//新ＳＰモード対応
//登録はreg 解除はdel を付与して識別する(+3桁）
mt_srand( time() );
//乱数
$RndmsgID = mt_rand(0,500);
$RndmsgID = $RndmsgID+100;


//$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;
$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$RndmsgID.$sscname;
//新ＳＰモード対応


	$htmlbody .= "<font size=\"4\"><b>決済が中断されました。</b></font><br />\n";
	$htmlbody .= "<font color=\"#FF0000\">今回の手続きがキャンセルされました。</font><br />\n";

	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";


//再度決済手続きへ進行でいる状態にする
	$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td width=\"10%\">\n";
	$htmlbody .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td width=\"90%\">\n";
	$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";

	if ($mymenuflg == "apd" ){

		$htmlbody .= "<a href=\"$appmarkethtml\"><image src=\"images/android_download3.png\"  border=\"0\" /></a><br />\n";
		$htmlbody .= "<form method=\"post\"\n";
		$htmlbody .= " action=\"$docomo_call_str\"\n";
		$htmlbody .= " name=\"form\">\n";
		$htmlbody .= "<image src=\"images/docomosp_download3.png\" onClick=\"form.submit();\" />\n";
		$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"01\" />\n";
		$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";
		
		//不要 $htmlbody .= "<input type=\"hidden\" name=\"sSpoppr\" value=\"$sspoppr\" />\n";

		$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
		$htmlbody .= "<input type=\"hidden\" name=\"sNuidset\" value=\"1\" />\n";

		$htmlbody .= "</form>\n";

	}else{

	}

	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "\n";
	$htmlbody .= "$appsuisyokisyu\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "$appkakaku\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "\n";
	$htmlbody .= $appdtlhtml;
	//$htmlbody .= $appscrhtml;



	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"../index.html\">トップへ戻る</a><br />\n";

	if ($testflg){
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
//		$htmlbody .= "<br />\n";
//		$htmlbody .= "$sc<br />\n";
//		$htmlbody .= "sTerkn: $sterkn<br />\n";
//		$htmlbody .= "sSpcd: $sspcd<br />\n";
//		$htmlbody .= "sSpnm: $sspnm<br />\n";
//		$htmlbody .= "sCdno: $scdno<br />\n";
//		$htmlbody .= "sCptok: $scptok<br />\n";
//		$htmlbody .= "sSpsppr: $sspsppr<br />\n";
//		$htmlbody .= "sSpoppr: $sspoppr<br />\n";
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
		$htmlbody .= "test page.\n";
	}

	//エラー画面
	$AppErrno = 'AER08001';
	//エラーをファイルに記録します(終了しません)
	require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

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
		$Fnamdocomo=$sspoppr;

		$pointer2=fopen("$PCMOJPATH/sspoppr/$Fnamdocomo", "a");
		flock($pointer2, LOCK_EX);

		//fputs($pointer2, $logdatastr);
//新ＳＰモード対応。ドコモとanetm.comのサーバー間通信時は、クッキーなし。セッション情報は、ユーザーとは共有できないからです。
//テキストファイルにSUIDを記録します。
		fputs($pointer2, $SUID);

		fflush($pointer2);
		fclose($pointer2);

?>
