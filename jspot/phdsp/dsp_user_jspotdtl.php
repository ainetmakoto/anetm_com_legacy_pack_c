<?php

require_once("$PCMOJPATH/phdsp/func_string.php"); //ストリング関数
require_once("$PCMOJPATH/phdsp/func_jspotaki.php"); //関数

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//$Yoyakuymd = $yymd;

//$Hotel_khn_ID = $hki;


if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));

$daystrnoww= date("w", strtotime("$yymd"  ));  //曜日 20180202

require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_jspotdtl';

require("$PCMOJPATH/phdsp/dsp_head.php");

	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	$PistrORDERBY = "svstimekbn";
	$PistrORDERBY .= ",chkintime";
	$PistrORDERBY .= ",chkouttime";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$PistrORDERBY = "";
	$sthtime_list = $sth;
        //$svstime_option ='';
        //while( $row = mysql_fetch_array( $sthtime) ){
        //    $svstime_option .= '<option value="' . $row[svstime_khn_id] . '">' . $row[svstimename] . '</option>';
        //}
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	$PistrKENSAK .= "and svstimekbn = '10'";
	$PistrORDERBY = "svstimekbn";
	$PistrORDERBY .= ",chkintime";
	$PistrORDERBY .= ",chkouttime";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$PistrORDERBY = "";
	$sthtime_kyukeilist = $sth;

	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	$PistrKENSAK .= "and svstimekbn = '20'";
	$PistrORDERBY = "svstimekbn";
	$PistrORDERBY .= ",chkintime";
	$PistrORDERBY .= ",chkouttime";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$PistrORDERBY = "";
	$sthtime_syukuhakulist = $sth;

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


    <!-- HOTEL-MAIN -->
    <?php
    while( $row = mysql_fetch_array( $sth_jspotlist) ){
$jspotpict = $row[jspotpict];
$jspotimg01 = $row[jspotimg01];
$jspotimg02 = $row[jspotimg02];
$jspotimg03 = $row[jspotimg03];
$jspotimg04 = $row[jspotimg04];
$jspotimg05 = $row[jspotimg05];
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
				<div id="h_status">空室状況<font color=#FF0000><b>' . $jsp_akim["$Vhki"] . '</b></font></div>
				</div>
                <div id="h_add">〒' . $row[jspotzip] . ' ' . $row[jspotadr2] . '' . $row[jspotadr3] . '</div>
                <div id="h_tel">TEL : <a href="tel:' . $row[jspotjtelno] . '">' . $row[jspotjtelno] . '</a></div>
				<hr>
				
            </div>
        </article>
    </section>'
    ;
    }
				//<div id="h_status">空室状況<font color=#FF0000><b>' . $jsp_reserv["$Vhki"] . '</b></font> / ' . $jsp_suryo["$Vhki"] . '</div>
    ?>
    <!-- HOTEL-MAIN -->






<ul class="nav nav-tabs">
  <li class="active"><a data-toggle="tab" href="#home">宿泊プラン</a></li>
  <li><a data-toggle="tab" href="#menu1">休憩プラン</a></li>
  <li><a data-toggle="tab" href="#menu2">お部屋写真</a></li>
</ul>

<!-- TAB1 Start -->
<div class="tab-content">
  <div id="home" class="tab-pane fade in active">
    <p>
<!-- Start-->
<div id="cont_out">    


<?php
$recset=$sthtime_syukuhakulist;
require("$PCMOJPATH/phdsp/sub_dsp_user_jspotdtl.php");
?>
    
</div><!-- cont_out_end -->
<!-- End-->
    </p>
  </div>

<!-- TAB1 End -->
<!-- TAB2 Start -->

  <div id="menu1" class="tab-pane fade">
    <p>
<!-- Start-->
<div id="cont_out">    
    
<?php
$recset=$sthtime_kyukeilist;
require("$PCMOJPATH/phdsp/sub_dsp_user_jspotdtl.php");
?>
    
</div><!-- cont_out_end -->
<!-- End-->
    </p>
  </div>

<!-- TAB2 End -->
<!-- TAB3 Start -->

  <div id="menu2" class="tab-pane fade">
    <h3>お部屋写真</h3>
    <p>
<!-- Start-->
<div id="cont_out">    


    <!-- PLAN-LIST -->
    <hr>
    <section>
    	<article>
            <div id="container">
                <div class="clearfix">

    <?php
	if (strlen(trim($jspotimg01))>0){
		print'
                <div id="mh_pict"><img src="upimg/' . '0000000001' .'/' .$hki .'/' .trim($jspotimg01). '" width="100%" alt=""/></div>
		    ';
	}
	if (strlen(trim($jspotimg02))>0){
		print'
                <div id="mh_pict"><img src="upimg/' . '0000000001' .'/' .$hki .'/'. trim($jspotimg02) . '" width="100%" alt=""/></div>
		    ';
	}
	if (strlen(trim($jspotimg03))>0){
		print'
                <div id="mh_pict"><img src="upimg/' . '0000000001' .'/' .$hki .'/'. trim($jspotimg03) . '" width="100%" alt=""/></div>
		    ';
	}
	if (strlen(trim($jspotimg04))>0){
		print'
                <div id="mh_pict"><img src="upimg/' . '0000000001' .'/' .$hki .'/'. trim($jspotimg04) . '" width="100%" alt=""/></div>
		    ';
	}
	if (strlen(trim($jspotimg05))>0){
		print'
                <div id="mh_pict"><img src="upimg/' . '0000000001' .'/' .$hki .'/'. trim($jspotimg05) . '" width="100%" alt=""/></div>
		    ';
	}
    ?>

				</div>
            </div>
        </article>
    </section>
    <!-- PLAN-LIST -->

</div><!-- cont_out_end -->
<!-- End-->
    </p>
  </div>
<!-- TAB3 End -->


</div>








<!-- </p> -->



</div><!--container_end-->
<?PHP require_once "phdsp/dsp_forml.php";?>

    <script src="js/scripts-futta.js"></script>

<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>


