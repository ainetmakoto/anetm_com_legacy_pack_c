<?php
//sc=anetm_to06
//６ 受付完了インターフェース
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");

require_once("$PCMOJPATH/phdsp/get_trk.php");

//ダミー
//$Vapkdumy='dumy'.$year.$mon.$mday.$hour.$min.$sec;
$Vapkdumy=$min.$sec;

// %2F のデコードが必要
$chkstr = urldecode( $sstkn );


//header( "Content-Type: text/html; Charset=SJIS" );
//header( "Expires: Wed, 31 May 2000 14:59:58 GMT" );

	//現在の日付を取得（例：2009-05-21 23:59:59）
	$acchiduke = date("Y-m-d H:i:s");

	//秒単位になおす（1970年1月1日 00:00:00 から何秒）
	$strto_hiduke = strtotime($acchiduke);

	//n分前にするために (n × 60)秒を引く（今回は5分）
	//n分前にするために (n × 60)秒を引く（今回は7分）
//	$n_hunmae = $strto_hiduke - 5 * 60;
	$n_hunmae = $strto_hiduke - 7 * 60;

	//フォーマットをなおす
//	$n_hunmae = date("Y-m-d H:i:s",$n_hunmae);
	$n_hunmaeYMDTIM = date("YmdH:i:s",$n_hunmae);

	//print "現在の日時：" . $hiduke . "<br>";
	//print "５分前表示 ：" . $n_hunmae;

$logdatastr='';
//チェックして存在があればＯＫ
	//追加した後、検索して１件だけヒットすればＯＫ
//	$PistrKENSAK = "  SSTKN = '$sstkn' ";
	$PistrKENSAK = "  SSTKN = '$chkstr' ";
	$PistrKENSAK .= "  and concat(SP5YMD,SP5TIM) >= '$n_hunmaeYMDTIM' ";   //10以上経過のものは認めません
	$PistrGROUPBY="";
	$PistrORDERBY="";
	$PistrLIMIT="";


	SQL_CHK_DCM6012_ALLKENSAK($PiobjDCMDB_Database);
	if ($intRet ==1){

		$logdatastr = "$Trkymd $Trktim :HIT!:$ipAddress :$PistrKENSAK Dumy=end  \r\n";

		//事象別に記述
		$Fnam3="MB_apache".$Trkymd."_".$fileDatanam."_sp5.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam3", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		$ref = mysql_fetch_array($sth);
		$VSspnm = $ref['SSPNM'];
		$VSstkn = $ref['SSTKN'];

		$VSp5ymd = $ref['SP5YMD'];
		$VSp5tim = $ref['SP5TIM'];

		$VSspsppr = $ref['SSPSPPR'];

		$stype = $ref['STYPE'];

		$year1 = substr($VSp5ymd,0,4);
		$month1 = substr($VSp5ymd,4,2);
		$day1 = substr($VSp5ymd,6,2);
		$hour1 = substr($VSp5tim,0,2);
		$mini1 = substr($VSp5tim,3,2);
		$secon1 = substr($VSp5tim,6,2);

		$regist1 = mktime($hour1,$mini1,$secon1,$month1,$day1,$year1);
		$regist2 = mktime($hour,$min,$sec,$mon,$mday,$year);



//$nextpagrfile = $sscname;
//商品名は、SSPNMの７文字目以降から末尾までです。
//$nextpagrfile = substr($VSspsppr,6,strlen($VSspsppr)-6);

//登録か解除かを文字列
$mymenuflg=substr($VSspsppr,(6+29),3);

//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
$nextpagrfile = substr($VSspsppr,(6+29+3),strlen($VSspsppr)-(6+29+3));


//SUIDが仕込まれている
//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
$SUID=substr($VSspsppr,(0+6),29);
$SuID=$SUID;



//商品の簡易情報を表示します。
//require("$PCMOJPATH/phdsp/dsp_appdtl_voicemusic_page.php");

	if ($mymenuflg == 'del'){
		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile"."del.php");
	}else{
		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");
	}

//require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");




		$time_difference = $regist2-$regist1;
//		$time_difference2 = $time_difference/3600; //分に直します
		$time_difference2 = $time_difference/60; //分に直します
		$time_difference2 = round($time_difference2);  //切捨て
		//２．ユーザー認証応答インターフェースの通知から５分以内であること
		if ($time_difference2 >5){
		//５分以上経過

			//エラー画面
			$AppErrno = 'AER06002';
			require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			exit;

		}



		//１．ドコモ指定パラメータが、ユーザー認証応答インターフェースと同じか？
		if ($VSpric != $spric){

			//エラー画面
			$AppErrno = 'AER06003';
			require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			exit;

		}


	}else{


			$logdatastr = "$Trkymd $Trktim :Err:$intRet:$ipAddress :$PistrKENSAK Dumy=end  \r\n";

			//事象別に記述
			$Fnam3="MB_apache".$Trkymd."_".$fileDatanam."_sp5.txt";

			$pointer=fopen("$PCMOJPATH/tmp/$Fnam3", "a");
			flock($pointer, LOCK_EX);
			fputs($pointer, $logdatastr);
			fflush($pointer);
			fclose($pointer);

			//注文番号が重複、またはノーヒットしているエラー
			$errchkflg=1;


			//エラー画面
			$AppErrno = 'AER06001';
			require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			exit;



	}



