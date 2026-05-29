<?php

//sc=anetm_to04

//４ 注文情報要求インターフェース

// post http://www.anetm.com/android/docomo/docomo_m_anetm_to04.php?SC=anetm_to04&Result=DataResult&sSpnm=DatasSpnm&sSpsppr=DatasSpsppr&sDate=DatasDate&sPric=DatasPric&sSlcd=DatasSlcd&sDspstr1=DatasDspstr1&sDspstr2=DatasDspstr2



//SQL ロード

require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

require_once("$PCMOJPATH/phdsp/get_trk.php");



//新ＳＰモード対応 2011.10.20

require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");

require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");



require_once("$PCMOJPATH/phdsp/docomo_ipadress.php");



$errchkflg=0;





if (chk_docomo_ipadress()){





	//接続元ＩＰアドレスをドコモサーバに制限すること

	//エラー画面

	$AppErrno = 'AER04004';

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







//$sspopprno = substr($scptok,0,6);

//$nextpagrfile = substr($scptok,6,(strlen($scptok)-6));



//$sspopprno = substr($scptok,0,6);

//$nextpagrfile = substr($scptok,6,(strlen($scptok)-6));



//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。

$sspopprno = substr($scptok,0,6);

//$sspopprno = substr($scptok,0,(6+29));



//登録か解除かを文字列

$mymenuflg=substr($scptok,(6+29),3);



$nextpagrfile = substr($scptok,(6+29+3),(strlen($scptok)-(6+29+3)));





//SUIDが仕込まれている

//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。

$SUID=substr($scptok,6,29);

$SuID=$SUID;



//２．サイトＩＤが自サイトのものであること

if (file_exists("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php")){

	//商品の簡易情報を表示します。

	//require("$PCMOJPATH/phdsp/dsp_appdtl_voicemusic_page.php");



	if ($mymenuflg == 'del'){

		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile"."del.php");

	}else{

		require("$PCMOJPATH/phdsp/chk_appdata_$nextpagrfile.php");

	}



}else{



	//エラー画面

	$AppErrno = 'AER04002';

	//require_once("$PCMOJPATH/phdsp/anetm_toErr.php");

	//exit;



	//エラーをファイルに記録します(終了しません)

	require_once("$PCMOJPATH/phdsp/anetm_toErrFile.php");



	//終了

	$htmlbody = "Result=NG\n";

	echo $htmlbody;







	exit;



}







//$hour1 = get_trk($hour);

//$min1 = get_trk($min);

//$sec1 = get_trk($sec);

//$tyumontrk = $sec1.$hour1.$min1;  //1+1+1



$tyumontrk = $year.$mon.$mday.$hour.$min.$sec;  //1+1+1





$htmlbody = '';



$Sspcd=$sspcd;

//$Sspnm = $sspopprno.$tyumontrk; //17+3=20  さらに加えて加盟店注文番号20桁にします

$Sspnm = $tyumontrk.$sspopprno; //17+3=20  さらに加えて加盟店注文番号20桁にします





//マイメニュー削除

if ($mymenuflg=="del"){

//マイメニュー解除時は、注文番号を指定する



	$PistrSUID=$SUID;

	$PistrCOKNAME=$nextpagrfile."sspnm";

//	SQL_CHK_DCM6013_UNIQKEY($PiobjDCMDB_Database);


	$PistrKENSAK = "SUID = '".$SUID."'";

	$PistrKENSAK .= " and "."SCPTOK like '%".$nextpagrfile."'";

	$PistrKENSAK .= " and "."SSLCD >=''";

	$PistrORDERBY = " NKYYMD desc ,NKYTIM desc";

	SQL_CHK_DCM6012_ALLKENSAK($PiobjDCMDB_Database);  //アプリのダウンロード実績がないメニュー登録のパターンがあった



		//都度課金も、マイメニュー登録と同様に

		//docomo 側の クッキーが参照できないので、ファイルに記述された内容で、新ＳＰか旧ＳＰかを判断させよう！

//		$Fnamdocomosql=$Sspnm; //新ＳＰＩＦを使うフラグファイル名

//		$pointer3=fopen("$PCMOJPATH/tmp/$Fnamdocomosql", "a");

//		flock($pointer3, LOCK_EX);

//		fputs($pointer3, "$SUID:$scptok:Ret=".$intRet.":KENSAK=".$PistrKENSAK.":ORDERBY=".$PistrORDERBY);

//		fflush($pointer3);

//		fclose($pointer3);


	$PistrKENSAK = "";

	$PistrORDERBY = "";

	if ($intRet>0  ){

		$ref = mysql_fetch_array($sth);

		$Sspnm = $ref['SSPNM'];

	}else{

		$Sspnm="";



		//解除すべきマイメニュー注文がないとき

		//エラー画面

		$AppErrno = 'AER04013';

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



//$sspsppr = $appsspsppr;

//$Sspsppr = $sspoppr;    // $sspoppr は、３で消滅する 変わりに $scptok となる

$Sspsppr = $scptok; 

$Sdate = $appsdate;

$Spric = $appspric;

$Sslcd = '';    //このタイミングでは決済番号は決まりません。

$Sdspstr1 = $appsdspstr1;

$Sdspstr2 = $appsdspstr2;



$Scptok = $scptok; 

$Sp4ymd = $Trkymd;

$Sp4tim = $Trktim;



$Membsts=10;







//妥当性チェック

//１．加盟店トークンが存在すること

//２．サイトＩＤが自サイトのものであること

//３．加盟店トークンの発行から５分以内であること

//４．接続元ＩＰアドレスをドコモサーバに制限すること







//１．加盟店トークンが存在すること

if ($scptok){



	if (file_exists("$PCMOJPATH/sspoppr/$scptok")){





	//新ＳＰモード対応

	//SUIDを取得します。



	$SUID = file_get_contents("$PCMOJPATH/sspoppr/$scptok");





	}else{



		//ファイルが存在しない場合５分経過とみなします

		//エラー画面

		$AppErrno = 'AER04003';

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

//ない場合はエラー



	//エラー画面

	$AppErrno = 'AER04001';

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









//テスト実績確認（注文番号の存在）

//$Sspnm = "20110321004729j0lf0l";

$oder_jis=0;	//実績確認 jis=1 新規vjis=0

//$oder_jis=1;	//実績確認 jis=1 新規vjis=0

//////////////////////////////////





//MySQL データベースに保存します。

	//新規作成

	$PistrSSPNM=$Sspnm;

	SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

	if ($intRet ==0){





		SQL_INS_DCM6012_UNIQKEY($PiobjDCMDB_Database);



	}else{



//実績確認 か マイメニュー削除

if ($oder_jis || $mymenuflg=="del"){



		$ref = mysql_fetch_array($sth);

		$VSdate = $ref['SDATE'];

		$VSslcd = $ref['SSLCD'];



}else{

		//注文番号が重複しているエラー

		$errchkflg=1;



		//注文番号が重複しているエラー

		//エラー画面

		$AppErrno = 'AER04005';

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





	//追加した後、検索して１件だけヒットすればＯＫ

	$PistrSSPNM=$Sspnm;

	SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

	if ($intRet ==1){

	}else{



		//注文番号が重複、またはノーヒットしているエラー

		$errchkflg=1;





		//注文番号が追加できないエラー

		//エラー画面

		$AppErrno = 'AER04006';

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



//４ 注文情報要求インターフェース

//の内容で受け取った情報を元に

//応答コードを作成します（ユーザー側には画面は出ません。あくまでドコモサーバーへのレスポンスになります）









$htmldatas='';





if ($errchkflg){

//エラーがあれば

	$htmlbody .= "Result=NG\n";





}else{

//エラーがなければ

	$htmlbody .= "Result=OK\n";





	if ($oder_jis){

	//実績確認



		$htmlbody .= "sSpnm=\n";

		$htmlbody .= "sSpsppr=$Sspsppr\n";

		$htmlbody .= "sDate=$VSdate\n";

		$htmlbody .= "sPric=\n";

		$htmlbody .= "sSlcd=$VSslcd\n";

		$htmlbody .= "sDspstr1=$Sdspstr1\n";

		$htmlbody .= "sDspstr2=$Sdspstr2\n";

		$htmlbody .= "sTrset=0\n";

		$htmlbody .= "sSuid=$SUID\n";

	}else{

	//新規注文

		if ($mymenuflg=="del"){

			$htmlbody .= "sSpnm=$Sspnm\n";

			$htmlbody .= "sSpsppr=$Sspsppr\n";

			$htmlbody .= "sDate=$Sdate\n";

			$htmlbody .= "sPric=$Spric\n";

			$htmlbody .= "sSlcd=$VSslcd\n";

			$htmlbody .= "sDspstr1=$Sdspstr1\n";

			$htmlbody .= "sDspstr2=$Sdspstr2\n";

			$htmlbody .= "sTrset=0\n";

			$htmlbody .= "sSuid=$SUID\n";

		}else{

			$htmlbody .= "sSpnm=$Sspnm\n";

			$htmlbody .= "sSpsppr=$Sspsppr\n";

			$htmlbody .= "sDate=$Sdate\n";

			$htmlbody .= "sPric=$Spric\n";

			$htmlbody .= "sSlcd=$Sslcd\n";

			$htmlbody .= "sDspstr1=$Sdspstr1\n";

			$htmlbody .= "sDspstr2=$Sdspstr2\n";

			$htmlbody .= "sTrset=0\n";

			$htmlbody .= "sSuid=$SUID\n";



		}

	}









}



	//$htmlbodylen=strlen($htmlbody);

	//$htmldatas = "Content-type: text/html\n";

	//$htmldatas .= "Content-Length: $htmlbodylen\n";

	//$htmldatas .= "\n";





echo $htmldatas;

echo $htmlbody;





//	$fileDatanam="Maypagedel";

//		//事象別に記述

//		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

//

//		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");

//		flock($pointer, LOCK_EX);

//		fputs($pointer, $htmlbody);

//		fflush($pointer);

//		fclose($pointer);

//







		//都度課金も、マイメニュー登録と同様に

		//docomo 側の クッキーが参照できないので、ファイルに記述された内容で、新ＳＰか旧ＳＰかを判断させよう！

		$Fnamdocomo=$Sspnm; //新ＳＰＩＦを使うフラグファイル名

		$pointer3=fopen("$PCMOJPATH/newifsspnm/$Fnamdocomo", "a");

		flock($pointer3, LOCK_EX);

		fputs($pointer3, "1");

		fflush($pointer3);

		fclose($pointer3);



?>

