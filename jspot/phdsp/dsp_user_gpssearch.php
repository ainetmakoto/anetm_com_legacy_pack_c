<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//$Yoyakuymd = $yymd;

//$Hotel_khn_ID = $hki;

//$hankeikm = 5;  //5km
$hankeikm = 500;  //500km

if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));

//echo $lat;
//echo $lon;
//echo $yymd;

$selecttype = "jspot_khn_id,jspotname,jspotnamekana,jspotjtelno,jspothtelno,jspotemail,jspotzip,jspotadr1,jspotadr2,jspotadr3,jspotgrp,jspotarea,jspotpict,jspotcmnt,jspotlat,jspotlon";
$selecttype .= ",";
$selecttype .= "  (";
$selecttype .= "    6371 * acos( "; //-- kmの場合は6371、mileの場合は3959
$selecttype .= "      cos(radians(".$lat."))";
$selecttype .= "      * cos(radians(jspotlat))";
$selecttype .= "      * cos(radians(jspotlon) - radians(".$lon."))";
$selecttype .= "      + sin(radians(".$lat."))";
$selecttype .= "      * sin(radians(jspotlat))";
$selecttype .= "    )";
$selecttype .= "  ) AS distance";

//$PistrKENSAK = "distance <= 5"; //-- 半径?km以内
//$jspotgpskensak = "distance <= $hankeikm"; //-- 半径?km以内
$PistrORDERBY = "distance";

$sorttype = 2; //距離が近い順

//echo $jspotkensak;


/*
SELECT
  id, name, latitude, longitude,
  (
    6371 * acos( -- kmの場合は6371、mileの場合は3959
      cos(radians(35.6804067))
      * cos(radians(latitude))
      * cos(radians(longitude) - radians(139.7550152))
      + sin(radians(35.6804067))
      * sin(radians(latitude))
    )
  ) AS distance
FROM
  spots
HAVING
  distance <= 3 -- 半径3km以内
ORDER BY
  distance -- 近い順(ASC)
LIMIT 10 -- 最大10件
;*/

require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_gpssearch&lat='.urlencode($lat).'&lon='.urlencode($lon).'&acc='.urlencode($acc);

require("$PCMOJPATH/phdsp/dsp_headgps.php");

	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$sthtime = $sth;
        $svstime_option ='';
        while( $row = mysql_fetch_array( $sthtime) ){
            $svstime_option .= '<option value="' . $row[svstime_khn_id] . '">' . $row[svstimename] . '</option>';
        }


	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	$sthtype = $sth;



//メールアドレスがない場合は、新規に追加へ誘導します 


//ユーザーIDを記憶取得します
//セッションに記憶します



?>

<div id="map"></div>


        <form role="form" action="m.php" method=POST name=Form>
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_gpssearch" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?PHP echo $svstype ?>" >
        <input type="hidden" name=svstime value="<?PHP echo $svstime ?>" >

    <!-- HOTEL-LIST -->
    <section>
    	<article>

            <div id="container">
                
                <div id="h_add"><font color=#FF0000><h1><b>GPS検索</b></h1></div>
                <div id="h_add"><?php echo $hankeikm ;?>km 圏内で該当したホテルを表示しています</div>
                <div id="h_tel"><?php echo "＞＞(".$lat.",".$lon.")"; ?></div>





    <!-- HOTEL-LIST -->
    <?php
$gpsmapjavascript="";
$fastlat="";
$fastlon="";
    while( $row = mysql_fetch_array( $sth_jspotlist) ){
        print'
    <section>
    	<article>
        	<div id="h_title"><h1>' . $row[jspotname] . '</h1><h2>[' . $row[jspotarea] . ']</h2></div>
            <div id="container">
                <div class="clearfix">
                <!-- <div id="h_pict"><img src="img/jspot_img/' . $row[jspotpict] . '" width="100%" alt=""/></div> -->
                <div id="h_pict"><img src="upimg/' . '0000000001' .'/'. $row[jspot_khn_id] .'/' . $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>
                <div id="h_status">距離 : ' . round($row[distance],1) . 'km</div>
				<div id="h_status">空室状況：</div>
                <div id="h_status">
       ';
       //$hki=$row[jspot_khn_id];
       //require("$PCMOJPATH/phdsp/dsp_calender.php");
       //echo $hkioption[$row[jspot_khn_id]];
       echo "<h2>".$jsp_akim["$row[jspot_khn_id]"]."</h2>";
        print '
                </div>
				</div>
                <div id="h_yoyaku"><a href="m.php?sc=dsp_user_jspotdtl&hki=' . $row[jspot_khn_id]  . '&yymd=' . $yymd . '" >(' . $daystrnowfull . ')で予約へ</a></div>
                <div id="h_add">〒' . $row[jspotzip] . ' ' . $row[jspotadr1] . '</div>
                <div id="h_tel">TEL : ' . $row[jspotjtelno] . '</div>
            </div>
        </article>
    </section>'
    ;
        $Vhki=$row['jspot_khn_id'] ;
        $jspotname[$Vhki]=$row['jspotname'] .'[' . $row[jspotarea] . ']';
        $jspotadr[$Vhki]='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]  ;
        $jspottelno[$Vhki]='TEL : ' . $row[jspotjtelno] ;
        $jspotlat[$Vhki]=$row[jspotlat] ;
        $jspotlon[$Vhki]=$row[jspotlon] ;
//        $jspname= preg_replace('@\p{Cc}@u', '', $row[jspotname]);
//        $jspname= preg_replace('@\p{Cc}@u', '', $row[jspotname]);
       // $jspname= $row[jspotname];

//        $jspname = trim(preg_replace('/[\x00-\x1f\x7f]/', '', $row[jspotname]));
        $jspname = trim($row[jspotname]);
        $jspname=str_replace("'","’",$jspname);


        $jspadr='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]. $row[jspotadr2]. $row[jspotadr3]  ;
        $jspadr=str_replace("'","’",$jspadr);
        if ($fastlat==""){
            $fastlat=$jspotlat[$Vhki];
            $fastlon=$jspotlon[$Vhki];
        }
//   $gpsmapjavascript .= " addMak('".$row['jspotname']."','".$row[jspotzip]."','R','".$jspotlat[$Vhki]."','".$jspotlon[$Vhki]."');";
//   $gpsmapjavascript .= " addMak('".$jspotname[$Vhki]."','".$jspotadr[$Vhki]."','R','".$jspotlat[$Vhki]."','".$jspotlon[$Vhki]."');";
//   $gpsmapjavascript .= " addMak('"."ホテル"."','"."住所"."','R','".$jspotlat[$Vhki]."','".$jspotlon[$Vhki]."');";
   $gpsmapjavascript .= " addMak('".$jspname."','".$jspadr."','R','".$jspotlat[$Vhki]."','".$jspotlon[$Vhki]."');";
//   $gpsmapjavascript .= " addMak('"."ホテル"."','".$jspadr."','R','".$jspotlat[$Vhki]."','".$jspotlon[$Vhki]."');";


//試験
//break;
    }