$htmlbody = '';

if ($errchkflg){
//エラーがあれば
	//$htmlbody .= "エラーが発生しました。<br />\n";
	//$htmlbody .= "最初からやり直してください。<br />\n";
	//$htmlbody .= "<br />\n";

	//エラー画面
	$AppErrno = 'AER06001';
	require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
	exit;

}else{
//エラーがなければ


	//クッキーの書き込み
	$cok_ret=0;
	$cok_name = $nextpagrfile."sspnm";

	//time()+60*60*24*30 はクッキーの有効期限を 30 日後にセットします。
	$cok_rimit=time()+60*60*24*365;  //360日（一年間有効となります）

	//$cok_ret = setcookie ($cok_name,"$VSspnm",$cok_rimit,"/android/","www.anetm.com");
	$cok_ret = setcookie ($cok_name,"$VSspnm",$cok_rimit,"/android/",".anetm.com");

	//bool setcookie ( string name [, string value [, int expire [, string path
	//     [, string domain [, int secure]]]]] )
	//
	//パラメータ:
	//  name  クッキーの名前
	//  value  クッキーの値
	//  expire  クッキーの有効期限
	//  path  サーバー上での、クッキーを有効としたいパス
	//  domain  クッキーが有効なドメイン
	//  secure  1をセットすると セキュアなHTTPS接続の場合にのみクッキーが
	//    送信されるようになります。 デフォルトは0です
	//返り値:
	//  正常に実行されるとTRUE
	//




	if ($mymenuflg == "apd" ){




		$htmlbody .= "ありがとうございます。<br />\n";
		$htmlbody .= "引き続き、ダウンロードをお願い致します。<br />\n";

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

		$appapkpath = "/home/homepage/docomo_dl_apk/".$appapk;
		$todlpath = "$PCMOJPATH/svo01/".$linkpath;

		$href_todlpath = 'svo01/'.$linkpath;

		//シンボリックリンク作成
		system ("/bin/ln -s $appapkpath $todlpath");
		//$htmldatas .= "ln -s $appapkpath $todlpath";
		system ("/bin/chmod 777 $todlpath ");

		$htmlbody .= "<a href=\"$href_todlpath\">アプリをダウンロード</a><br />\n";
		$htmlbody .= "<br />\n";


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
		$htmlbody .= "\n";

		$htmlbody .= "<a href=\"$href_todlpath\">アプリをダウンロード</a><br />\n";
		$htmlbody .= "<a href=\"$href_todlpath\"><image src=\"images/docomospdownload_download.png\" border=\"0\" ></a><br />\n";
		$htmlbody .= "<br />\n";



	//購入ログを追加で登録しておきます。
	//	$PistrSUID="$SUID";
	//	$Hname="お客様";
	//	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	if ($intRet ==0){
	//		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	}else{
	//		//SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	}

		$PistrSUID="$SUID";
		$PistrCOKNAME="$cok_name";
		$Sspnm=$VSspnm;
		$Cokname=$cok_name;
		SQL_CHK_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		if ($intRet ==0){
			SQL_INS_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		}else{
			SQL_UPD_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		}


	}else{





	//購入ログを追加で登録しておきます。
	//	$PistrSUID="$SUID";
	//	$Hname="お客様";
	//	SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	if ($intRet ==0){
	//		SQL_INS_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	}else{
	//		//SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);
	//	}

		$PistrSUID="$SUID";
		$PistrCOKNAME="$cok_name";
		$Sspnm=$VSspnm;
		$Cokname=$cok_name;
		SQL_CHK_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		if ($intRet ==0){
			SQL_INS_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		}else{
			SQL_UPD_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		}

		//マイメニュー解除は、削除します。
		if ($stype == "USER3" ){
		//マイメニュー解除
	//		SQL_DEL_DCM6013_UNIQKEY($PiobjDCMDB_Database);
			SQL_DEL_DCM6013_UNIQKEYDEL($PiobjDCMDB_Database);
		}


		$htmlbody .= "ありがとうございます。<br />\n";
	//	$htmlbody .= "正常に、マイメニュー登録（無料）が完了しました！。<br />\n";
		$htmlbody .= "正常に、マイメニュー処理が完了しました！。<br />\n";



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
		$htmlbody .= "\n";

		//$htmlbody .= "<a href=\"$PCHOME_10\">トップへ戻る</a><br />\n";
		$htmlbody .= "<br />\n";


	}



}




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
