<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

        if (strlen($hki)>0){
            //将来数が増えた場合は、このページ表示中のリストの分だけで検索するようにする 
            $PistrKENSAK = "sts = '10' ";
            $PistrKENSAK .= " and jspot_khn_id = '$hki' ";
        }else if (strlen($jspotkensak)>0){
            //将来数が増えた場合は、このページ表示中のリストの分だけで検索するようにする 
            $PistrKENSAK = "sts = '10' ";
            $PistrKENSAK .= " and ".$jspotkensak;
        }else if (strlen($jspotgpskensak)>0){
            //将来数が増えた場合は、このページ表示中のリストの分だけで検索するようにする 
            $PistrKENSAK = "sts = '10' ";
            $PistrKENSAK .= " and ".$jspotgpskensak;
        }else{
            //将来数が増えた場合は、このページ表示中のリストの分だけで検索するようにする 
            $PistrKENSAK = "sts = '10' ";
        }

        if ($sorttype == 1){
        //名前順
             $PistrORDERBY = "jspotname";

        }else if ($sorttype == 2){
        //距離が近い順
             $PistrORDERBY = "distance";

        }else if ($sorttype == 3){
        //空き室が空いている順
             $PistrORDERBY = "";

        }else if ($sorttype == 4){
        //予約が多い順
             $PistrORDERBY = "dspno";

        }else{
             $PistrORDERBY = "jspot_khn_id";
        }

        if (strlen($groputype) > 0){
             $PistrGROUPBY = $groputype;
             $PistrSELECT = $groputype.",count(*) as c1";
             SQL_CHK_HTL1010_SELALLKENSAK($PiobjRDB_Database);
             $PistrSELECT = "";
        }else if (strlen($selecttype) > 0){
             $PistrSELECT = $selecttype;
             SQL_CHK_HTL1010_SELALLKENSAK($PiobjRDB_Database);
             $PistrSELECT = "";
        }else if (strlen($selectfromtype) > 0 && strlen($selectfromjoin) > 0 && strlen($selectfromgroup) > 0 && strlen($selectfromorder) > 0 && strlen($selectfromkensak) > 0){
             $PistrKENSAK = $selectfromkensak;
             $PistrSELECT = $selectfromtype;
             $PistrFROMS  = $selectfromjoin;
	     $PistrORDERBY = $selectfromorder;
             $PistrGROUPBY = $selectfromgroup;
             SQL_CHK_HTL1010_SELALLKENSAKJYOIN($PiobjRDB_Database);
             $PistrSELECT = "";
	     $PistrFROMS = "";
        }else{
             SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
        }
        $PistrKENSAK = "";
        $PistrORDERBY = "";
        $PistrGROUPBY = "";
	$PistrFROMS = "";
	$sth_jspotlist = $sth;

?>