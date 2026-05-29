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


$searcherea_ar = explode( ',', $AC );
$searchereatitle = $searcherea_ar[0];
$searchereaname  = $searcherea_ar[1];
$searchereaerea  = $searcherea_ar[2];
$jspotkensak = " jspotarea = '".$searchereaerea."'";
$groputype = "";


require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_ereaok&AC='.urlencode($AC);

require("$PCMOJPATH/phdsp/dsp_head.php");

?>


    <!-- HOTEL-LIST -->
    <section>
    	<article>

            <div id="container">
                
                <div id="h_add"><font color=#FF0000><h1><b>ÉGÉäÉAåüçı</b></h1></div>
                <div id="h_add"><?php echo $searchereatitle; ?></div>
                <div id="h_tel"><?php echo "ÅÑÅÑ".$searchereaerea; ?></div>


    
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
                <div id="h_pict"><img src="upimg/' . '0000000001' .'/'. $row[jspot_khn_id] .'/' . $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>
				<div id="h_status">ãÛé∫èÛãµÅF</div>
                <div id="h_status">
       ';
       //$hki=$row[jspot_khn_id];
       //require("$PCMOJPATH/phdsp/dsp_calender.php");
       //echo $hkioption[$row[jspot_khn_id]];
       echo "<h2>".$jsp_akim["$row[jspot_khn_id]"]."</h2>";
        print '
                </div>
				</div>
                <div id="h_yoyaku"><a href="m.php?sc=dsp_user_jspotdtl&hki=' . $row[jspot_khn_id]  . '&yymd=' . $yymd . '" >(' . $daystrnowfull . ')Ç≈ó\ñÒÇ÷</a></div>
                <div id="h_add">Åß' . $row[jspotzip] . ' ' . $row[jspotadr1] . '</div>
                <div id="h_tel">TEL : ' . $row[jspotjtelno] . '</div>
            </div>
        </article>
    </section>'
    ;
    }
    ?>
    <!-- HOTEL-LIST -->


            </div>
        </article>
    </section>
    					<!--pager--->
						<?PHP
						if( $_GET[i] == 0 ){
						if(mysql_num_rows($rs_row) == 0){
							print "äYìñÇµÇ‹ÇπÇÒ";
						}elseif(mysql_num_rows($rs_row) < 6){
							print "<p align='center' class='mb30'>1 Å` " . mysql_num_rows($rs_row) . " à ï\é¶ Å^ ";
						}else{
							print "<p align='center' class='mb30'>1 Å` 5 à ï\é¶";
							print " Å^ ";
						}
						}elseif(mysql_num_rows($rs_row) < ($_GET[i]+1)*5){
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " Å` " . mysql_num_rows($rs_row)  . " à ï\é¶ ";
						print " Å^ ";
						}else{
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " Å` " . ($_GET[i]*5+5) . " à ï\é¶ 
						";
						
							print " Å^ ";
						}
						print mysql_num_rows($rs_row) . "à íÜ</p>";
						
						print '
						<p align="center">';
						if(mysql_num_rows($rs_row) > 5) { //ÉåÉRÅ[ÉhÇ™6åèà»è„Ç†ÇÈÇ©
						if($_GET[i] >= 1) {
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . ($_GET[i]-1) ;
						print '" class="pager">';
						print '<<  --';
						print '</a>';
						print ' ';
						print '  ';	
						}
						if($_GET[i] < 5){ //25åèñ⁄Ç‹Ç≈à⁄ìÆÇµÇ»Ç¢
						$i = 0;
						}elseif($_GET[i]+5 > ceil(mysql_num_rows($rs_row) / 5) ){ //écÉåÉRÅ[ÉhêîÇ™25åèÅHà»â∫
						$i = ceil(mysql_num_rows($rs_row) / 5) - 10;
						}else{
						$i = $_GET[i] - 5; //25åèñ⁄à»ç~
						}
						if(mysql_num_rows($rs_row) >= 50){ //ÉåÉRÅ[ÉhÇ™50åèà»è„Ç†ÇÈèÍçá
						$int = 10;
						}else{
						$int = ceil(mysql_num_rows($rs_row)/5);
						}
						for($num = 0 ; $num < $int ; $num+=1){
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . $i ;
						print '" ';
						if($_GET[i]+1 == $i+1){
							print 'class="pagers">';
						}else{
							print 'class="pager">';
						}
						print $i+1;
						print '</a>';
						print '  ';
						$i++;
						}
						if(mysql_num_rows($rs_row) > ($_GET[i]+1)*5) {
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . ($_GET[i]+1) ;
						print '" class="pager">';
						print '--  >>';
						print '</a>';
						}
						}
						?>
					</p>
                    <!--pager--->
</div><!--container_end-->
    <script src="js/scripts-futta.js"></script>

<?php


require("$PCMOJPATH/phdsp/dsp_futta.php");
?>