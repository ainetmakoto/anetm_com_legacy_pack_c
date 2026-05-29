<?php

/*
//日付から曜日を取得します
function getDayOfWeek($p_date) {

	//$p_date = "2012-12-05";
	$week = array("日", "月", "火", "水", "木", "金", "土");
	$time = strtotime($p_date);
	$w = date("w", $time);

	return $week[$w];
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
*/

function COV_DQKSTR($str) {

	//タグの引用符対策
	$str =  str_replace('"',"",$str);

	//などの化け対策
	$str =  str_replace("\n","<MAKORIN_KAIGYO>",$str);

	return $str;
	
}

function COV_DQKSTR2($str) {

	//タグの引用符対策
	//$str =  str_replace('"',"",$str);

	//などの化け対策
	$str =  str_replace("\n","<MAKORIN_KAIGYO>",$str);

	return $str;
	
}

function COV_TRIMSTR($str){

	$str = trim($str);

	return $str;
}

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
	
	$str =  str_replace("javascript:","",$str);
	//$str =  str_replace("'","''",$str);

	return $str;
}


//タグ用置換（入力データ）
function COV_TAGSTR2($str){

	$str =  str_replace("&","&amp;",$str);
	$str =  str_replace("\"","&quot;",$str);
	$str =  str_replace("<","&lt;",$str);
	$str =  str_replace(">","&gt;",$str);
	
	$str =  str_replace("javascript:","",$str);

	$str =  str_replace("\t","&nbsp;&nbsp;&nbsp;&nbsp;",$str);
	$str =  str_replace("\n","<br>",$str);

	//$str =  str_replace("'","''",$str);

	return $str;
}


//改行用（<br>へ置換）
function COV_NL2BR($str){

	//ソなどの化け対策
	$str =  str_replace("\n","<br>\n",$str);

	return $str;
}


