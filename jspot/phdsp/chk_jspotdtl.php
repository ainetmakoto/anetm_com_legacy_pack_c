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

	//SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
        if (strlen($selecttype) > 0){
             $PistrSELECT = $selecttype;
             SQL_CHK_HTL1010_SELALLKENSAK($PiobjRDB_Database);
             $PistrSELECT = "";
        }else{
             SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
        }

	$sthd = $sth;
	if ($intRet == 0){
	//
	}else{
	//

             while( $row = mysql_fetch_array( $sthd) ){
                 $Vhki=$row['jspot_khn_id'] ;

                 $jspotname=$row['jspotname'] .'[' . $row[jspotarea] . ']';
                 $jspotadr='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]  ;
                 $jspottelno='TEL : ' . $row[jspotjtelno] ;
                 $jspotemail= trim($row[jspotemail]) ;


                 $hkioption["$Vhki"]='';

                 //さらに部屋のタイプでの空き部屋を検索します
        	$PistrKENSAK = "sts = '10' ";
        	$PistrKENSAK .= " and jspot_khn_id = '$Vhki' ";
        	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
        	$sth4 = $sth;
        	if ($intRet == 0){
        	//
                     $hkioption["$Vhki"]='該当なし';
                     $hkipricepage["$Vhki"]='#';  // 別途料金ページを作成する
        	}else{
        	//
                     $jsp_reserv["$Vhki"] = 0;
                     $jsp_suryo["$Vhki"] = 0;
                     $jsp_akir["$Vhki"] = 0;
                     $jsp_akim["$Vhki"] = '該当なし';
                     $hkipricepage["$Vhki"]='#';  // 別途料金ページを作成する

                     while( $row2 = mysql_fetch_array( $sth4) ){
                         $hkisub       = $row2['jspot_khn_id'] ;
                         $svstype      = $row2['svstype_khn_id'] ;
                         $svstypesuryo = $row2['svstypesuryo'] ;
                         $svstypename  = $row2['svstypename'] ;
                         
                         //このサービスタイプの部屋の数と空き部屋の数を調べます
                         //$option["$hki_$svstype"] = $svstypename;
                         $svstype_suryo["$Vhki_$svstype"] = $svstypesuryo;
                         $svstype_name["$Vhki_$svstype"] = $svstypename;


                         //さらに部屋のタイプでの空き部屋を検索します
                	 //$PistrKENSAK = "sts = '10' ";
                	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
                	 $PistrKENSAK .= " and jspot_khn_id = '$Vhki' ";
                	 $PistrKENSAK .= " and svstype_khn_id = '$svstype' ";

                         if (strlen($yymd)>0){
                             $PistrKENSAK .= " and strymd = '$yymd' ";
                         }else{
                             //デフォルトは当日 
                             $PistrKENSAK .= " and strymd = '" . date("Ymd", strtotime("+0 day"  )) . "' ";
                         }

                	 SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
                	 $sth2 = $sth;
                         $svstype_reserv["$Vhki_$svstype"] = $intRet;


                         $svstype_akir["$Vhki_$svstype"] = $svstype_reserv["$Vhki_$svstype"] / $svstype_suryo["$Vhki_$svstype"];
			/*
			 if ($svstype_akir["$Vhki_$svstype"] > 0.9){
                             $svstype_akim["$Vhki_$svstype"] = "×満";
                         }else if ($svstype_akir["$Vhki_$svstype"] > 0.7){
                             $svstype_akim["$Vhki_$svstype"] = "△空";
                         }else if ($svstype_akir["$Vhki_$svstype"] > 0.5){
                             $svstype_akim["$Vhki_$svstype"] = "△空";
                         }else if ($svstype_akir["$Vhki_$svstype"] > 0.3){
                             $svstype_akim["$Vhki_$svstype"] = "〇空";
                         }else {
                             $svstype_akim["$Vhki_$svstype"] = "◎空";
                         }
			*/
			 if ($svstype_akir["$Vhki_$svstype"] > 0.9){
                             $svstype_akim["$Vhki_$svstype"] = "×満";
                         }else if ($svstype_akir["$Vhki_$svstype"] > 0.7){
                             $svstype_akim["$Vhki_$svstype"] = "△空";
                         }else if ($svstype_akir["$Vhki_$svstype"] > 0.5){
                             $svstype_akim["$Vhki_$svstype"] = "△空";
                         }else {
                             $svstype_akim["$Vhki_$svstype"] = "〇空";
                         }

                         $hkioption["$Vhki"] .= $svstype_akim["$Vhki_$svstype"].":".$svstype_name["$Vhki_$svstype"]."<br>";


                         $jsp_reserv["$Vhki"] = $jsp_reserv["$Vhki"] + $svstype_reserv["$Vhki_$svstype"];
                         $jsp_suryo["$Vhki"] = $jsp_suryo["$Vhki"] + $svstypesuryo;
                         $jsp_akir["$Vhki"] = 0;
                         $jsp_akim["$Vhki"] = 0;

                         $jsp_akir["$Vhki"] = $jsp_reserv["$Vhki"] / $jsp_suryo["$Vhki"];
			/*
			 if ($jsp_akir["$Vhki"] > 0.9){
                             $jsp_akim["$Vhki"] = "×満";
                         }else if ($jsp_akir["$Vhki"] > 0.7){
                             $jsp_akim["$Vhki"] = "△空";
                         }else if ($jsp_akir["$Vhki"] > 0.5){
                             $jsp_akim["$Vhki"] = "△空";
                         }else if ($jsp_akir["$Vhki"] > 0.3){
                             $jsp_akim["$Vhki"] = "〇空";
                         }else {
                             $jsp_akim["$Vhki"] = "◎空";
                         }
			*/
			 if ($jsp_akir["$Vhki"] > 0.9){
                             $jsp_akim["$Vhki"] = "×満";
                         }else if ($jsp_akir["$Vhki"] > 0.7){
                             $jsp_akim["$Vhki"] = "△空";
                         }else if ($jsp_akir["$Vhki"] > 0.5){
                             $jsp_akim["$Vhki"] = "△空";
                         }else {
                             $jsp_akim["$Vhki"] = "〇空";
                         }

                     }


                 }

             }

	}

?>