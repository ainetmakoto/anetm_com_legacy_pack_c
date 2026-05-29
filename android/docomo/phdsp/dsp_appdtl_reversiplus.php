<?php
//sc=anetm_to02
//２ 加盟店リダイレクトインターフェース
//の内容で受け取った情報を元に
//３ 決済要求送信インターフェース の部分を作成します

//注文番号を生成するための一時キーを生成します
/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

$appname='reversiplus';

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


if ($newif==1){
//新インターフェース


	//新ＳＰモード対応
	//登録はreg 解除はdel を付与して識別する(+3桁）
	mt_srand( time() );
	//乱数
	$RndmsgID = mt_rand(0,500);
	$RndmsgID = $RndmsgID+100;


	//$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;
	$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$RndmsgID.$sscname;
	//新ＳＰモード対応

}else{
//旧インターフェース（現行）

	$sspoppr = $year.$mon.$mday.$hour.$min.$sec.$sec1.$hour1.$min1.$sscname;

}


$htmlbody = '';


//$sSpoppr = '';
//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");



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
$scptok = $sec1.$hour1.$min1.$RndmsgID.$SUID.'apd'.$wwwsspno;  //1+1+1+可変=3>   //次もページ参照する


	//新ＳＰモード対応、購入履歴を確認しています。
	//SUID で検索して、該当の商品のクッキーをすべて作成します。
	//追加した後、検索して１件だけヒットすればＯＫ
	if (strlen($SUID)>=29 && ($sspnm =='' || strlen($sspnm)==0 )  ){ 
		$PistrSUID=$SUID;
		$PistrCOKNAME=$appname."sspnm";
		SQL_CHK_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		if ($intRet>0  ){
			$ref = mysql_fetch_array($sth);
			$sspnm = $ref['SSPNM'];
		}else{
			$sspnm="";
		}
	}
	//新ＳＰモード対応、購入履歴を確認しています。




	if ($sspnm != ''){
	//記録されている最新の注文番号を発見できた場合は、それがそれが存在するかどうかを調べます
	//存在していれば、再ダウンロード可能なページへ誘導します。

		//SQL ロード
		require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

		//追加した後、検索して１件だけヒットすればＯＫ
		$PistrSSPNM=$sspnm;
		SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

		if ($intRet ==1 ){

			//ヒットしたら、値を取得します。
			$ref = mysql_fetch_array($sth);
			$VSspnm = $ref['SSPNM'];
			$VSdate = $ref['SDATE'];
			$VSpric = $ref['SPRIC'];
			$VSspsppr = $ref['SSPSPPR'];
			$year1 = substr($VSdate,0,4);
			$month1 = substr($VSdate,5,2);
			$day1 = substr($VSdate,8,2);
			$hour1 = substr($VSdate,11,2);
			$mini1 = substr($VSdate,14,2);
			$secon1 = substr($VSdate,17,2);

			$Vapkdumy=$min.$sec."rep";
			$nextpagrfile=$appname;
			//確認できたので、再ダウンロードのリンクを作成してダウンロード可能にします。

			//ブックマークによる不正をなくすならば、ここで実績確認を行って支払済みであればＯＫ
			//もしくは、一時的なリンクファイル(シンボリックリンク)を作成して、
			//サイトをリダイレクトしてダウンロードさせる
			//シンボリックリンクは、１０分で消滅する
			//ファイルの先頭に 分_注文番号.apk としよう
			if ($min>=0 and $min<10){
				$minnam='00';
			}
			if ($min>=10 and $min<20){
				$minnam='10';
			}
			if ($min>=20 and $min<30){
				$minnam='20';
			}
			if ($min>=30 and $min<40){
				$minnam='30';
			}
			if ($min>=40 and $min<50){
				$minnam='40';
			}
			if ($min>=50 and $min<60){
				$minnam='50';
			}
			$linkpath = $minnam.'_'.$Vapkdumy.'_'.$nextpagrfile.'.apk';

			//spmode/ にリンクを張ります
			$appapkpath = "/home/homepage/docomo_dl_apk/".$appapk;
			$todlpath = "$PCMOJPATH/spmode/svo01/".$linkpath;

			$href_todlpath = 'spmode/svo01/'.$linkpath;

			//シンボリックリンク作成
			system ("/bin/ln -s $appapkpath $todlpath");
			//$htmldatas .= "ln -s $appapkpath $todlpath";
			system ("/bin/chmod 777 $todlpath ");

			$htmlbody .= "すでにお客様はご購入頂いております。<br />\n";
			$htmlbody .= "再ダウンロードが可能な期間中ですので、以下より再ダウンロードが出来ます。<br />\n";
			$htmlbody .= "<a href=\"$href_todlpath\">アプリを再ダウンロード</a><br />\n";
			$htmlbody .= "<br />\n";


			$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
			$htmlbody .= " <tr>\n";
			$htmlbody .= "  <td width=\"10%\">\n";
			$htmlbody .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
			$htmlbody .= "  </td>\n";
			$htmlbody .= "  <td width=\"90%\">\n";
			$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
			$htmlbody .= "$appver\n";
			$htmlbody .= "  </td>\n";
			$htmlbody .= " </tr>\n";
			$htmlbody .= "</table>\n";
			$htmlbody .= "\n";

			$htmlbody .= "<a href=\"$href_todlpath\">アプリを再ダウンロード</a><br />\n";
			$htmlbody .= "<a href=\"$href_todlpath\"><image src=\"images/docomospdownload_download.png\" border=\"0\" ></a><br />\n";
			$htmlbody .= "<br />\n";
			$htmlbody .= "以下は、新規ご購入をされる場合の手続きとなります。<br />\n";
			$htmlbody .= "<br />\n";

		}

	}


	$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td width=\"10%\">\n";
	//$htmlbody .= "   <img src=\"../../vml/images/voicemusiclite.jpg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td width=\"90%\">\n";
	$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
	$htmlbody .= "<a href=\"$appmarkethtml\"><image src=\"images/android_download3.png\"  border=\"0\" /></a><br />\n";


