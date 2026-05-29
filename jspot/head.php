<?php
//定義ファイル
//定数はPCから始まり大文字で記述する。

#CGIの名称
$PCCGINAME_00='m.cgi';
$PCPHPNAME_00='m.php';


//SUB
require_once("./phsub/sub.php");


//20151115 sample

//データベースパスワード、接続モジュールのロード
require("$PCSQLPATH/$PC_RDB_Databasedirname/mysqlhead.php");
//require("$PCSQLPATH/$PC_ALLDB_Databasedirname/mysqlhead.php");
require_once("$PCSQLPATH/dbcon.php");

//20151115 sample



//SQL 各DSPでインクルードする形式
//require_once("./phsql/sql6010.php");
//require_once("./phsql/SQLWEZ6060.php");
//require_once("./phsql/SQLWEZ6070.php");



//データフラグ
//$PCDATAFLG_00 = '0'; //
$PCDATAFLG_10 = '10'; //有効
$PCDATAFLG_30 = '30'; //無効（削除）

//ステータス
//$PCMEMBSTS_00 = '00'; //
$PCMEMBSTS_10 = '10'; //正常
//$PCMEMBSTS_20 = '20'; //停止
$PCMEMBSTS_30 = '30'; //解除（退会）

///////////////////////////////オプション

//最大検索件数
$PCMAX_RECORD = '50'; //最大検索件数


////ドロップダウン入力項目
$PCASBTYPE_100 = '100';		//未設定


////Bodyカラー
$Formbgcolor=' bgcolor="#009900" ';




//ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	//有効
$PCMEMBSTS_30 = '30';	//解約
$PCMEMBSTS_40 = '40';	//停止

//ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	//有効
$PCUSERSTS_30 = '30';	//解約
$PCUSERSTS_40 = '40';	//停止


//オーダーステータス
$PCODERSTS_10 = '10';	//問い合わせ
$PCODERSTS_80 = '80';	//完了
$PCODERSTS_91 = '91';	//キャンセル



//////////////////////暗号化と複合化////////////////////////////
////ここでは、数字を暗号化します。
$PC_ANGO_00='~';
$PC_ANGO_00='3';
$PC_ANGO_01='/';
$PC_ANGO_02='O';
$PC_ANGO_03='l';
$PC_ANGO_04='7';
$PC_ANGO_05='e';
$PC_ANGO_06='m';
$PC_ANGO_07='u';
$PC_ANGO_08='V';
$PC_ANGO_09='w';

////////////////////////////////////////////////////////////////////////////////////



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



$trkymd=$Trkymd;
$trktim=$Trktim;
$nkyymd=$Trkymd;
$nkytim=$Trktim;





//デバッグモード時に出力されるライン数の初期化

$Sqlloglinecnt=0;
$array_formdata_loop_seq=-1;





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
		//小文字の変数

                //10171129 ADD
		//$HASDbcolnamvaluplw=GET_VALNAMUPLW($varname);
		//$$HASDbcolnamvaluplw=$varnamevalue;
		//$HASDbcolnamvalupup=GET_VALNAMUPUP($varname);
		//$$HASDbcolnamvalupup=$varnamevalue;
                //10171129 ADD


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



//SUID
$SUID = $_SESSION['SUID'];
$GUID = $_SESSION['GUID'];
$RETURN_MAINURL = $_SESSION['RETURN_MAINURL'];
$HNAME = $_SESSION['HNAME'];
$ACSUSERID = $_SESSION['USERID'];
$ACSMEMBID = $_SESSION['MEMBID'];
$ACSNKYYMD = $_SESSION['NYMD'];
$ACSNKYTIM = $_SESSION['NTIM'];
$ACSz = $_SESSION['z'];



//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  


//PCで試験するためコメント 20131119
/*
if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
}else{

    header("Location:/android/docomo/err.php");  

    exit();  

}  

*/


?>