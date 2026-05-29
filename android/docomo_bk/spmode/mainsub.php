<?php

//サブ

// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");



//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");
//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);


///////// Smarty を使う場合は、下記Smarty.class.php を require_onceすればいい
//$PC_SmatyOnflg が利用するときのみ
if ($PC_SmatyOnflg){
	require_once("Smarty.class.php");
	// create object
	$smarty = new Smarty;
	// template, cache, configuration files
	$smarty->template_dir = "$PCMOJPATH/tpl/";
	$smarty->compile_dir  = "$PCMOJPATH/tmpc/";
	$smarty->config_dir   = "$PCMOJPATH/configs/";
	// $smarty->cache_dir = "$PCMOJPATH/cache/";
}

// IPアドレスを取得して変数にセットする
$ipAddress = $_SERVER["REMOTE_ADDR"];


	$fileDatanam='';

	if ($SC == "anetm_to01"){
		//sc=anetm_to01
		//１ ユーザ要求インターフェース
		//レスポンスなし fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sDate=$sDate sPric=$sPric sSlcd=$sSlcd sDspstr1=$sDspstr1 sDspstr2=$sDspstr2 Dumy=end  \r\n");
		//anetmサーバーでは、docomoサーバに対して 一方的なデータ送信を行う（３の部分はanetmサーバはコールされない）
		//この発動は、http://www.anetm.com/android/docomo/index.html にあるボタンクリックで発生するだろう
		$fileDatanam=$SC;
	}
	if ($SC == "anetm_to02"){
		//sc=anetm_to02
		//２ 加盟店リダイレクトインターフェース
		//fputs($pointer, "$Trkymd $Trktim :SC=$SC sTerkn=$sTerkn sSpcd=$sSpcd sSpoppr=$sSpspp sCdno=$sCdno Dumy=end \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sTerkn=$sterkn sSpcd=$sspcd sSpoppr=$sspspp sCdno=$scdno Dumy=end \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、受け取ったタグ情報をセットした、画面を作成して、ユーザーにボタンを押させる
		$fileDatanam=$SC;
	}
	if ($SC == "anetm_to03"){
		//sc=anetm_to03
		//３ 決済要求送信インターフェース
		//レスポンスなし fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sDate=$sDate sPric=$sPric sSlcd=$sSlcd sDspstr1=$sDspstr1 sDspstr2=$sDspstr2 Dumy=end  \r\n");
		//anetmサーバーでは、docomoサーバに対して 一方的なデータ送信を行う（３の部分はanetmサーバはコールされない）
		//この発動は、２で作成された画面 にあるボタンクリックで発生するだろう
		$fileDatanam=$SC;
	}
	if ($SC == "anetm_to04"){
		//sc=anetm_to04
		//４ 注文情報要求インターフェース
		//fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sDate=$sDate sPric=$sPric sSlcd=$sSlcd sDspstr1=$sDspstr1 sDspstr2=$sDspstr2 Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sCptok=$scptok Result=$result sSpnm=$sspnm sSpsppr=$sspsppr sDate=$sdate sPric=$spric sSlcd=$sslcd sDspstr1=$sdspstr1 sDspstr2=$sdspstr2 Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、受け取ったタグ情報をセットした、画面を作成して、ユーザーにボタンを押させる
		$fileDatanam=$SC;
	}
	if ($SC == "anetm_to05"){
		//sc=anetm_to05
		//５ ユーザー認証応答インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sCptok=$scptok sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}
	if ($SC == "anetm_to06"){
		//sc=anetm_to06
		//６ 受付完了インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}

	if ($SC == "anetm_to08"){
		//sc=anetm_to08
		//８ エラー、他決済用画面インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}

	if ($SC == "anetm_to09"){
		//sc=anetm_to09
		//９ 実績一覧インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}


	if ($SC == "mymenu_to02"){
		//sc=mymenu_to02
		//２ 加盟店リダイレクトインターフェース
		//fputs($pointer, "$Trkymd $Trktim :SC=$SC sTerkn=$sTerkn sSpcd=$sSpcd sSpoppr=$sSpspp sCdno=$sCdno Dumy=end \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sTerkn=$sterkn sSpcd=$sspcd sSpoppr=$sspspp sCdno=$scdno Dumy=end \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、受け取ったタグ情報をセットした、画面を作成して、ユーザーにボタンを押させる
		$fileDatanam=$SC;
	}
	if ($SC == "mymenu_to03"){
		//sc=mymenu_to03
		//３ 決済要求送信インターフェース
		//レスポンスなし fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sDate=$sDate sPric=$sPric sSlcd=$sSlcd sDspstr1=$sDspstr1 sDspstr2=$sDspstr2 Dumy=end  \r\n");
		//anetmサーバーでは、docomoサーバに対して 一方的なデータ送信を行う（３の部分はanetmサーバはコールされない）
		//この発動は、２で作成された画面 にあるボタンクリックで発生するだろう
		$fileDatanam=$SC;
	}
	if ($SC == "mymenu_to04"){
		//sc=mymenu_to04
		//４ 注文情報要求インターフェース
		//fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sDate=$sDate sPric=$sPric sSlcd=$sSlcd sDspstr1=$sDspstr1 sDspstr2=$sDspstr2 Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sCptok=$scptok Result=$result sSpnm=$sspnm sSpsppr=$sspsppr sDate=$sdate sPric=$spric sSlcd=$sslcd sDspstr1=$sdspstr1 sDspstr2=$sdspstr2 Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、受け取ったタグ情報をセットした、画面を作成して、ユーザーにボタンを押させる
		$fileDatanam=$SC;
	}
	if ($SC == "mymenu_to05"){
		//sc=mymenu_to05
		//５ ユーザー認証応答インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sCptok=$scptok sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}
	if ($SC == "mymenu_to06"){
		//sc=mymenu_to06
		//６ 受付完了インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}

	if ($SC == "mymenu_to08"){
		//sc=mymenu_to08
		//８ エラー、他決済用画面インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}

	if ($SC == "mymenu_to09"){
		//sc=mymenu_to09
		//９ 実績一覧インターフェース
		///fputs($pointer, "$Trkymd $Trktim :SC=$SC Result=$Result sSpnm=$sSpnm sSpsppr=$sSpsppr sSlcd=$sSlcd sDate=$sDate sType=$sType sPric=$sPric sStkn=$sStkn Dumy=end  \r\n");

		$logdatastr = "$Trkymd $Trktim :$ipAddress :SC=$SC sSpnm=$sspnm sSpsppr=$sspsppr sSlcd=$sslcd sDate=$sdate sType=$stype sPric=$spric sStkn=$sstkn Dumy=end  \r\n";

		//docomoサーバから anetmサーバがコールされる
		//anetmサーバーでは、print context txt/html で  Results=OK または Results=NG を返すだけでよい
		$fileDatanam=$SC;
	}

	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}




if ($SC == "anetm_to04"){
	//$newif=$_SESSION['NEWIF'];
	//if (strlen($newif) == 0 || $newif == ""){
		if (strlen($scptok)>29 ){
			//SUIDが仕込まれている
			//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
			$chk_suid=substr($scptok,6,29);
			if (file_exists("$PCMOJPATH/newif/$chk_suid")){
			//新ＳＰモード対応
			//新ＳＰＩＦ利用するかどうかをを取得します。
				$newif = file_get_contents("$PCMOJPATH/newif/$chk_suid");
			}
		}
	//}
	if ($newif==1){
	//新インターフェース
		$SC="mymenu_to04";
	}
	$logdatastr="$Trkymd $Trktim :$ipAddress :SC=".$SC." newif=".$newif." suid=".$chk_suid."\n";


	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}

}


if ($SC == "anetm_to05"){
	$newif=$_SESSION['NEWIF'];
	if (strlen($sspnm) != 0 && $sspnm != ""){
		if (file_exists("$PCMOJPATH/newifsspnm/$sspnm")){
		//新ＳＰモード対応
		//新ＳＰＩＦ利用するかどうかをを取得します。
			$newif = file_get_contents("$PCMOJPATH/newifsspnm/$sspnm");
		}
	}
	if ($newif==1){
	//新インターフェース
		$SC="mymenu_to05";
	}

	$logdatastr="$Trkymd $Trktim :$ipAddress :SC=".$SC." newif=".$newif." suid=".$chk_suid."\n";


	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}
}


if ($SC == "anetm_to06"){

//	$chk_suid=$_SESSION['SUID'];
//	if (file_exists("$PCMOJPATH/newif/$chk_suid")){
//	//新ＳＰモード対応
//	//新ＳＰＩＦ利用するかどうかをを取得します。
//		$newif = file_get_contents("$PCMOJPATH/newif/$chk_suid");
//	}

	//SQL ロード
	require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

	// %2F のデコードが必要
	$chkstr = urldecode( $sstkn );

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

		$ref = mysql_fetch_array($sth);
		$newif = $ref['NEWIF'];

	}


	if ($newif==1){
	//新インターフェース
		$SC="mymenu_to06";
	}

	$logdatastr="$Trkymd $Trktim :$ipAddress :SC=".$SC." newif=".$newif." suid=".$chk_suid."\n";


	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}
}


if ($SC == "anetm_to07"){
	$newif=$_SESSION['NEWIF'];
	if (strlen($scptok)>29 ){
		//SUIDが仕込まれている
		//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
		$chk_suid=substr($scptok,6,29);
		if (file_exists("$PCMOJPATH/newif/$chk_suid")){
		//新ＳＰモード対応
		//新ＳＰＩＦ利用するかどうかをを取得します。
			$newif = file_get_contents("$PCMOJPATH/newif/$chk_suid");
		}
	}
	if ($newif==1){
	//新インターフェース
		$SC="mymenu_to07";
	}

	$logdatastr="$Trkymd $Trktim :$ipAddress :SC=".$SC." newif=".$newif." suid=".$chk_suid."\n";


	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}
}


if ($SC == "anetm_to08"){
	$newif=$_SESSION['NEWIF'];
	if (strlen($scptok)>29 ){
		//SUIDが仕込まれている
		//新ＳＰモードでは、ＳＵＩＤの２９桁が追加されている。
		$chk_suid=substr($scptok,6,29);
		if (file_exists("$PCMOJPATH/newif/$chk_suid")){
		//新ＳＰモード対応
		//新ＳＰＩＦ利用するかどうかをを取得します。
			$newif = file_get_contents("$PCMOJPATH/newif/$chk_suid");
		}
	}

	if ($newif==1){
	//新インターフェース
		$SC="mymenu_to08";
	}

	$logdatastr="$Trkymd $Trktim :$ipAddress :SC=".$SC." newif=".$newif." suid=".$chk_suid."\n";


	if ($fileDatanam){

		//事象別に記述
		$Fnam="MB_apache".$Trkymd."_$fileDatanam.txt";

		$pointer=fopen("$PCMOJPATH/tmp/$Fnam", "a");
		flock($pointer, LOCK_EX);
		fputs($pointer, $logdatastr);
		fflush($pointer);
		fclose($pointer);


		//一括したデータ記述
		$Fnam2="MB_apache".$Trkymd.".txt";

		$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
		flock($pointer2, LOCK_EX);
		fputs($pointer2, $logdatastr);
		fflush($pointer2);
		fclose($pointer2);

	}
}

//SQL対応
$Newif=$newif;


//コールするサブルーチン（画面）
//require("./phdsp/dsp_test.php");
//実際は、外部より参照画面IDを受け取り振り分ける
if (strlen($SC)){



	require("./phdsp/".$SC.".php");

	//$PC_SmatyOnflg が利用するときのみ
	if ($PC_SmatyOnflg){
		///////// Smarty を使う場合は、.tpl ファイルへ変数を記述すればいい
		///////// Smarty を使う場合は、 display で表示を行う
		// display it
		//$smarty->display("$PCMOJPATH/tpl/".$SC.".tpl");
		$smarty->display($SC.".tpl");
	}


}else{
	echo "エラーが発生しました。(not found dsppage.)<br />\n";

	//$PC_SmatyOnflg が利用するときのみ
	if ($PC_SmatyOnflg){
		///////// Smarty を使う場合は、err.tpl ファイルへ変数を記述すればいい
		///////// Smarty を使う場合は、 display で表示を行う
	}

}


//データベース接続を切断
dbdiscon(&$PiobjDCMDB_Database);
dbdiscon(&$PiobjALLDB_Database);


?>