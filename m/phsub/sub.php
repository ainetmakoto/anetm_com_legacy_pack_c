<?php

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
	echo "<br />\n";
	echo "<p><a href=\"#\" onClick=\"history.back(); return false;\">前のページにもどる</a></p><br />\n";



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
function CHK_ANMMEMB($p_dbobj) {

//SQL ロード
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLANM6010.php';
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
	SQL_CHK_ANM6010_MEMBIDNKYYMDNKYTIM($p_dbobj);
	if ($GLOBALS['intRet'] == 0){
	//メンバー該当なし
		$GLOBALS['InputErrMsg1'] = "ユーザーIDが見つかりません。";
		$GLOBALS['InputErrMsg2'] = "<br>※入力されたユーザーIDは登録されていないようです。";
		//$GLOBALS['InputErrMsg3'] = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
//20140106 変更		DSP_INPUTERRMSG();

    header("Location:/m/m.php?SC=dsp_login");  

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


//数値のカンマ区切り
function COV_NUMCONMA($str){

	$str = number_format($str);

	return $str;
}


function ISN_EMMAILOG ($OderID,
	$Emsubject,
	$Emmelmagseq,
	$Emmelmagx
){


	$GLOBALS['OderID']=$OderID;
	$GLOBALS['Emsubject'] = $Emsubject;
	$GLOBALS['Emmelmagseq']=$Emmelmagseq;
	$GLOBALS['Emmelmagx']=$Emmelmagx;


	if (strlen($GLOBALS['Gpkbn']) == 0){
		$GLOBALS['Gpkbn']=0;
	}

	//$PistrSINGQSTR2 = $Emsubject;
	//COV_SINGQSTR2();
	//$Emsubject=$PistrSINGQSTR2;
	$GLOBALS['Emsubject'] = COV_SINGQSTR2($GLOBALS['Emsubject']);



//SQL ロード
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLANMUEM6080.php';
require_once("$sqlphp");
$sqlphp=$GLOBALS['PCSQLPATH'].'/'.$GLOBALS['PC_strDatabase'].'/phsql/SQLANMUEM6081.php';
require_once("$sqlphp");


	$GLOBALS['PistrODERID'] = $OderID;
	SQL_DEL_ANMUEM6080_ODERID($GLOBALS['PiobjRDB_Database']);
	SQL_DEL_ANMUEM6081_ODERID($GLOBALS['PiobjRDB_Database']);


		SQL_INS_ANMUEM6080_ODERID($GLOBALS['PiobjRDB_Database']);

########

		#情報メッセージ
		$ISN_EMMAILOGMsitxt=$GLOBALS['Emmelmagx'];

		
		#広告を改行で分解取得する
		$ISN_EMMAILOGMsitxtseq=0;
		$ISN_EMMAILOGKseq=0;
		$ISN_EMMAILOGSpoint=0;

		$isn_chktext = strstr($ISN_EMMAILOGMsitxt, "\n");
		//if ($ISN_EMMAILOGMsitxt =~ /\n/)  {
		if($isn_chktext){
		}else{
			$ISN_EMMAILOGMsitxt = $ISN_EMMAILOGMsitxt."\n";
		}


		//$PistrDQKSTR2=$ISN_EMMAILOGMsitxt;
		//COV_DQKSTR2();
		//$ISN_EMMAILOGMsitxtz=$PistrDQKSTR2;

		$ISN_EMMAILOGMsitxtz=COV_DQKSTR2($ISN_EMMAILOGMsitxt);

		//$PistrSINGQSTR2 = $ISN_EMMAILOGMsitxtz;
		//COV_SINGQSTR2();
		//$ISN_EMMAILOGMsitxtz=$PistrSINGQSTR2;

		$ISN_EMMAILOGMsitxtz=COV_SINGQSTR2($ISN_EMMAILOGMsitxtz);
		

		$ISN_EMMAILOGTLength=strlen($ISN_EMMAILOGMsitxtz);

		$ISN_EMMAILOGMsitxt="";
		$ISN_EMMAILOGEFlg=0;
		while(1) {
			$ISN_EMMAILOGKseq++;
			$ISN_EMMAILOGSStr=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint,1);
			$ISN_EMMAILOGSStr2=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint,16);
			$ISN_EMMAILOGSLength=strlen($ISN_EMMAILOGSStr);

			if ($ISN_EMMAILOGSpoint >= $ISN_EMMAILOGTLength  ){

				#最期に改行がなければ、改行とみなしレコード追加をする
				if ($ISN_EMMAILOGSpoint >= 16){
					$ISN_EMMAILOGSStr2=substr($ISN_EMMAILOGMsitxtz,$ISN_EMMAILOGSpoint-15,16);

					if ($ISN_EMMAILOGSStr2 == "<MAKORIN_KAIGYO>" ){
					}else{
						$ISN_EMMAILOGMsitxtseq++;

						$GLOBALS['Emmelmagseq'] =$ISN_EMMAILOGMsitxtseq;
						$GLOBALS['Emmelmagx'] =$ISN_EMMAILOGMsitxt;

						#if (strlen($ISN_EMMAILOGMelmagx) == 0){
						#}else{
							#広告明細をインサート
							SQL_INS_ANMUEM6081_ODERID($GLOBALS['PiobjRDB_Database']);
						#}



						$ISN_EMMAILOGMsitxt="";
						$ISN_EMMAILOGEFlg=1;
						$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+15;

					}

				}

				break;
			}
			$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+$ISN_EMMAILOGSLength;


			if ($ISN_EMMAILOGSStr2 == "<MAKORIN_KAIGYO>" ){

				$ISN_EMMAILOGMsitxtseq++;

				$GLOBALS['Emmelmagseq']=$ISN_EMMAILOGMsitxtseq;
				$GLOBALS['Emmelmagx']=$ISN_EMMAILOGMsitxt."\n";

				#if (strlen($ISN_EMMAILOGMelmagx) == 0){
				#}else{

					#明細をインサート
					SQL_INS_ANMUEM6081_ODERID($GLOBALS['PiobjRDB_Database']);
				#}


				$ISN_EMMAILOGMsitxt="";
				$ISN_EMMAILOGEFlg=1;
				$ISN_EMMAILOGSpoint=$ISN_EMMAILOGSpoint+15;

			}

			if ($ISN_EMMAILOGEFlg == 0){

				$ISN_EMMAILOGMsitxt=$ISN_EMMAILOGMsitxt.$ISN_EMMAILOGSStr;

			}
			$ISN_EMMAILOGEFlg=0;	
		
		}	

}




?>
