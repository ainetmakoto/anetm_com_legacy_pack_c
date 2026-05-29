<?php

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



$keyword_ar = explode( ' ', $keyword );
//$keywordtitle = $searcherea_ar[0];
//$keyword  = $searcherea_ar[1];
//$keyword  = $searcherea_ar[2];
$jspotkensak = "";
foreach ($keyword_ar as $keyw) {

    if (strlen(trim($keyw))>0){
        if (strlen($jspotkensak)>0){
            $jspotkensak .= " or ";
        }else{
            $jspotkensak .= "(";
        }
    
    
        $jspotkensak .= "(";
        $jspotkensak .= " jspotarea like '%".$keyw."%'";
        $jspotkensak .= " or jspotadr1 like '%".$keyw."%'";
        $jspotkensak .= " or jspotadr2 like '%".$keyw."%'";
        $jspotkensak .= " or jspotadr3 like '%".$keyw."%'";
        $jspotkensak .= " or jspotname like '%".$keyw."%'";
        $jspotkensak .= " or jspotnamekana like '%".$keyw."%'";
        $jspotkensak .= " or jspotjtelno like '%".$keyw."%'";
        $jspotkensak .= ")";
    }
}
if (strlen($jspotkensak)>0){
    $jspotkensak .= ")";
}

$groputype = "";


require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_keywordsearch&keyword='.urlencode($keyword);

require("$PCMOJPATH/phdsp/dsp_head.php");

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


   
    <!-- HOTEL-LIST -->
    <section>
    	<article>

            <div id="container">
                
                <div id="h_add"><font color=#FF0000><h1><b>キーワード検索</b></h1></div>
                <div id="h_add">該当したホテルを表示しています</div>
                <div id="h_tel"><?php echo "＞＞".$keyword; ?></div>






    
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
							print "該当しません";
						}elseif(mysql_num_rows($rs_row) < 6){
							print "<p align='center' class='mb30'>1 ～ " . mysql_num_rows($rs_row) . " 位表示 ／ ";
						}else{
							print "<p align='center' class='mb30'>1 ～ 5 位表示";
							print " ／ ";
						}
						}elseif(mysql_num_rows($rs_row) < ($_GET[i]+1)*5){
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " ～ " . mysql_num_rows($rs_row)  . " 位表示 ";
						print " ／ ";
						}else{
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " ～ " . ($_GET[i]*5+5) . " 位表示 
						";
						
							print " ／ ";
						}
						print mysql_num_rows($rs_row) . "位中</p>";
						
						print '
						<p align="center">';
						if(mysql_num_rows($rs_row) > 5) { //レコードが6件以上あるか
						if($_GET[i] >= 1) {
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . ($_GET[i]-1) ;
						print '" class="pager">';
						print '<<  --';
						print '</a>';
						print ' ';
						print '  ';	
						}
						if($_GET[i] < 5){ //25件目まで移動しない
						$i = 0;
						}elseif($_GET[i]+5 > ceil(mysql_num_rows($rs_row) / 5) ){ //残レコード数が25件？以下
						$i = ceil(mysql_num_rows($rs_row) / 5) - 10;
						}else{
						$i = $_GET[i] - 5; //25件目以降
						}
						if(mysql_num_rows($rs_row) >= 50){ //レコードが50件以上ある場合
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