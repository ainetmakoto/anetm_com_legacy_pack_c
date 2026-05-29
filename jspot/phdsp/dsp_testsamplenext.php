<?php

//デバイストークンをセッションで記憶します。
if (strlen($_SESSION['STARTTIME']) >18){

	$start_datetime = $_SESSION['STARTTIME'];
	$stop_time=$_SESSION['STOPTIME'];

	$keika_time=$_SESSION['KEIKATIME'];
	$testkeika_time=$_SESSION['TESTKEIKATIME'];

	$testno=$_SESSION['TESTNO'];

	$seikai=$_SESSION['SEIKAI'];
	$ayamari=$_SESSION['AYAMARI'];
	$tokuten=$_SESSION['TOKUTEN'];

}else{
//初期化
	$start_datetime = $Trkdate." ".$Trktim;
	$keika_time=0;
	$stop_time=0;
	$testkeika_time=0;
	$testno = "0";


	$seikai=0;
	$ayamari=0;
	$tokuten=0;

	$_SESSION['STARTTIME'] = $start_datetime;
	$_SESSION['KEIKATIME'] = $keika_time;
	$_SESSION['STOPTIME'] = $stop_time;
	$_SESSION['TESTKEIKATIME'] = $testkeika_time;

	$_SESSION['TESTNO'] = $testno;

	$_SESSION['SEIKAI'] = $seikai;
	$_SESSION['AYAMARI'] = $ayamari;
	$_SESSION['TOKUTEN'] = $tokuten;

}

//$Trkdate = $year.'-'.$mon.'-'.$mday;
//$Trktim = $hour.':'.$min.':'.$sec;
$locstr = "'';";
$locstr2 = "'"."m.php?SC=dsp_testsample&AC=".$year.$mon.$day.$hour.$min.$sec."';";


if ($testno == 1){
	//答え合わせ
	if($r1 == 3){
		$seikai = $seikai+1;
		$tokuten = $tokuten+30;
	}else{
		$ayamari = $ayamari+1;
	}
}else if ($testno == 2){
	//答え合わせ
	if($r1 == 3){
		$seikai = $seikai+1;
		$tokuten = $tokuten+30;
	}else{
		$ayamari = $ayamari+1;
	}

}else if ($testno == 3){
	//答え合わせ
	if($r1 == 3){
		$seikai = $seikai+1;
		$tokuten = $tokuten+40;
	}else{
		$ayamari = $ayamari+1;
	}

//	$locstr = "'"."m.php?SC=dsp_testsampleok&AC=".$year.$mon.$day.$hour.$min.$sec."';";
	$locstr = "'"."m.php?SC=dsp_testsampleok&AC=".$year.$mon.$day.$hour.$min.$sec."'";

}else{



}



?><!DOCTYPE HTML>
<html lang="ja">
<head>
<title>試験サンプル</title>

<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="">
<meta name="author" content="">

<style type="text/css">
<!-- 
div#keika_time_val{}
div#countdown_time_val{}



-->
</style>

<script type='text/javascript' src='http://ajax.googleapis.com/ajax/libs/jquery/1.7.2/jquery.min.js'></script>

<script language=JavaScript>
<!--

var subflg=0;
var tesraddtime=0;
var countdowntime=61;

var locstr = <?php echo $locstr; ?>

//初期配置
function umaStartUmalaceLoad(){

	setCookie('keika_time_val',"",1);
	setCookie('countdowntime_val',"",1);
	setCookie('submitflg',"",1);
	setCookie('submitanss',"",1);

	if (locstr.length>5){
		document.location.href = locstr;
		//location.replace(locstr);
	}else{
		document.location.href = <?php echo $locstr2; ?>
		
		//location.replace(<?php echo $locstr2; ?>);
	}
}

function dosub(){
	if (subflg==0){
		setCookie('submitflg',"1",1);
		setCookie('submitanss',document.Form1.r1.value,1);
		document.Form1.ADDKEIKATIME;
		document.Form1.submit();
		subflg=1;
	}
}

function setCookie( $cookieName, $cookieValue, $days ){
     var $dateObject = new Date();
     $dateObject.setTime( $dateObject.getTime() + ( $days*24*60*60*1000 ) );
     var $expires = "expires=" + $dateObject.toGMTString();
     document.cookie = $cookieName + "=" + $cookieValue + "; " + $expires;
}

function getCookie( $cookieName ){
     var $cookies = document.cookie.split(';');
     for( var $i=0; $i < $cookies.length; $i++ ){
         var $cookie = $cookies[$i].trim().split( '=' );
         if( $cookie[0] == $cookieName ){
             return $cookie[1];
         }
     }
     return "";
}

function deleteCookie( $cookieName ){
     document.cookie = $cookieName + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT"; 
}

function displayCookie( $cookieName, $output ){
     var $cookieValue = getCookie( $cookieName );
     document.getElementById( $output ).innerHTML = $cookieValue;
}

//-->
</script>

</head>
<body onLoad="umaStartUmalaceLoad();" style="overflow: hidden;">

次の問題に移ります。

<?php


//データベース接続を切断
//dbdiscon(&$PiobjRDB_Database);
//dbdiscon(&$PiobjALLDB_Database);
$testno++;

	$_SESSION['TESTNO'] = $testno;


	$_SESSION['SEIKAI'] = $seikai;
	$_SESSION['AYAMARI'] = $ayamari;
	$_SESSION['TOKUTEN'] = $tokuten;

?>
