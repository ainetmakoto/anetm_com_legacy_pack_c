<?php

//テキスト用
function COV_SINGQSTR($str){

	//ソなどの化け対策
	$str =  str_replace("\\","\\\\",$str);
	//SQLの引用符対策
	$str =  str_replace("'","\'",$str);
	//タグの引用符対策
	$str =  str_replace('"',"&quot;",$str);

	return $str;
}

//テキストエリア用（" が変換必要ない）
//または、即 SQL Insert用
function COV_SINGQSTR2($str){

	//ソなどの化け対策
	$str =  str_replace("\\","\\\\",$str);
	//SQLの引用符対策
	$str =  str_replace("'","\'",$str);

	return $str;
}



//タグ用置換（入力データ）
function COV_TAGSTR($str){

	$str =  str_replace("&","&amp;",$str);
	$str =  str_replace("\"","&quot;",$str);
	$str =  str_replace("<","&lt;",$str);
	$str =  str_replace(">","&gt;",$str);
	//$str =  str_replace("javascript:","",$str);
	//$str =  str_replace("'","''",$str);

	return $str;
}

//改行用（<br>へ置換）
function COV_NL2BR($str){

	//ソなどの化け対策
	$str =  str_replace("\n","<br>\n",$str);

	return $str;
}

function GET_VALNAM($HASDbcolnam){


	//小文字の変数
	$HASDbcolnamval1=substr($HASDbcolnam,0,1);
	$HASDbcolnamval2=strtolower(substr($HASDbcolnam,1,strlen($HASDbcolnam)-3));
	$HASDbcolnamval3=strtolower(substr($HASDbcolnam,strlen($HASDbcolnam)-2,2));
	if ($HASDbcolnamval3 == 'id'){
		$HASDbcolnamval3='ID';
	}
	$HASDbcolnamval=$HASDbcolnamval1.$HASDbcolnamval2.$HASDbcolnamval3;
	//小文字の変数

	$GLOBALS['Dbcolnamval']=$HASDbcolnamval;

	return $HASDbcolnamval;

}

//ＰＣエラー画面
function DSP_INPUTERRMSG(){

	echo "<b>\n";
	echo $GLOBALS['InputErrMsg1'];
	echo "</b>\n";
	echo "<br />\n";
	echo $GLOBALS['InputErrMsg2'];
	echo "<br />\n";
	echo $GLOBALS['InputErrMsg3'];
	echo "<br />\n";

	exit;
}

//携帯エラー画面
function ISD_INPUTERRMSG(){

	echo "<b>\n";
	echo $GLOBALS['InputErrMsg1'];
	echo "</b>\n";
	echo "<br />\n";
	echo $GLOBALS['InputErrMsg2'];
	echo "<br />\n";
	echo $GLOBALS['InputErrMsg3'];
	echo "<br />\n";


	exit;
}



//エラーハンドリング
// エラー処理ハンドラ
function error_handler( $errno, $errmsg, $filename, $linenum, $vars ){
	//$time = date("Y-m-d H:i:s");    // 日付のフォーマット
	//$Hizuke = date ("H:i:s Y/m/d w");
	$Hizuke = $GLOBALS['Hizuke'];

	// エラーの種類を表す連想配列を定義
	$errortype = array( 1=>"Error", 2=>"Warning", 4=>"Parsing Error", 8=>"Notice",
                    16=>"Core Error", 32=>"Core Warning", 
                    64=>"Compile Error", 128=>"Compile Warning",
                    256=>"User Error", 512=>"User Warning", 1024=>"User Notice");

	// ログに保存
	$err = "$Hizuke $errno $errortype[$errno] $errmsg $filename $linenum\n";
	//error_log( $err, 3, '/log/error.log');
	//error_log( $err, 3, "$PCMOJPATH/log/error.log");
	error_log( $err, 3, '/tmp/error.log');
	//error_log( $err, 3, '/home/homepage/public_html/blog/log/error.log');

	// 致命的エラーの場合、処理中断
	if( $errno == E_ERROR || $errno == E_USER_ERROR ){
	    echo "error";
	    die();
	}
}

set_error_handler("error_handler");	//エラーハンドリングを明示的に行う場合( ) 内は、オリジナルサブルーチン関数名
// エラーハンドラ関数の設定
//PEAR::setErrorHandling(PEAR_ERROR_CALLBACK, 'error_handler');




//会員アクセスチェック
function CHK_ACVAL($Acval){

//SQL ロード
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLBLG6010.php';
require_once("$sqlphp");

	$Okflg=0;

	//IDの採番
	$PistrACVAL=$Acval;
	$PistrKENSAK="";
	$PistrGROUPBY="";
	$PistrORDERBY="";
	$PistrLIMIT="";
	SQL_CHK_BLG6010_ACVAL($GLOBALS['PiobjDatabase']);
	if ($intRet ==0){

		$Okflg=0;

	}else{
		$Okflg=1;
	}

	return $Okflg;

}

//会員アクセスチェック
function CHK_ACVALPAGE($Acval,$Mode){


	if (CHK_ACVAL($Acval) == 0) {
		if ($Mode == 1){
			$InputErrMsg1='すでにページの有効期限が切れています。';
			DSP_INPUTERRMSG();
			exit;
		}else{
			$InputErrMsg1='すでにページの有効期限が切れています。';
			ISD_INPUTERRMSG();
			exit;
		}
	}

}


?>
