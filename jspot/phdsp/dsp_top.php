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


//ホテルの表示順
//適用は、ホテルのトップページの一覧のみ
//GPS位置情報は、距離が近い順、キーワード検索は絞り込みなので対象外
//$targetstrymd= date("Ymd", strtotime("-3 day"  )); //３日前からの予約件数
//$targetstrymd= date("Ymd", strtotime("+2 day"  )); //２日先からの予約件数
$targetstrymd= date("Ymd", strtotime("+0 day"  )); //本日からの予約件数
$targetstrymd= $yymd; //選択日付での予約件数
$sorttype=4;  //予約アクセスが多い順
$selectfromtype  = "JSP_JSPOT_KHN.jspot_khn_id,jspotname,jspotnamekana,jspotjtelno,jspothtelno,jspotemail,jspotzip,jspotadr1,jspotadr2,jspotadr3,jspotgrp,jspotarea,jspotpict,jspotcmnt,jspotlat,jspotlon,count(*) as dspno";
$selectfromgroup = "JSP_JSPOT_KHN.jspot_khn_id,jspotname,jspotnamekana,jspotjtelno,jspothtelno,jspotemail,jspotzip,jspotadr1,jspotadr2,jspotadr3,jspotgrp,jspotarea,jspotpict,jspotcmnt,jspotlat,jspotlon";
//$selectfromjoin  = "JSP_JSPOT_KHN left outer join JSP_RESERV_KHN on JSP_JSPOT_KHN.jspot_khn_id=JSP_RESERV_KHN.jspot_khn_id and JSP_RESERV_KHN.strymd >= '$targetstrymd'";
$selectfromjoin  = "JSP_JSPOT_KHN left outer join JSP_RESERV_KHN on JSP_JSPOT_KHN.jspot_khn_id=JSP_RESERV_KHN.jspot_khn_id and JSP_RESERV_KHN.strymd = '$targetstrymd'";
$selectfromorder = "dspno desc";
$selectfromkensak = "JSP_JSPOT_KHN.sts='10'";


require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_top';

require("$PCMOJPATH/phdsp/dsp_head.php");

?>






<!--global_menu-->    
<div id="container">
    <section>
        <article>
            <h1>HAYAMA HOTELS</h1>
            <div id="search_box" class="clearfix">
            <a href="m.php?sc=dsp_gps&yymd=<?php echo $yymd; ?>" >
            <img src="img/common/gps_search.jpg" width="100%" alt=""/>
            </a>
                <div id="area_box"><a href="m.php?sc=dsp_user_ereasearch&yymd=<?php echo $yymd; ?>" ><img src="img/common/area_search.jpg" width="100%" alt=""/></a></div>
                <div id="keyword_box">キーワード検索：<br>
        <form role="form" action="m.php" method=POST name=Form>
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_keywordsearch" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?PHP echo $svstype ?>" >
        <input type="hidden" name=svstime value="<?PHP echo $svstime ?>" >
                    <input type="text" name="keyword" id="name" value="" placeholder="キーワード検索" />
                    <input class="submit" type="submit" name="submit" value="">
                </form>
                </div>
            </div>
        </article>
    </section>
</div><!--container_end-->
    
    <!-- HOTEL-LIST -->
    <?php
    while( $row = mysql_fetch_array( $sth_jspotlist) ){
        print'
    <section>
    	<article>
        	<div id="h_title"><h1>' . $row[jspotname] . '</h1><h2>[' . $row[jspotarea] . ']</h2></div>
            <div id="container">
                <div class="clearfix">
                <!-- <div id="h_pict"><img src="img/jspot_img/' . $row[jspotpict] . '" width="100%" alt=""/></div> -->
                <div id="h_pict"><img src="upimg/' . '0000000001' .'/'. $row[jspot_khn_id] .'/'. $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>
				<div id="h_status">空室状況：'.$jsp_akim["$row[jspot_khn_id]"].'</div>
       ';
       //$hki=$row[jspot_khn_id];
       //require("$PCMOJPATH/phdsp/dsp_calender.php");
       //echo $hkioption[$row[jspot_khn_id]];
        print '
				</div>
                <div id="h_half">
                <div id="h_add">〒' . $row[jspotzip] . ' <br>' . $row[jspotadr2] . '' . $row[jspotadr3] . '</div>
                <div id="h_tel">TEL : <a href="tel:' . $row[jspotjtelno] . '">' . $row[jspotjtelno] . '</a></div>
				</div>
				<div id="h_half">
				<div id="h_yoyaku"><a href="m.php?sc=dsp_user_jspotdtl&hki=' . $row[jspot_khn_id]  . '&yymd=' . $yymd . '" >(' . $daystrnowfull . ')<br>で予約へ</a></div>
				<span">※日付変更はページ右上です。</span>
				</div><br clear="all">
				<hr>
            </div>
        </article>
    </section>'
    ;
    }
    ?>
    <!-- HOTEL-LIST -->
    					
</div><!--container_end-->
    <script src="js/scripts-futta.js"></script>

<?php


require("$PCMOJPATH/phdsp/dsp_futta.php");
?>