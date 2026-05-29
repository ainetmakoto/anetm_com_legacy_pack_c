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


require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_em';

require("$PCMOJPATH/phdsp/dsp_head.php");

$User_khn_ID=$ck;

             $PistrKENSAK = "sts = '10' ";
             $PistrKENSAK .= "and user_khn_id = '".$User_khn_ID."'";
             SQL_CHK_HTL1050_ALLKENSAK($PiobjRDB_Database);
             if ($intRet == 0){
        	//
                     $username  = "該当なし";
                     echo "エラーです。(ercode:220)<br>";
                     exit;

             }else{
        	//
                     $row = mysql_fetch_array($sth);
                     $username  = "お客様";
                     $userid  = $row['user_khn_id'] ;
                     $userpass  = $row['userpass'] ;
                     $userrank  = $row['userrank'] ;
                     $emailsts  = $row['emailsts'] ;

		     if ($emailsts == 10){
                     }else{

			 $Emailsts=10;
	                 $PistrUSER_KHN_ID = $User_khn_ID;
	                 SQL_UPD_HTL1050_EMAILSTS($PiobjRDB_Database);
		         
                     }

             }


?>


   
    <?php
        print'
    <section>
    	<article>
	';

	if ($emailsts == 10){
        //
             print '<h2>すでに確認済みです（有効）</h2>';
        }else{
        //
             print '<h2>確認ができました。</h2>';
             print '<h2>ご協力ありがとうございました。</h2>';
        }


        print'

            </div>
        </article>
    </section>'
    ;
    ?>



</p>



</div><!--container_end-->

    <script src="js/scripts-futta.js"></script>

<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>
