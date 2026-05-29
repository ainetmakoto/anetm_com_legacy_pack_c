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
    while( $ref = mysql_fetch_array( $sthtime_syukuhakulist) ){


	$Vjspot_khn_id   = $ref['jspot_khn_id'];
        $Vsvstime_khn_id = $ref['svstime_khn_id'];

        $Vsvstimename    = $ref['svstimename'];

       	$Vsvstimeprice = $ref['svstimeprice'];
       	$Vsvstimekbn   = $ref['svstimekbn'];
       	$Vsvstype_khn_id = $ref['svstype_khn_id'];
       	$Vsvsdtl = $ref['svsdtl'];
       	$Vchkintime = $ref['chkintime'];
       	$Vchkouttime = $ref['chkouttime'];

        $Vsvstime_sts    = $ref['sts'];
        $Vsvstime_nkyymd = $ref['nkyymd'];
        $Vsvstime_nkytim = $ref['nkytim'];
        $Vsvstime_trkymd = $ref['trkymd'];
        $Vsvstime_trktim = $ref['trktim'];


       	$Vmodesel        = $ref['modesel'];
       	$Vprnwsun        = $ref['prnwsun'];
       	$Vprnwmon        = $ref['prnwmon'];
       	$Vprnwtue        = $ref['prnwtue'];
       	$Vprnwwed        = $ref['prnwwed'];
       	$Vprnwthu        = $ref['prnwthu'];
       	$Vprnwfri        = $ref['prnwfri'];
       	$Vprnwsat        = $ref['prnwsat'];
       	$Vprnstrymd      = $ref['prnstrymd'];
       	$Vprnendymd      = $ref['prnendymd'];


       	$Vmodesuryo      = $ref['modesuryo'];
       	$Vsvstimesuryo   = $ref['svstimesuryo'];


        $Vsvstime_nkydatetime = $Vsvstime_nkyymd.$Vsvstime_nkytim;
        $Vsvstime_trkdatetime = $Vsvstime_trkymd.$Vsvstime_trktim;


	if (strlen($Vsvstime_nkydatetime)>=14){
		$Vsvstime_nkydatetime_y = substr($Vsvstime_nkydatetime,0,4);
		$Vsvstime_nkydatetime_m = substr($Vsvstime_nkydatetime,4,2);
		$Vsvstime_nkydatetime_d = substr($Vsvstime_nkydatetime,6,2);
		$Vsvstime_nkydatetime_hh = substr($Vsvstime_nkydatetime,8,2);
		$Vsvstime_nkydatetime_mm = substr($Vsvstime_nkydatetime,11,2);
		$Vsvstime_nkydatetime_ss = substr($Vsvstime_nkydatetime,14,2);
		//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
		$Vsvstime_nkydatetime = $Vsvstime_nkydatetime_y."/".$Vsvstime_nkydatetime_m."/".$Vsvstime_nkydatetime_d." ".$Vsvstime_nkydatetime_hh.":".$Vsvstime_nkydatetime_mm;
	}else{
		$Vsvstime_nkydatetime = "0000/00/00 00:00";
	}

	if (strlen($Vsvstime_trkdatetime)>=14){
		$Vsvstime_trkdatetime_y = substr($Vsvstime_trkdatetime,0,4);
		$Vsvstime_trkdatetime_m = substr($Vsvstime_trkdatetime,4,2);
		$Vsvstime_trkdatetime_d = substr($Vsvstime_trkdatetime,6,2);
		$Vsvstime_trkdatetime_hh = substr($Vsvstime_trkdatetime,8,2);
		$Vsvstime_trkdatetime_mm = substr($Vsvstime_trkdatetime,11,2);
		$Vsvstime_trkdatetime_ss = substr($Vsvstime_trkdatetime,14,2);
		//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
		$Vsvstime_trkdatetime = $Vsvstime_trkdatetime_y."/".$Vsvstime_trkdatetime_m."/".$Vsvstime_trkdatetime_d." ".$Vsvstime_trkdatetime_hh.":".$Vsvstime_trkdatetime_mm;
	}else{
		$Vsvstime_trkdatetime = "0000/00/00 00:00";
	}

	$PistrKENSAK = "svstype_khn_id='$Vsvstype_khn_id'";
	$PistrKENSAK .= " and sts='10'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
	//該当なし
	       	$Vsvstypename = '';
	       	$Vsvstypesuryo = '';
	}else{
	//該当あり
		$ref = mysql_fetch_array($sth);
		//$jspot_khn_id = $ref['jspot_khn_id'];
	       	$Vsvstypename = $ref['svstypename'];
	       	$Vsvstypesuryo = $ref['svstypesuryo'];

	}
	$Vsvstimekbnname=get_1030svstimekbn($Vsvstimekbn);

	$Tsvstimename=COV_TAGSTR($Vsvstimename);
	$Tsvstypename=COV_TAGSTR($Vsvstypename);
	$Tsvstimekbnname=COV_TAGSTR($Vsvstimekbnname);

	$Tsvsdtl=COV_TAGSTR($Vsvsdtl);


	$dspflg=0;

	if ($Vmodesel == "1"){
	//曜日指定
		if ($daystrnoww == "0" && $Vprnwsun == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "1" && $Vprnwmon == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "2" && $Vprnwtue == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "3" && $Vprnwwed == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "4" && $Vprnwthu == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "5" && $Vprnwfri == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "6" && $Vprnwsat == "1"){
			$dspflg=1;
		}
	}else if ($Vmodesel == "2"){
	//期間指定
		if ($Vprnstrymd <= $yymd && $Vprnendymd >= $yymd){
			$dspflg=1;
		}
	}else{
	//全期間
		$dspflg=1;
	}
	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
                         //さらに部屋のタイプでの空き部屋を検索します
		$PistrORDERBY = "";
                $PistrKENSAK = "sts = '10' ";
                $PistrKENSAK .= " and jspot_khn_id = '$Vjspot_khn_id' ";
                $PistrKENSAK .= " and svstype_khn_id = '$Vsvstype_khn_id' ";
                $PistrKENSAK .= " and svstime_khn_id = '$Vsvstime_khn_id' ";

                if (strlen($yymd)>0){
                       $PistrKENSAK .= " and strymd = '$yymd' ";
                }else{
                      //デフォルトは当日 
                       $PistrKENSAK .= " and strymd = '" . date("Ymd", strtotime("+0 day"  )) . "' ";
                }

                SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
                $PistrKENSAK = "";
                $sth2 = $sth;
                $svstimesuryo_reserv = $intRet;
	}else{
	//サービス数制限なし
	}

    ?>

        <form  action="m.php" method=POST name="Form<?php echo $Vsvstype_khn_id ?>" >
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_jspotreg" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?php echo $Vsvstype_khn_id ?>" >

        <input type="hidden" name=svstime value="<?php echo $Vsvstime_khn_id ?>" >

        <?php
             $svskey = $hki."_".$Vsvstype_khn_id;
             $svstype = $Vsvstype_khn_id;


             if ($Vchkintime > $Vchkouttime){
                 $yoku='★翌日';
             }else{
                 $yoku='';
             }


	//20180125 Start
	if ($svstype_reserv["$Vhki_$svstype"] >= $svstype_suryo["$Vhki_$svstype"] ){
		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、満室です。'.'</font>';
	}else{
		$submittag =  '<p align="center"><input type="submit" value="' . $daystrnowfull .' で予約手続き" id="bkbt""></p>';
	}
	//時間チェックは当日のみ
	$Chkyymd= date("Ymd", strtotime("+0 day"  ));
	if ($yymd == $Chkyymd){
		//日付と時刻の取得
		$Chktime = date ("H:i");
		if ($Vchkintime > $Vchkouttime){
                        //当日の予約は未来となるため売り止めなし（前日のチェックに判定をずらした）
			//if ($Chktime <= $Vchkintime){
			//	if ($Chktime >= $Vchkouttime){
			//		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			//	}
			//}
		}else{
			if ($Chktime >= $Vchkouttime){
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			}
		}
	}else if ($yymd > $Chkyymd){
		//未来の日付なら時刻関係なし
	}else{
		//過去の日付は前日なら時刻で判断する
		$Chksubyymd= date("Ymd", strtotime("-1 day"  )); //前日なら
		if ($yymd == $Chksubyymd){
			//日付と時刻の取得
			$Chktime = date ("H:i");
			if ($Vchkintime > $Vchkouttime){
				if ($Chktime >= $Vchkouttime){
					$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
				}
			}else{
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
			}
		}else{
			$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
		}
	}
	//20180125 End

	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
		if ($svstimesuryo_reserv >= $Vsvstimesuryo){
			$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、上限数量'.$Vsvstimesuryo.'に達しましたため売り止めです。'.'</font>';
		}
	}

        print'
    <!-- PLAN-LIST -->
    <section>
    	<article>
            <div id="container">
                <div class="clearfix">
                
                <div id="ph_details">
                	
                    <div id="ph_pname">'.$Tsvsdtl.'</div>
					<div id="ph_chkin"><strong>'.$Tsvstypename.'</strong> チェックイン'.$Vchkintime.'～'.$yoku.$Vchkouttime.'</div>
                    <div id="ph_half">
                	<div id="ph_add">現在の空き室状況<font color=#FF0000><b>' . get_jspotplanakimark($svstype_reserv["$Vhki_$svstype"],$svstype_suryo["$Vhki_$svstype"]) . '</b></font></div>
					</div>
					<div id="ph_half">
					<div id="ph_price">'.$Vsvstimeprice.'円</div>
					</div><br clear="all">
            ';

	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
	        print'
		★限定数量:'.$svstimesuryo_reserv.'/'.$Vsvstimesuryo.'<br>
		';
	}

	if ($dspflg == 1){
	//表示する
	}else{
	//表示しない
		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、期間限定です。'.'</font>';
	}

         ?>