//暗号（入力データ）
function COV_ANGOTONUM($str){


	//改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($str);

	$Angotonum="";
	while(1) {
		$Kseq++;
		$SStr=substr($str,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//複合化
		if ($SStr == $GLOBALS['PC_ANGO_00']){
			$SStr='0';
		}else if ($SStr == $GLOBALS['PC_ANGO_01']){
			$SStr='1';
		}else if ($SStr == $GLOBALS['PC_ANGO_02']){
			$SStr='2';
		}else if ($SStr == $GLOBALS['PC_ANGO_03']){
			$SStr='3';
		}else if ($SStr == $GLOBALS['PC_ANGO_04'] || $SStr == '%'){
			$SStr='4';
		}else if ($SStr == $GLOBALS['PC_ANGO_05']){
			$SStr='5';
		}else if ($SStr == $GLOBALS['PC_ANGO_06']){
			$SStr='6';
		}else if ($SStr == $GLOBALS['PC_ANGO_07']){
			$SStr='7';
		}else if ($SStr == $GLOBALS['PC_ANGO_08']){
			$SStr='8';
		}else if ($SStr == $GLOBALS['PC_ANGO_09']){
			$SStr='9';
		}else {
		//失敗

			$SStr='x';
			//exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	return $Angotonum;
}



//暗号（入力データ）
function COV_NUMTOANGO($str){



	#改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($str);

	$Numtoango="";
	while(1) {
		$Kseq++;
		$SStr=substr($str,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//暗号化
		if ($SStr == '0'){
			$SStr=$GLOBALS['PC_ANGO_00'];
		}else if ($SStr == '1'){
			$SStr=$GLOBALS['PC_ANGO_01'];
		}else if ($SStr == '2'){
			$SStr=$GLOBALS['PC_ANGO_02'];
		}else if ($SStr == '3'){
			$SStr=$GLOBALS['PC_ANGO_03'];
		}else if ($SStr == '4'){
			$SStr=$GLOBALS['PC_ANGO_04'];
		}else if ($SStr == '5'){
			$SStr=$GLOBALS['PC_ANGO_05'];
		}else if ($SStr == '6'){
			$SStr=$GLOBALS['PC_ANGO_06'];
		}else if ($SStr == '7'){
			$SStr=$GLOBALS['PC_ANGO_07'];
		}else if ($SStr == '8'){
			$SStr=$GLOBALS['PC_ANGO_08'];
		}else if ($SStr == '9'){
			$SStr=$GLOBALS['PC_ANGO_09'];
		}else {
		//失敗
			$SStr='x';
			#exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	


	return $Numtoango;
}


//すべて半角数字かどうかをしらべます
//TRUE 半角数字である  FALSE 半角数字はない
function IS_NUM($text) {
    if (preg_match("/^[0-9]+$/",$text)) {
        return TRUE;
    } else {
        return FALSE;
    }
}


//日付から曜日を取得します
function getDayOfWeek($p_date) {

	//$p_date = "2012-12-05";
	$week = array("日", "月", "火", "水", "木", "金", "土");
	$time = strtotime($p_date);
	$w = date("w", $time);

	return $week[$w];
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

function GET_VALNAMUPLW($HASDbcolnam){


	//小文字の変数
	$HASDbcolnamval1=substr($HASDbcolnam,0,1);
	$HASDbcolnamval2=strtolower(substr($HASDbcolnam,1,strlen($HASDbcolnam)-3));
	$HASDbcolnamval3=strtolower(substr($HASDbcolnam,strlen($HASDbcolnam)-2,2));
	if ($HASDbcolnamval3 == 'id'){
		$HASDbcolnamval3='ID';
	}
	$HASDbcolnamval=(strtoupper($HASDbcolnamval1)).$HASDbcolnamval2.$HASDbcolnamval3;
	//小文字の変数

	$GLOBALS['Dbcolnamvaluplw']=$HASDbcolnamval;


        //20171129 add
	//$HASDbcolnamvaluplo=(strtoupper($HASDbcolnamval1)).$HASDbcolnamval2.$HASDbcolnamval3;
	//$HASDbcolnamvalupup=(strtoupper($HASDbcolnamval1)).$HASDbcolnamval2.(strtoupper($HASDbcolnamval3));
	//$GLOBALS[$HASDbcolnamvaluplo]=$HASDbcolnamval;
	//$GLOBALS[$HASDbcolnamvalupup]=$HASDbcolnamval;
        //20171129 add

	return $HASDbcolnamval;

}

function GET_VALNAMUPUP($HASDbcolnam){


	//小文字の変数
	$HASDbcolnamval1=substr($HASDbcolnam,0,1);
	$HASDbcolnamval2=strtolower(substr($HASDbcolnam,1,strlen($HASDbcolnam)-3));
	$HASDbcolnamval3=strtolower(substr($HASDbcolnam,strlen($HASDbcolnam)-2,2));
	if ($HASDbcolnamval3 == 'id'){
		$HASDbcolnamval3='ID';
	}
	$HASDbcolnamval=(strtoupper($HASDbcolnamval1)).$HASDbcolnamval2.(strtoupper($HASDbcolnamval3));
	//小文字の変数

	$GLOBALS['Dbcolnamvalupup']=$HASDbcolnamval;

	return $HASDbcolnamval;

}

//ＰＣエラー画面
function DSP_INPUTERRMSG(){

	echo "        <div id=\"page-wrapper\">\n";
	echo "            <div class=\"row\">\n";
	echo "                <div class=\"col-lg-12\">\n";
	echo "<h1 class=\"page-header\">\n";


	echo "<b>\n";
	echo $GLOBALS['InputErrMsg1'];
	echo "</b>\n";

	echo "</h1><font color=\"#ff0000\">\n";

	echo "<br />\n";
	echo $GLOBALS['InputErrMsg2'];
	echo "<br />\n";
	echo $GLOBALS['InputErrMsg3'];

	echo "</font>\n";

	echo "<br />\n";
	echo "<br />\n";
	echo "<p><a href=\"#\" onClick=\"history.back(); return false;\">前のページにもどる</a></p><br />\n";


	echo "                </div>\n";
	echo "                <!-- /.col-lg-12 -->\n";
	echo "            </div>\n";
	echo "            <!-- /.row -->\n";
	echo "            </div>\n";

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


//チェックします
function CHK_RGMMEMB($p_dbobj) {

//SQL ロード
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLRGM6010.php';
require_once("$sqlphp");

//GLOBALS のインスタンスは、メイン側はであらかじめなければセットしても破棄される
/*
	$GLOBALS['PistrMEMBID'] = $p_id;		  
	$GLOBALS['PistrNKYYMD'] = $p_ny;		  
	$GLOBALS['PistrNKYTIM'] = $p_nt;		  
*/

//echo "GLOBALS['PistrNKYYMD'] = ".$GLOBALS['PistrNKYYMD']."<br>\n";
//echo "GLOBALS['PistrNKYTIM'] = ".$GLOBALS['PistrNKYTIM']."<br>\n";

//echo "p_ny = ".$p_ny."<br>\n";
//echo "p_nt = ".$p_nt."<br>\n";

	$InputErrMsg3="";
	SQL_CHK_RGM6010_MEMBIDNKYYMDNKYTIM($p_dbobj);
	if ($GLOBALS['intRet'] == 0){
	//メンバー該当なし
		$GLOBALS['InputErrMsg1'] = "ユーザーIDが見つかりません。";
		$GLOBALS['InputErrMsg2'] = "<br>※入力されたユーザーIDは登録されていないようです。";
		//$GLOBALS['InputErrMsg3'] = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
//20140106 変更		DSP_INPUTERRMSG();

    header("Location:/r/m.php?SC=dsp_login");  

    exit();  


	}

//	$ref = $sth->fetchrow_hashref();

//GLOBALS のインスタンスは、メイン側はであらかじめなければセットしても破棄される
/*
$ref = mysql_fetch_array($GLOBALS['sth']);

$GLOBALS['Email']=$ref['EMAIL'];
$GLOBALS['Hname']=$ref['HNAME'];
$GLOBALS['Login']=$ref['LOGIN'];
$GLOBALS['Membsts']=$ref['MEMBSTS'];
$GLOBALS['Gp']=$ref['GP'];
$GLOBALS['Vp']=$ref['VP'];
$GLOBALS['Imode']=$ref['IMODE'];
$GLOBALS['Zenrank']=$ref['ZENRANK'];
$GLOBALS['Zengp']=$ref['ZENGP'];
$GLOBALS['Oldrank']=$ref['OLDRANK'];
$GLOBALS['Oldgp']=$ref['OLDGP'];
$GLOBALS['Nowrank']=$ref['NOWRANK'];
$GLOBALS['Nowgp']=$ref['NOWGP'];
$GLOBALS['Regkbn']=$ref['REGKBN'];

       	//$AdrkenID = $ref->{'ADRKENID'};
       	//$SexID = $ref->{'SEXID'};

*/


}






//GPSなどの緯度経度の２点間の直線距離を求める（世界測地系）
//
//
//$hoge=location_distance($lat1, $lon1, $lat2, $lon2);
//$hoge["distance"]//が小数点付きの直線距離を返します（メートル単位）。
//$hoge["distance_unit"]//が整形された直線距離を返す（1000m以下ならメートルで記述 例：836m ｜ 1000m以上は小数点第一位以上の数をkmで記述 例：2.8km）
//
//$lat1, $lon1 --- A地点の緯度経度
//$lat2, $lon2 --- B地点の緯度経度
function location_distance($lat1, $lon1, $lat2, $lon2){
	$lat_average = deg2rad( $lat1 + (($lat2 - $lat1) / 2) );//２点の緯度の平均
	$lat_difference = deg2rad( $lat1 - $lat2 );//２点の緯度差
	$lon_difference = deg2rad( $lon1 - $lon2 );//２点の経度差
	$curvature_radius_tmp = 1 - 0.00669438 * pow(sin($lat_average), 2);
	$meridian_curvature_radius = 6335439.327 / sqrt(pow($curvature_radius_tmp, 3));//子午線曲率半径
	$prime_vertical_circle_curvature_radius = 6378137 / sqrt($curvature_radius_tmp);//卯酉線曲率半径
	
	//２点間の距離
	$distance = pow($meridian_curvature_radius * $lat_difference, 2) + pow($prime_vertical_circle_curvature_radius * cos($lat_average) * $lon_difference, 2);
	$distance = sqrt($distance);
	
	$distance_unit = round($distance);
	if($distance_unit < 1000){//1000m以下ならメートル表記
		$distance_unit = $distance_unit."m";
	}else{//1000m以上ならkm表記
		$distance_unit = round($distance_unit / 100);
		$distance_unit = ($distance_unit / 10)."km";
	}
	
	//$hoge['distance']で小数点付きの直線距離を返す（メートル）
	//$hoge['distance_unit']で整形された直線距離を返す（1000m以下ならメートルで記述 例：836m ｜ 1000m以下は小数点第一位以上の数をkmで記述 例：2.8km）
	return array("distance" => $distance, "distance_unit" => $distance_unit);
}


?>
