<?php
//sc=anetm_to05
//５ ユーザー認証応答インターフェース
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to05.php?SC=anetm_to05&sSpnm=DatasSpnm&sSpsppr=DatasSpsppr&sSlcd=DatasSlcd&sDate=DatasDate&sType=DatasType&sPric=DatasPric&sStkn=DatasStkn

//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

require_once("$PCMOJPATH/phdsp/docomo_ipadress.php");

$htmlbody = '';

//５ ユーザー認証応答インターフェース
//の内容で受け取った情報を元に
//応答コードを作成します（ユーザー側には画面は出ません。あくまでドコモサーバーへのレスポンスになります）

$errchkflg=0;


if (chk_docomo_ipadress()){


	//接続元ＩＰアドレスをドコモサーバに制限すること
	//エラー画面
	$AppErrno = 'AER05005';
	//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
	//exit;
	$errchkflg=1;

	//エラーをファイルに記録します(終了しません)
	require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

	
	//終了
	$htmlbody = "Result=NG\n";
	echo $htmlbody;
	exit;

}

	//実績確認のときは、加盟店注文番号はセットされていない
	if ($stype == "USER"){
	//購入

		//追加した後、検索して１件だけヒットすればＯＫ
		$PistrSSPNM=$sspnm;
		SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

	}else if ($stype == "USER12"){
	//購入(マイメニューの無料登録)

		//追加した後、検索して１件だけヒットすればＯＫ
		$PistrSSPNM=$sspnm;
		SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

	}else if ($stype == "USER3"){
	//購入(マイメニューの解除)

		//追加した後、検索して１件だけヒットすればＯＫ
		//$PistrSSPNM=$sspnm;
		//SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);
		$PistrKENSAK = "  SSLCD = '$sslcd' ";
		$PistrGROUPBY="";
		$PistrORDERBY=" NKYYMD desc,NKYTIM desc ";
		$PistrLIMIT="";
		SQL_CHK_DCM6012_ALLKENSAK($PiobjDCMDB_Database);


	}else if ($stype == "USER11"){
	//実績確認

		//追加した後、検索して１件だけヒットすればＯＫ
		$PistrKENSAK = "  SSLCD = '$sslcd' ";
		$PistrGROUPBY="";
		$PistrORDERBY="";
		$PistrLIMIT="";
		SQL_CHK_DCM6012_ALLKENSAK($PiobjDCMDB_Database);


	}


if ($stype == "USER11" ){

	if ($intRet >=1){
	//存在すればＯＫ

		//注文番号を取得してサイド検索する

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



		$PistrSSPNM=$VSspnm;
		$PistrSTYPE=$stype;
		$PistrSSLCD=$sslcd;
		$PistrSSTKN=$sstkn;
		SQL_UPD_DCM6012_SP05_SSPNM_UPD_SSTKN($PiobjDCMDB_Database);


	}else{

		//注文番号が重複しているエラー
		//エラー画面
		$AppErrno = 'AER05001';
		//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
		//exit;
		$errchkflg=1;

		//エラーをファイルに記録します(終了しません)
		require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

		//終了
		$htmlbody = "Result=NG\n";
		echo $htmlbody;
		exit;


	}

}else if ($stype == "USER3" ){
//マイメニュー解除

	if ($intRet >=1){
	//存在すればＯＫ

		//注文番号を取得してサイド検索する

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

		$PistrSSPNM=$VSspnm;
		$PistrSTYPE=$stype;
		$PistrSSLCD=$sslcd;
		$PistrSSTKN=$sstkn;
		SQL_UPD_DCM6012_SP05_SSPNM_UPD_SSTKN($PiobjDCMDB_Database);

	}else{

		//注文番号が重複しているエラー
		//エラー画面
		$AppErrno = 'AER05031';
		//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
		//exit;
		$errchkflg=1;

		//エラーをファイルに記録します(終了しません)
		require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

		//終了
		$htmlbody = "Result=NG\n";
		echo $htmlbody;
		exit;


	}

}else{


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
		//2001/01/01 11:11:11

		$regist1 = mktime($hour1,$mini1,$secon1,$month1,$day1,$year1);
		$regist2 = mktime($hour,$min,$sec,$mon,$mday,$year);

		$time_difference = $regist2-$regist1;
//		$time_difference2 = $time_difference/3600; //分に直します
		$time_difference2 = $time_difference/60; //分に直します
		$time_difference2 = round($time_difference2);  //切捨て
		//４．決済要求日時パラメータと本リクエストを受けた実時間差が５分以内
		if ($time_difference2 >5){
		//５分以上経過


			//エラー画面
			$AppErrno = 'AER05004';
			//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			//exit;
			$errchkflg=1;

			//エラーをファイルに記録します(終了しません)
			require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

	
			//終了
			$htmlbody = "Result=NG\n";
			echo $htmlbody;
			exit;


		}

		//２．決済金額が改ざんされていないこと
		if ($VSpric != $spric){

			//エラー画面
			$AppErrno = 'AER05002';
			//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			//exit;
			$errchkflg=1;

			//エラーをファイルに記録します(終了しません)
			require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

	
			//終了
			$htmlbody = "Result=NG\n";
			echo $htmlbody;
			exit;


		}

		//３．加盟店指定パラメータが、注文情報応答インターフェースと同じ
		if ($VSspsppr != $sspsppr){

			//エラー画面
			$AppErrno = 'AER05003';
			//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			//exit;
			$errchkflg=1;

			//エラーをファイルに記録します(終了しません)
			require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

	
			//終了
			$htmlbody = "Result=NG\n";
			echo $htmlbody;
			exit;

		}


		$PistrSTYPE=$stype;
		$PistrSSLCD=$sslcd;
		$PistrSSTKN=$sstkn;
		SQL_UPD_DCM6012_SP05_SSPNM_UPD_SSTKN($PiobjDCMDB_Database);


	}else{

		//注文番号が重複、またはノーヒットしているエラー
		$errchkflg=1;

		if ($intRet ==0){

			//注文番号が重複しているエラー
			//エラー画面
			$AppErrno = 'AER05001';
			//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			//exit;
			$errchkflg=1;

			//エラーをファイルに記録します(終了しません)
			require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

			//終了
			$htmlbody = "Result=NG\n";
			echo $htmlbody;
			exit;

		}else{

			//注文番号が重複しているエラー
			//エラー画面
			$AppErrno = 'AER05006';
			//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");
			//exit;
			$errchkflg=1;

			//エラーをファイルに記録します(終了しません)
			require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");

			//終了
			$htmlbody = "Result=NG\n";
			echo $htmlbody;
			exit;

		}



	}


}



//１．加盟店注文番号が存在すること
//２．決済金額が改ざんされていないこと
//３．加盟店指定パラメータが、注文情報応答インターフェースと同じ
//４．決済要求日時パラメータと本リクエストを受けた実時間差が５分以内
//５．接続元ＩＰアドレスをドコモサーバに制限
//６．注文番号は重複していないこと



if ($errchkflg){
//エラーがあれば
	$htmldatas = "Result=NG\n";
}else{
//エラーがなければ
	$htmldatas = "Result=OK\n";
}



echo $htmldatas;


?>