<?php echo $submittag ?>


        </form>
    <?php

        print'
                </div>
            </div>
        </article>
    </section>
	<hr>
    <!-- PLAN-LIST -->
    '
    ;
    }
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
    while( $ref = mysql_fetch_array( $sthtime_kyukeilist) ){


	$Vjspot_khn_id   = $ref['jspot_khn_id'];
        $Vsvstime_khn_id = $ref['svstime_khn_id'];

        $Vsvstimename    = $ref['svstimename'];

       	$Vsvstimeprice = $ref['svstimeprice'];
       	$Vsvstimekbn   = $ref['svstimekbn'];
       	$Vsvstype_khn_id = $ref['svstype_khn_id'];
       	$Vsvsdtl = $ref['svsdtl'];
       	$Vchkintime = $ref['chkintime'];
       	$Vchkouttime = $ref['chkouttime'];

        $Vsvstime_sts    = $ref['sts'];
        $Vsvstime_nkyymd = $ref['nkyymd'];
        $Vsvstime_nkytim = $ref['nkytim'];
        $Vsvstime_trkymd = $ref['trkymd'];
        $Vsvstime_trktim = $ref['trktim'];


       	$Vmodesel        = $ref['modesel'];
       	$Vprnwsun        = $ref['prnwsun'];
       	$Vprnwmon        = $ref['prnwmon'];
       	$Vprnwtue        = $ref['prnwtue'];
       	$Vprnwwed        = $ref['prnwwed'];
       	$Vprnwthu        = $ref['prnwthu'];
       	$Vprnwfri        = $ref['prnwfri'];
       	$Vprnwsat        = $ref['prnwsat'];
       	$Vprnstrymd      = $ref['prnstrymd'];
       	$Vprnendymd      = $ref['prnendymd'];

       	$Vmodesuryo      = $ref['modesuryo'];
       	$Vsvstimesuryo   = $ref['svstimesuryo'];

        $Vsvstime_nkydatetime = $Vsvstime_nkyymd.$Vsvstime_nkytim;
        $Vsvstime_trkdatetime = $Vsvstime_trkymd.$Vsvstime_trktim;


	if (strlen($Vsvstime_nkydatetime)>=14){
		$Vsvstime_nkydatetime_y = substr($Vsvstime_nkydatetime,0,4);
		$Vsvstime_nkydatetime_m = substr($Vsvstime_nkydatetime,4,2);
		$Vsvstime_nkydatetime_d = substr($Vsvstime_nkydatetime,6,2);
		$Vsvstime_nkydatetime_hh = substr($Vsvstime_nkydatetime,8,2);
		$Vsvstime_nkydatetime_mm = substr($Vsvstime_nkydatetime,11,2);
		$Vsvstime_nkydatetime_ss = substr($Vsvstime_nkydatetime,14,2);
		//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
		$Vsvstime_nkydatetime = $Vsvstime_nkydatetime_y."/".$Vsvstime_nkydatetime_m."/".$Vsvstime_nkydatetime_d." ".$Vsvstime_nkydatetime_hh.":".$Vsvstime_nkydatetime_mm;
	}else{
		$Vsvstime_nkydatetime = "0000/00/00 00:00";
	}

	if (strlen($Vsvstime_trkdatetime)>=14){
		$Vsvstime_trkdatetime_y = substr($Vsvstime_trkdatetime,0,4);
		$Vsvstime_trkdatetime_m = substr($Vsvstime_trkdatetime,4,2);
		$Vsvstime_trkdatetime_d = substr($Vsvstime_trkdatetime,6,2);
		$Vsvstime_trkdatetime_hh = substr($Vsvstime_trkdatetime,8,2);
		$Vsvstime_trkdatetime_mm = substr($Vsvstime_trkdatetime,11,2);
		$Vsvstime_trkdatetime_ss = substr($Vsvstime_trkdatetime,14,2);
		//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
		$Vsvstime_trkdatetime = $Vsvstime_trkdatetime_y."/".$Vsvstime_trkdatetime_m."/".$Vsvstime_trkdatetime_d." ".$Vsvstime_trkdatetime_hh.":".$Vsvstime_trkdatetime_mm;
	}else{
		$Vsvstime_trkdatetime = "0000/00/00 00:00";
	}

	$PistrKENSAK = "svstype_khn_id='$Vsvstype_khn_id'";
	$PistrKENSAK .= " and sts='10'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
	//該当なし
	       	$Vsvstypename = '';
	       	$Vsvstypesuryo = '';
	}else{
	//該当あり
		$ref = mysql_fetch_array($sth);
		//$jspot_khn_id = $ref['jspot_khn_id'];
	       	$Vsvstypename = $ref['svstypename'];
	       	$Vsvstypesuryo = $ref['svstypesuryo'];

	}
	$Vsvstimekbnname=get_1030svstimekbn($Vsvstimekbn);

	$Tsvstimename=COV_TAGSTR($Vsvstimename);
	$Tsvstypename=COV_TAGSTR($Vsvstypename);
	$Tsvstimekbnname=COV_TAGSTR($Vsvstimekbnname);

	$Tsvsdtl=COV_TAGSTR($Vsvsdtl);

	$dspflg=0;
	if ($Vmodesel == "1"){
	//曜日指定
		if ($daystrnoww == "0" && $Vprnwsun == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "1" && $Vprnwmon == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "2" && $Vprnwtue == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "3" && $Vprnwwed == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "4" && $Vprnwthu == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "5" && $Vprnwfri == "1"){
			$dspflg=1;
		}
		if ($daystrnoww == "6" && $Vprnwsat == "1"){
			$dspflg=1;
		}
	}else if ($Vmodesel == "2"){
	//期間指定
		if ($Vprnstrymd <= $yymd && $Vprnendymd >= $yymd){
			$dspflg=1;
		}
	}else{
	//全期間
		$dspflg=1;
	}
	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
                         //さらに部屋のタイプでの空き部屋を検索します
		$PistrORDERBY = "";
                $PistrKENSAK = "sts = '10' ";
                $PistrKENSAK .= " and jspot_khn_id = '$Vjspot_khn_id' ";
                $PistrKENSAK .= " and svstype_khn_id = '$Vsvstype_khn_id' ";
                $PistrKENSAK .= " and svstime_khn_id = '$Vsvstime_khn_id' ";

                if (strlen($yymd)>0){
                       $PistrKENSAK .= " and strymd = '$yymd' ";
                }else{
                      //デフォルトは当日 
                       $PistrKENSAK .= " and strymd = '" . date("Ymd", strtotime("+0 day"  )) . "' ";
                }

                SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
                $PistrKENSAK = "";
                $sth2 = $sth;
                $svstimesuryo_reserv = $intRet;
	}else{
	//サービス数制限なし
	}


    ?>

        <form  action="m.php" method=POST name="Form<?php echo $Vsvstype_khn_id ?>" >
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_jspotreg" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?php echo $Vsvstype_khn_id ?>" >

        <input type="hidden" name=svstime value="<?php echo $Vsvstime_khn_id ?>" >

        <?php
             $svskey = $hki."_".$Vsvstype_khn_id;
             $svstype = $Vsvstype_khn_id;

             if ($Vchkintime > $Vchkouttime){
                 $yoku='★翌日';
             }else{
                 $yoku='';
             }


        print'
    <!-- PLAN-LIST -->
    <hr>
    <section>
    	<article>
            <div id="container">
                <div class="clearfix">
                <div id="ph_details">
                	
                    <div id="ph_pname">'.$Tsvsdtl.'</div>
					<div id="ph_chkin"><strong>'.$Tsvstypename.'</strong> チェックイン'.$Vchkintime.'～'.$yoku.$Vchkouttime.'</div>
                    <div id="ph_half">
                	<div id="ph_add">現在の空き室状況<font color=#FF0000><b>' . get_jspotplanakimark($svstype_reserv["$Vhki_$svstype"],$svstype_suryo["$Vhki_$svstype"]) . '</b></font></div>
					</div>
					<div id="ph_half">
					<div id="ph_price">'.$Vsvstimeprice.'円</div>
					</div><br clear="all">
				
            ';

	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
	        print'
		★限定数量:'.$svstimesuryo_reserv.'/'.$Vsvstimesuryo.'<br>
		';
	}


	//20180125 Start
	if ($svstype_reserv["$Vhki_$svstype"] >= $svstype_suryo["$Vhki_$svstype"] ){
		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、満室です。'.'</font>';
	}else{

		$submittag =  '<p align="center"><input type="submit" value="' . $daystrnowfull .' で予約手続き" id="bkbt"></p>';
	}
	//日付と時刻の取得
	//時間チェックは当日のみ
	$Chkyymd= date("Ymd", strtotime("+0 day"  ));
	if ($yymd == $Chkyymd){
		//日付と時刻の取得
		$Chktime = date ("H:i");
		if ($Vchkintime > $Vchkouttime){
                        //当日の予約は未来となるため売り止めなし（前日のチェックに判定をずらした）
			//if ($Chktime <= $Vchkintime){
			//	if ($Chktime >= $Vchkouttime){
			//		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			//	}
			//}
		}else{
			if ($Chktime >= $Vchkouttime){
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			}
		}
	}else if ($yymd > $Chkyymd){
		//未来の日付なら時刻関係なし
	}else{
		//過去の日付は前日なら時刻で判断する
		$Chksubyymd= date("Ymd", strtotime("-1 day"  )); //前日なら
		if ($yymd == $Chksubyymd){
			//日付と時刻の取得
			$Chktime = date ("H:i");
			if ($Vchkintime > $Vchkouttime){
				if ($Chktime >= $Vchkouttime){
					$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
				}
			}else{
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
			}
		}else{
			$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
		}
	}
	//20180125 End


	if ($Vmodesuryo == "1"){
	//サービス限定数量指定あり
		if ($svstimesuryo_reserv >= $Vsvstimesuryo){
			$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、上限数量'.$Vsvstimesuryo.'に達しましたため売り止めです。'.'</font>';
		}
	}

	if ($dspflg == 1){
	//表示する
	}else{
	//表示しない
		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、期間限定です。'.'</font>';
	}

         ?>

<?php echo $submittag ?>

        </form>
    <?php

        print'
                </div>
            </div>
        </article>
    </section>
    <!-- PLAN-LIST -->
    '
    ;
    }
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
