<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

if (strlen($yymd)>0 ){
    
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));

//require("$PCMOJPATH/phdsp/chk_jspotlist.php");
//require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_top';

require("$PCMOJPATH/phdsp/dsp_head.php");

?>

<!--
<h1>WEBサーバーのSSL証明書が信頼されていません。</h1>
<h1>2016年4月からGoogleのセキュリティが強化され、SSL証明書が重要になています。</h1>
<h1>https でのアクセスの信頼がないため、GPSを利用できません。</h1>
<h1>GPSを使用するためには、サーバーのSSL証明書を正しく設定してください</h1>
<hr>
-->

    <main>
      <div id="current-position">
        <h2>getCurrentPosition</h2>
        <p class="status">処理中・・・</p>
        <p class="time">Timestamp: </p>
        <p class="lat">緯度： wait...</p>
        <p class="lon">経度： wait...</p>
        <p class="alt">高度：</p>
        <p class="acc">正確性：</p>
        <p class="alt-acc">高度の正確性：</p>
        <p class="heading">方位：</p>
        <p class="speed">速度：</p>
      </div>

      <div id="watch-position">
        <h2>watchPosition</h2>
        <p class="status">処理中・・・</p>
        <p class="time">Timestamp: </p>
        <p class="lat">緯度： wait...</p>
        <p class="lon">経度： wait...</p>
        <p class="alt">高度：</p>
        <p class="acc">正確性：</p>
        <p class="alt-acc">高度の正確性：</p>
        <p class="heading">方位：</p>
        <p class="speed">速度：</p>
      </div>
    </main>

    <!-- jquery -->
    <script src="https://code.jquery.com/jquery-2.1.4.min.js"></script>
    <script>
      (function(){
        /*
        Geolocation（緯度・経度）
        getCurrentPosition :or: watchPosition
        */

        // 対応しているかチェック
        if (!navigator.geolocation){
          alert("navigator.geolocation の対応しているブラウザを使用してください。");
        }else{
          /* 位置情報取得オプション option object */
          var option = {
            enableHighAccuracy: true, // より高精度な位置を求める
            maximumAge: 1,         // 最後の現在地情報取得が [maximuAge][ms]以内であればその情報を再利用する設定
            timeout: 10000          // timeout[ms]以内に現在地情報を取得できなければ、処理を終了
          };
          /* CurrentPosition */
          var current = 'current-position';
          navigator.geolocation.getCurrentPosition(
            function(position){ success(current, position); },
            function(error){ err(current, error); },
            option
          );
          /* watchPosition */
          var watch = 'watch-position';
          navigator.geolocation.watchPosition(
            function(position){
              success(watch, position);
            },
            function(error){ err(watch, error); },
            option
          );
        }
        // 位置情報の取得に成功した時の処理
        function success(id, position) {
          var time = position.timestamp;                 //タイムスタンプ
          var lat = position.coords.latitude;            //緯度
          var lon = position.coords.longitude;           //経度
          var alt = position.coords.altitude;            //高度
          var acc = position.coords.accuracy;            //正確性
          var alt_acc = position.coords.altitudeAccuracy;//高度の正確性
          var heading = position.coords.heading;         //方位
          var speed = position.coords.speed;             //速
          $('#'+id + " .status").html("緯度・経度: 取得完了！");
          $('#'+id + " .time").html("Timestamp: " + time);
          $('#'+id + " .lat").html("緯度[deg]: " + lat);
          $('#'+id + " .lon").html("経度[deg]: " + lon);
          $('#'+id + " .alt").html("高度[m]: " + alt);
          $('#'+id + " .acc").html("正確性[m]: " + acc);
          $('#'+id + " .alt-acc").html("高度の正確性[m]: " + alt_acc);
          $('#'+id + " .heading").html("方位[deg]: " + heading);
          $('#'+id + " .speed").html("速度[m/s]: " + speed);

          //次のページを自動コールします 
          location.href = "m.php?sc=dsp_user_gpssearch&yymd=<?php echo $yymd; ?>&lat=" + lat + "&lon=" + lon + "&acc=" + acc;
        }
        // 位置情報の取得に失敗した場合の処理
        function err(id, error){
          var e = "";
          if (error.code == 1) { //1＝位置情報取得が許可されてない（ブラウザの設定）
            e = "位置情報が許可されてません";
          }
          if (error.code == 2) { //2＝現在地を特定できない
            e = "現在位置を特定できません";
          }
          if (error.code == 3) { //3＝位置情報を取得する前にタイムアウトになった場合
            e = "位置情報を取得する前にタイムアウトになりました";
          }
          $('#'+id + " .status").html("エラー：" + e);
        }
      })();
    </script>


<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>