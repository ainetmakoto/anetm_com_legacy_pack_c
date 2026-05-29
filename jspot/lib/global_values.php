<?php

// 定義
// 原則、この定義ファイルは書き換えません。
// システム共通変数部分
// 共通変数はPCから始まり大文字で記述する。

//CGIの名称
$PCCGINAME_00=LB_CGINAME;
$PCPHPNAME_00=LB_PHPNAME;

//MySQLパス(docin.php に記述)
//MySQL テンポラリパス（アプリ独自）
$bakuppath = LB_BACKUPPATH;

//メール設定
$sendmail = LB_SENDMAIL;

$PC_db_traflg=LB_TRAFLG;	//トランザクション機能	

$PCMOJPATH = LB_PATH; //※互換性のパス変数

//稼働設定
/////////////////////////////////////////////////
$debug_sql='';

//データフラグ
//$PCDATAFLG_00 = '0'; //
$PCDATAFLG_10 = '10'; //有効
$PCDATAFLG_30 = '30'; //無効（削除）


//日付と時刻の取得
$Hizuke = date ("H:i:s Y/m/d w");

$year = substr($Hizuke,9,4);
$mon = substr($Hizuke,14,2);
$mday = substr($Hizuke,17,2);
$hour = substr($Hizuke,0,2);
$min = substr($Hizuke,3,2);
$sec = substr($Hizuke,6,2);
$wday = substr($Hizuke,20,1);
$Trkymd = $year.$mon.$mday;
$Trkdate = $year.'-'.$mon.'-'.$mday;
$Trktim = $hour.':'.$min.':'.$sec;

$Nkyymd = $Trkymd;
$Nkytim = $Trktim;
$Dataflg = $PCDATAFLG_10;

$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";

$localhensu='y'.$wday;
$week=$$localhensu;
$now = "$year/$mon/$mday($week)$hour:$min";

//GETリンクの語尾
$linkdelimiter = $sec.$hour.$year.$mon.$mday.$min;

$trkymd=$Trkymd;
$trktim=$Trktim;
$nkyymd=$Trkymd;
$nkytim=$Trktim;


//デバッグモード時に出力されるライン数の初期化

$Sqlloglinecnt=0;
$array_formdata_loop_seq=-1;


//SUB
require_once("./phsub/sub.php");


//エスケープする
//脆弱性の回避

// POSTで送信されたか判別する（または送信があったか）
if ($_SERVER["REQUEST_METHOD"]  == "POST") {
//POST処理
	//POSTデータを全て受け取りエスケープして変数に入れる 
	foreach($_POST as $varname => $varnamevalue) { 
		$array_formdata_loop_seq++;
		if(get_magic_quotes_gpc()) { 
			$varnamevalue=stripslashes($varnamevalue); 
		} 
		//$varnamevalue=htmlspecialchars($varnamevalue);   //"などが&quat; に変換されるのでコメントにした
		$array_formdata[$varname]=$varnamevalue; 
		//小文字の変数
		$HASDbcolnamval=GET_VALNAM($varname);
		$$HASDbcolnamval=$varnamevalue;

                //10171129 ADD
		//$HASDbcolnamvaluplw=GET_VALNAMUPLW($varname);
		//$$HASDbcolnamvaluplw=$varnamevalue;
		//$HASDbcolnamvalupup=GET_VALNAMUPUP($varname);
		//$$HASDbcolnamvalupup=$varnamevalue;
                //10171129 ADD

		//小文字の変数
		//エラー表示用に変数のセットを別途配列で保持します
		$array_dspformdata[$array_formdata_loop_seq] = array(
			 'varname' => $varname
			, 'varnamevalue' => $varnamevalue
		); 
	}
	if(is_array($array_formdata)){
		extract($array_formdata);
	}
}else{
//GET処理
	//GETデータを全て受け取りエスケープして変数に入れる 
	foreach($_GET as $varname => $varnamevalue) { 
		$array_formdata_loop_seq++;
		if(get_magic_quotes_gpc()) { 
			$varnamevalue=stripslashes($varnamevalue); 
		} 
		//$varnamevalue=htmlspecialchars($varnamevalue);    //"などが&quat; に変換されるのでコメントにした
		$array_formdata[$varname]=$varnamevalue; 
		//小文字の変数
		$HASDbcolnamval=GET_VALNAM($varname);
		$$HASDbcolnamval=$varnamevalue;
		//小文字の変数
		//エラー表示用に変数のセットを別途配列で保持します
		$array_dspformdata[$array_formdata_loop_seq] = array(
			 'varname' => $varname
			, 'varnamevalue' => $varnamevalue
		); 
	} 
	if(is_array($array_formdata)){
		extract($array_formdata);
	}
}

//Auth用にセッションに保存
$_SESSION['AUTHPOSTGET'] = $array_dspformdata;

//
if (strlen($CENTER_KHN_ID) > 0){
	$_SESSION['CENTER_KHN_ID'] = $CENTER_KHN_ID;
}
if (strlen($HELP_KHN_ID) > 0){
	$_SESSION['HELP_KHN_ID'] = $HELP_KHN_ID;
}
if (strlen($OFFICE_KHN_ID) > 0){
	$_SESSION['OFFICE_KHN_ID'] = $OFFICE_KHN_ID;
}
if (strlen($CUST_KHN_ID) > 0){
	$_SESSION['CUST_KHN_ID'] = $CUST_KHN_ID;
}
if (strlen($PHONE_KHN_ID) > 0){
	$_SESSION['PHONE_KHN_ID'] = $PHONE_KHN_ID;
}
if (strlen($PUSH_KHN_ID) > 0){
	$_SESSION['PUSH_KHN_ID'] = $PUSH_KHN_ID;
}
if (strlen($CENTEROP_KHN_ID) > 0){
	$_SESSION['CENTEROP_KHN_ID'] = $CENTEROP_KHN_ID;
}
if (strlen($OP_KHN_ID) > 0){
	$_SESSION['OP_KHN_ID'] = $OP_KHN_ID;
}
if (strlen($HOTEL_KHN_ID) > 0){
	$_SESSION['HOTEL_KHN_ID'] = $HOTEL_KHN_ID;
}
if (strlen($HOTELOP_KHN_ID) > 0){
	$_SESSION['HOTELOP_KHN_ID'] = $HOTELOP_KHN_ID;
}
if (strlen($jsp) > 0){
	$_SESSION['jsp'] = $jsp;
}



?>