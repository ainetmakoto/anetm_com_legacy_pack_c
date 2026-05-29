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

require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_jspotdtl';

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
    <?php
    while( $row = mysql_fetch_array( $sth_jspotlist) ){
        print'
    <section>
    	<article>
        	<div id="h_title"><h1>' . $row[jspotname] . '</h1><h2>[' . $row[jspotarea] . ']</h2></div>
            <div id="container">
                <div class="clearfix">
                <div id="h_pict"><img src="img/jspot_img/' . $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>\
				</div>
                <div id="h_add">現在の空き室状況<font color=#FF0000><h1><b>' . $jsp_reserv["$Vhki"] . '</b></font> / ' . $jsp_suryo["$Vhki"] . '</h1></div>
                <div id="h_add">〒' . $row[jspotzip] . ' ' . $row[jspotadr1] . '</div>
                <div id="h_tel">TEL : ' . $row[jspotjtelno] . '</div>
            </div>
        </article>
    </section>'
    ;
    }
    ?>
    <!-- TYPE-LIST -->

    <?php
    while( $row = mysql_fetch_array( $sthtype) ){

    ?>

        <form  action="m.php" method=POST name="Form<?php echo $row[svstype_khn_id] ?>" >
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_jspotreg" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?php echo $row[svstype_khn_id] ?>" >

        <?php
             $svskey = $hki."_".$row[svstype_khn_id];
             $svstype = $row[svstype_khn_id];
             //echo $hki."_".$row[svstype_khn_id];
             //echo "aki:".$svstype_akim["$hki_$svstype"]."<br>";
             //echo "res".$svstype_reserv["$hki_$svstype"]."<br>" ;
             //echo "su".$svstype_suryo["$hki_$svstype"]."<br>" ;
             //echo "na".$svstype_name["$hki_$svstype"]."<br>" ;

            print'
        <section>
        	<article>
            <div id="container">
            	<div id="h_title"><h1>' . $row[svstypename] . '</h1><h2>[' . $svstype_akim["$hki_$svstype"] . ']</h2></div>
                <div id="h_add">現在の空き室状況<font color=#FF0000><h1><b>' . $svstype_reserv["$Vhki_$svstype"] . '</b></font> / ' . $svstype_suryo["$Vhki_$svstype"] . '</h1></div>
            ';
         ?>
            <select name="svstime">
                 <?php
             echo $svstime_option;
                 ?>
            </select>

<br>
<br>
<!--            <button type="button" class="btn btn-info"　onClick=doIt('dsp_user_jspotreg','<?php echo $row[svstype_khn_id] ?>'); ><i class="fa fa-save fa-lg"></i><?php echo $daystrnowfull ?> で予約手続き</button>  -->
            <input type="submit" value="<?php echo $daystrnowfull ?> で予約手続き" >
<br>
<br>
                <div id="h_yoyaku"><a href="#"  >▼PRICE▼</a></div>

            </div>
        </article>
    </section>'

        </form>
    <?php
    }
    ?>




<!--                <div id="h_yoyaku"><a href="m.php?sc=dsp_user_jspotdtl&hki=' . $row[jspot_khn_id]  . '&yymd=' . $yymd . '"  target="_blank">(' . $daystrnowfull . ')で予約する</a></div>
-->

</p>



</div><!--container_end-->
<?PHP require_once "phdsp/dsp_forml.php";?>

    <script src="js/scripts-futta.js"></script>

<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>