//本番にするときにコメントをはずす

	$htmlbody .= "<form method=\"post\"\n";
	$htmlbody .= " action=\"$docomo_call_str\"\n";
	$htmlbody .= " name=\"form\">\n";
	$htmlbody .= "<image src=\"images/docomosp_download3.png\" onClick=\"form.submit();\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"01\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";

if ($newif==1){
//新インターフェース

	$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sNuidset\" value=\"1\" />\n";

}else{
//旧インターフェース（現行）

	$htmlbody .= "<input type=\"hidden\" name=\"sSpoppr\" value=\"$sspoppr\" />\n";

}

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





	$htmlbody .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td width=\"10%\">\n";
	//$htmlbody .= "   <img src=\"../../vml/images/voicemusiclite.jpg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td width=\"90%\">\n";
	$htmlbody .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
//	$htmlbody .= "<a href=\"$appmarkethtml\"><image src=\"images/android_download3.png\"  border=\"0\" /></a><br />\n";

//本番にするときにコメントをはずす

	$htmlbody .= "<form method=\"post\"\n";
	$htmlbody .= " action=\"$docomo_call_str\"\n";
	$htmlbody .= " name=\"formfutta\">\n";
	$htmlbody .= "<image src=\"images/docomosp_download3.png\" onClick=\"form.submit();\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sTerkn\" value=\"01\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sSpcd\" value=\"$sspcd\" />\n";

if ($newif==1){
//新インターフェース

	$htmlbody .= "<input type=\"hidden\" name=\"sCptok\" value=\"$scptok\" />\n";
	$htmlbody .= "<input type=\"hidden\" name=\"sNuidset\" value=\"1\" />\n";

}else{
//旧インターフェース（現行）

	$htmlbody .= "<input type=\"hidden\" name=\"sSpoppr\" value=\"$sspoppr\" />\n";

}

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


	if ($testflg){
//		$htmlbody .= "$sec1.$hour1.$min1 $sec.$hour.$min\n";
//		$htmlbody .= "<br />\n";
//		$htmlbody .= "$sc<br />\n";
//		$htmlbody .= "sSpcd: $sspcd<br />\n";
//		$htmlbody .= "sSpoppr: $sspoppr<br />\n";
//		$htmlbody .= "sspnm:$sspnm<br />\n";

		//$htmlbody .= "<br />\n";
		//$htmlbody .= "この商品の購入情報を消去する（Cookie 削除）<br />\n";
		//$htmlbody .= "<br />\n";

		$htmlbody .= "test page.\n";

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


if ($newif==1){
//新インターフェース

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


		//都度課金も、マイメニュー登録と同様に
		//docomo 側の クッキーが参照できないので、ファイルに記述された内容で、新ＳＰか旧ＳＰかを判断させよう！
		$Fnamdocomo=$SUID; //新ＳＰＩＦを使うフラグファイル名
		if (file_exists("$PCMOJPATH/spmode/newif/$Fnamdocomo")){
			$pointer3=fopen("$PCMOJPATH/spmode/newif/$Fnamdocomo", "w");
		}else{
			$pointer3=fopen("$PCMOJPATH/spmode/newif/$Fnamdocomo", "a");
		}
		flock($pointer3, LOCK_EX);
		fputs($pointer3, "1");
		fflush($pointer3);
		fclose($pointer3);

}else{
//旧インターフェース（現行）

		//一括したデータ記述
		$Fnamdocomo=$sspoppr;

		$pointer2=fopen("$PCMOJPATH/spmode/sspoppr/$Fnamdocomo", "a");
		flock($pointer2, LOCK_EX);

		//fputs($pointer2, $logdatastr);
//新ＳＰモード対応。ドコモとanetm.comのサーバー間通信時は、クッキーなし。セッション情報は、ユーザーとは共有できないからです。
//テキストファイルにSUIDを記録します。
		fputs($pointer2, $SUID);

		fflush($pointer2);
		fclose($pointer2);

}




?>