if ($fastlat==""){
    $fastlat=$lat;
    $fastlon=$lon;
}
    ?>
    <!-- HOTEL-LIST -->



            </div>
        </article>
    </section>


        </form>


   <script>
      var customLabel = {
        restaurant: {
          label: 'R'
        },
        bar: {
          label: 'B'
        }
      };

   
       function initMap() {
        var map = new google.maps.Map(document.getElementById('map'), {
          //center: new google.maps.LatLng(<?php echo $lat; ?>, <?php echo $lon; ?>),
          //  center: new google.maps.LatLng(-33.863276, 151.207977),
           center: new google.maps.LatLng(<?php echo $fastlat; ?>, <?php echo $fastlon; ?>),
          zoom: 12
        });
        var infoWindow = new google.maps.InfoWindow;

        //for(let i in ar) {
         //console.log(ar[i]);
        //}



        function addMak(name,adr,type,lat,lon){
              var name = name;
              var address = adr;
              var type = type;
              var point = new google.maps.LatLng(
                  parseFloat(lat),
                  parseFloat(lon));

              var infowincontent = document.createElement('div');
              var strong = document.createElement('strong');
              strong.textContent = name
              infowincontent.appendChild(strong);
              infowincontent.appendChild(document.createElement('br'));

              var text = document.createElement('text');
              text.textContent = address
              infowincontent.appendChild(text);
              var icon = customLabel[type] || {};
              var marker = new google.maps.Marker({
                map: map,
                position: point,
                label: icon.label
              });
              marker.addListener('click', function() {
                infoWindow.setContent(infowincontent);
                infoWindow.open(map, marker);
              });

            }

            <?php echo $gpsmapjavascript ?>

        }



        /*
          // Change this depending on the name of your PHP or XML file
          downloadUrl('https://storage.googleapis.com/mapsdevsite/json/mapmarkers2.xml', function(data) {
            var xml = data.responseXML;
            var markers = xml.documentElement.getElementsByTagName('marker');
            Array.prototype.forEach.call(markers, function(markerElem) {
              var name = markerElem.getAttribute('name');
              var address = markerElem.getAttribute('address');
              var type = markerElem.getAttribute('type');
              var point = new google.maps.LatLng(
                  parseFloat(markerElem.getAttribute('lat')),
                  parseFloat(markerElem.getAttribute('lng')));

              var infowincontent = document.createElement('div');
              var strong = document.createElement('strong');
              strong.textContent = name
              infowincontent.appendChild(strong);
              infowincontent.appendChild(document.createElement('br'));

              var text = document.createElement('text');
              text.textContent = address
              infowincontent.appendChild(text);
              var icon = customLabel[type] || {};
              var marker = new google.maps.Marker({
                map: map,
                position: point,
                label: icon.label
              });
              marker.addListener('click', function() {
                infoWindow.setContent(infowincontent);
                infoWindow.open(map, marker);
              });
            });
          });
        }
      */


      /*
      function downloadUrl(url, callback) {
        var request = window.ActiveXObject ?
            new ActiveXObject('Microsoft.XMLHTTP') :
            new XMLHttpRequest;

        request.onreadystatechange = function() {
          if (request.readyState == 4) {
            request.onreadystatechange = doNothing;
            callback(request, request.status);
          }
        };

        request.open('GET', url, true);
        request.send(null);
      }
      */

      function doNothing() {}
    </script>
    <script async defer
    src="https://maps.googleapis.com/maps/api/js?key=AIzaSyA7la83pSEKvzF04bHrOiG7oIjSh0XPhtk&callback=initMap"
     charset="utf-8"
    >
    </script>


<!-- 20180118 ACCORDION -->


<?PHP require_once "phdsp/dsp_forml.php";?>

    <script src="js/scripts-futta.js"></script>

<?php

require("$PCMOJPATH/phdsp/dsp_futtagps.php");
?>
