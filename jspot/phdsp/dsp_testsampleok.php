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

	echo "試験結果はありません。";
	exit;

}


?><!DOCTYPE HTML>
<html lang="ja">
<head>
<title>試験サンプル終了</title>

<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="">
<meta name="author" content="">

<script type='text/javascript' src='http://ajax.googleapis.com/ajax/libs/jquery/1.7.2/jquery.min.js'></script>


<script language=JavaScript>
<!--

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

//初期配置
function umaStartUmalaceLoad(){


	if (getCookie( 'testkeika_time_val' )>0){
		$('div#testkeika_time_val').text(getCookie( 'testkeika_time_val' ));
	}


	setCookie('testkeika_time_val',"",1);
	setCookie('keika_time_val',"",1);
	setCookie('countdowntime_val',"",1);
	setCookie('submitflg',"",1);
	setCookie('submitanss',"",1);

}

//-->
</script>

</head>
<body onLoad="umaStartUmalaceLoad();" style="overflow: hidden;">

<div id="start_datetime">
開始日時：<div id="start_datetime_val"><?php echo $start_datetime; ?></div>
</div>
<div id="testkeika_time">
合計経過秒：<div id="testkeika_time_val"><?php echo $testkeika_time; ?></div>
</div>
<div id="seikai">
正解数：<div id="seikai_val"><?php echo $seikai; ?></div>
</div>
<div id="tokuten">
得点数：<div id="tokuten_val"><?php echo $tokuten; ?></div>
</div>

<div id="qno">
<h1>
すべて終わりました。
</h1>
</div>

<div id="qtext">
<h2>
お疲れ様でした。このブラウザは閉じてください。
</h2>
</div>



<?php


//データベース接続を切断
//dbdiscon(&$PiobjRDB_Database);
//dbdiscon(&$PiobjALLDB_Database);

	$_SESSION['STARTTIME'] = "";
	$_SESSION['KEIKATIME'] = "";
	$_SESSION['STOPTIME'] = "";
	$_SESSION['TESTKEIKATIME'] = "";

	$_SESSION['TESTNO'] = "";

	$_SESSION['SEIKAI'] = "";
	$_SESSION['AYAMARI'] = "";
	$_SESSION['TOKUTEN'] = "";


?>
