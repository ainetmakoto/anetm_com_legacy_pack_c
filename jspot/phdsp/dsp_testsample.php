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
	$keika_time=-1;
	$stop_time=0;
	$testkeika_time=-1;
	$testno = "1";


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
$locstr2 = "'"."m.php?SC=dsp_testsamplenext&AC=".$year.$mon.$day.$hour.$min.$sec."';";

if ($testno == 1){
	$qno="問題１ (正解で 30点)";
	$qtext="みどりのはみがきは？";
	$rsel1="アクアフレッシュ";
	$rsel2="サンスター";
	$rsel3="はがき";
	$rsel4="はぶらし";
}else if ($testno == 2){
	$qno="問題２ (正解で 30点)";
	$qtext="思いがけない幸運に遭遇する事ををことわざで「いぬもあるけば？";
	$rsel1="ねこにコンチワ";
	$rsel2="あなにおちる";
	$rsel3="ぼうにあたる";
	$rsel4="なげきっす";

}else if ($testno == 3){
	$qno="問題３ (正解で 40点)";
	$qtext="無意味な事をことわざで「猫に？";
	$rsel1="またたび";
	$rsel2="フラッシュ";
	$rsel3="こばん";
	$rsel4="おでんわ";

}else{
	$locstr = "'"."m.php?SC=dsp_testsampleok&AC=".$year.$mon.$day.$hour.$min.$sec."';";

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

div#start_datetime{margin-left:auto;margin-right:auto; width:200px; height:35px; position:absolute; top:5px; left:10px; }
div#keika_time{margin-left:auto;margin-right:auto; width:200px; height:35px; position:absolute; top:45px; left:10px; }
div#testkeika_time{margin-left:auto;margin-right:auto; width:200px; height:35px; position:absolute; top:45px; left:100px; }
div#seikai{margin-left:auto;margin-right:auto; width:200px; height:35px; position:absolute; top:80px; left:10px; }
div#tokuten{margin-left:auto;margin-right:auto; width:200px; height:35px; position:absolute; top:80px; left:100px; }
div#countdown_time{margin-left:auto;margin-right:auto; width:260px; height:35px; position:absolute; top:5px; left:300px; }
div#qno{margin-left:auto;margin-right:auto; width:400px; height:35px; position:absolute; top:115px; left:20px;  }
div#qtext{margin-left:auto;margin-right:auto; width:400px; height:35px; position:absolute; top:175px; left:30px;  }
div#qsel{margin-left:auto;margin-right:auto; width:400px; height:35px; position:absolute; top:255px; left:40px;  }
div#qsend{margin-left:auto;margin-right:auto; width:400px; height:35px; position:absolute; top:355px; left:50px;  }
div#keika_time_val{}
div#countdown_time_val{}
div#testkeika_time_val{}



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

	if (getCookie( 'testkeika_time_val' )>0){
		document.Form1.ALLADDKEIKATIME.value  = getCookie( 'testkeika_time_val' );
	}
	if (getCookie( 'keika_time_val' )>0){
		document.Form1.ADDKEIKATIME.value  = getCookie( 'keika_time_val' );
		countdowntime = getCookie( 'countdowntime_val' );
	}
	if (getCookie( 'submitflg' )==1){
		document.Form1.r1.value  = getCookie( 'submitanss' );
		//alert("document.Form1.r1.value="+document.Form1.r1.value);
		document.Form1.submit();
	}


	umaStartUmalace();
}

//初期配置
function umaStartUmalace(){


	if (subflg==0){

		document.Form1.ADDKEIKATIME.value = document.Form1.ADDKEIKATIME.value *1 +1;
		document.Form1.ALLADDKEIKATIME.value = document.Form1.ALLADDKEIKATIME.value *1 +1;
		countdowntime=countdowntime-1;

		$('div#keika_time_val').text(document.Form1.ADDKEIKATIME.value);
		$('div#testkeika_time_val').text(document.Form1.ALLADDKEIKATIME.value);
		$('div#countdown_time_val').text(countdowntime);

		setCookie('testkeika_time_val',document.Form1.ALLADDKEIKATIME.value,1);
		setCookie('keika_time_val',document.Form1.ADDKEIKATIME.value,1);
		setCookie('countdowntime_val',countdowntime,1);

		if (countdowntime<=0){
			document.location.href = <?php echo $locstr2; ?>
		}

	}


	if (locstr.length>5){
		document.location.href = locstr;
	}else{
		//setTimeout("umaMainUmalace()", 30);
		//ImageStartTimer();
		setTimeout('umaStartUmalace()',1000);
	}


	//１問ごとに制限時間があり、制限時間を超えると次の問題に移る


}

function dosub(){
	if (subflg==0){
		check();
		setCookie('submitflg',"1",1);
		setCookie('submitanss',document.Form1.r1.value,1);
		//alert("document.Form1.r1.value="+document.Form1.r1.value);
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

function check() {
 for (var i = 0; i < document.Form1.r.length; i++){
  if(document.Form1.r[i].checked == true){
   document.Form1.r1.value = document.Form1.r[i].value;
  }
 }
}

//-->
</script>

</head>
<body onLoad="umaStartUmalaceLoad();" style="overflow: hidden;">

<form name=Form1 action="m.php" method="post">
<input type="hidden" name="SC" value="dsp_testsamplenext">
<input type="hidden" name="TESTNO" value="">
<input type="hidden" name="ADDKEIKATIME" value="-1">
<input type="hidden" name="ALLADDKEIKATIME" value="<?PHP echo $testkeika_time; ?>">
<input type="hidden" name="r1" value="">

<div id="start_datetime">
開始日時：<div id="start_datetime_val"><?php echo $start_datetime; ?></div>
</div>
<div id="keika_time">
経過秒：<div id="keika_time_val"><?php echo $keika_time; ?></div>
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
<div id="countdown_time">
<h1>
制限時間(秒)：<div id="countdown_time_val"><?php echo $countdown_time; ?></div>
</h1>
</div>

<div id="qno">
<h1>
<?php echo $qno; ?>
</h1>
</div>

<div id="qtext">
<h2>
<?php echo $qtext; ?>
</h2>
</div>
<br>

<div id="qsel">
<input type ="radio" name="r" value="1"><?php echo $rsel1; ?><br>
<input type ="radio" name="r" value="2"><?php echo $rsel2; ?><br>
<input type ="radio" name="r" value="3"><?php echo $rsel3; ?><br>
<input type ="radio" name="r" value="4"><?php echo $rsel4; ?><br>
</div>
<br><br>

<div id="qsend">
<input type ="button" name="sub1" onClick=dosub(); value="回答 送信">
</div>

</form>
<br><br>

<?php


//データベース接続を切断
//dbdiscon(&$PiobjRDB_Database);
//dbdiscon(&$PiobjALLDB_Database);

	$_SESSION['TESTNO'] = $testno;

	$_SESSION['TESTKEIKATIME']=$testkeika_time;


	$_SESSION['SEIKAI'] = $seikai;
	$_SESSION['AYAMARI'] = $ayamari;
	$_SESSION['TOKUTEN'] = $tokuten;

?>
