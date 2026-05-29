<?php

//一回目の延長した場合のバッチ
//予約来店予定時刻から１時間後に再延長するかキャンセルするかをメールする

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once("$PCMOJPATH/phdsp/func_string.php"); //ストリング関数

if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));



$minafter = 60;  //60分後

$min24after = $minafter + 1440; //1440分をさらに追加する(24時間=1440分) 60分後の場合は 前日から1500分後とみる
$minafter = "-".$minafter." minutes";
$min24after = "-".$min24after." minutes";
echo "minafter=".$minafter."\n";
echo "min24after=".$min24after."\n";
$timestampadd = strtotime( $minafter ); //当日から分後
$timestamp24add = strtotime( $min24after ); //前日から分後
$Kijyunday   = date("YmdH:i",$timestampadd);    //当日から分後
$Kijyun24day = date("YmdH:i",$timestamp24add);  //前日から分後
$PistrENDYYMD     = substr($Kijyunday,0,8);
$PistrENDTIME     = substr($Kijyunday,8,5);
$PistrEND24YYMD   = substr($Kijyun24day,0,8);
$PistrEND24TIME   = substr($Kijyun24day,8,5);
$PistrEND24TIME = substr((substr($PistrEND24TIME,0,2)+124),1,2).(substr($PistrEND24TIME,2,3)); //DB記録は24時間法で翌日以降は24-

echo "PistrENDYYMD=".$PistrENDYYMD."\n";
echo "PistrENDTIME=".$PistrENDTIME."\n";
echo "PistrEND24YYMD=".$PistrEND24YYMD."\n";
echo "PistrEND24TIME=".$PistrEND24TIME."\n";

	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,reserv_khn_id desc";

        $PistrKENSAK   = " sts in ('15') ";

        $PistrKENSAK   .= " and (( ";
        $PistrKENSAK   .= "   strymd = '$PistrENDYYMD' ";
        $PistrKENSAK   .= " and strtim <= '$PistrENDTIME' ";
        $PistrKENSAK   .= " ) or ( ";
        $PistrKENSAK   .= "   strymd = '$PistrEND24YYMD' ";
        $PistrKENSAK   .= " and strtim <= '$PistrEND24TIME' ";
        $PistrKENSAK   .= " )) ";


        //$PistrKENSAK   .= " and user_khn_id in (select user_khn_id from JSP_USER_KHN where emailsts='0' and sts='10') ";
        $PistrKENSAK   .= " and user_khn_id in (select user_khn_id from JSP_USER_KHN where  sts='10') ";

	echo $PistrKENSAK."\n";
	SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
		echo "該当なし<br>"."\n";
	}else{

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vreserv_khn_id = $ref['reserv_khn_id'];
       			$Vuser_khn_id   = $ref['user_khn_id'];
       			$Vstrymd   = $ref['strymd'];
                        $Vnkyymd = $ref['nkyymd'];
                        $Vnkytim = $ref['nkytim'];



		       	$Vreservorder = $ref['reservorder'];
		       	$Vreservcmnt = $ref['reservcmnt'];
		       	$Vuser_khn_id = $ref['user_khn_id'];
		       	$Vsvstime_khn_id = $ref['svstime_khn_id'];
		       	$Vsvstype_khn_id = $ref['svstype_khn_id'];
		       	$Vreservlat = $ref['reservlat'];
		       	$Vreservlon = $ref['reservlon'];
		       	$Vreservacc = $ref['reservacc'];
		       	$Vstrymd = $ref['strymd'];
		       	$Vstrtim = $ref['strtim'];
		       	$Vendymd = $ref['endymd'];
		       	$Vendtim = $ref['endtim'];

                        $Vreserv_sts    = $ref['sts'];
                        $Vreserv_nkyymd = $ref['nkyymd'];
                        $Vreserv_nkytim = $ref['nkytim'];
                        $Vreserv_trkymd = $ref['trkymd'];
                        $Vreserv_trktim = $ref['trktim'];

		       	$Vreserv_strymd = $ref['strymd'];
		       	$Vreserv_strtim = $ref['strtim'];
		       	$Vreserv_endymd = $ref['endymd'];
		       	$Vreserv_endtim = $ref['endtim'];

                        $Vreserv_nkydatetime = $Vreserv_nkyymd.$Vreserv_nkytim;
                        $Vreserv_trkdatetime = $Vreserv_trkymd.$Vreserv_trktim;

                        $Vreserv_strdatetime = $Vreserv_strymd.$Vreserv_strtim;
                        $Vreserv_enddatetime = $Vreserv_endymd.$Vreserv_endtim;

			if (strlen($Vreserv_nkydatetime)>=14){
				$Vreserv_nkydatetime_y = substr($Vreserv_nkydatetime,0,4);
				$Vreserv_nkydatetime_m = substr($Vreserv_nkydatetime,4,2);
				$Vreserv_nkydatetime_d = substr($Vreserv_nkydatetime,6,2);
				$Vreserv_nkydatetime_hh = substr($Vreserv_nkydatetime,8,2);
				$Vreserv_nkydatetime_mm = substr($Vreserv_nkydatetime,11,2);
				$Vreserv_nkydatetime_ss = substr($Vreserv_nkydatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vreserv_nkydatetime = $Vreserv_nkydatetime_y."/".$Vreserv_nkydatetime_m."/".$Vreserv_nkydatetime_d." ".$Vreserv_nkydatetime_hh.":".$Vreserv_nkydatetime_mm;
			}else{
				$Vreserv_nkydatetime = "0000/00/00 00:00";
			}

			if (strlen($Vreserv_trkdatetime)>=14){
				$Vreserv_trkdatetime_y = substr($Vreserv_trkdatetime,0,4);
				$Vreserv_trkdatetime_m = substr($Vreserv_trkdatetime,4,2);
				$Vreserv_trkdatetime_d = substr($Vreserv_trkdatetime,6,2);
				$Vreserv_trkdatetime_hh = substr($Vreserv_trkdatetime,8,2);
				$Vreserv_trkdatetime_mm = substr($Vreserv_trkdatetime,11,2);
				$Vreserv_trkdatetime_ss = substr($Vreserv_trkdatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vreserv_trkdatetime = $Vreserv_trkdatetime_y."/".$Vreserv_trkdatetime_m."/".$Vreserv_trkdatetime_d." ".$Vreserv_trkdatetime_hh.":".$Vreserv_trkdatetime_mm;
			}else{
				$Vreserv_trkdatetime = "0000/00/00 00:00";
			}

			$Vreserv_strdatetimeyoku='';
			if (strlen($Vreserv_strdatetime)>=12){
				$Vreserv_strdatetime_y = substr($Vreserv_strdatetime,0,4);
				$Vreserv_strdatetime_m = substr($Vreserv_strdatetime,4,2);
				$Vreserv_strdatetime_d = substr($Vreserv_strdatetime,6,2);
				$Vreserv_strdatetime_hh = substr($Vreserv_strdatetime,8,2);
				$Vreserv_strdatetime_mm = substr($Vreserv_strdatetime,11,2);
				//$Vreserv_strdatetime_ss = substr($Vreserv_strdatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vreserv_strdatetime = $Vreserv_strdatetime_y."/".$Vreserv_strdatetime_m."/".$Vreserv_strdatetime_d." ".$Vreserv_strdatetime_hh.":".$Vreserv_strdatetime_mm;

				if($Vreserv_strdatetime_hh>23){
		                       $targetTime = strtotime(substr($Vreserv_strymd,0,4).'-'.substr($Vreserv_strymd,4,2).'-'.substr($Vreserv_strymd,6,2).' 00:00:00');
		                       $goraitenyoyakuday = date("Y/m/d", strtotime("+1 day"  ,$targetTime  ));

					$yokuday='翌日';
					$Vreserv_strdatetime_hh=$Vreserv_strdatetime_hh-24;
					$Vreserv_strdatetimeyoku = '(★翌'.$goraitenyoyakuday."の".$Vreserv_strdatetime_hh.":".$Vreserv_strdatetime_mm.')';
				}

			}else{
				$Vreserv_strdatetime = "0000/00/00 00:00";
			}

			if (strlen($Vreserv_enddatetime)>=12){
				$Vreserv_enddatetime_y = substr($Vreserv_enddatetime,0,4);
				$Vreserv_enddatetime_m = substr($Vreserv_enddatetime,4,2);
				$Vreserv_enddatetime_d = substr($Vreserv_enddatetime,6,2);
				$Vreserv_enddatetime_hh = substr($Vreserv_enddatetime,8,2);
				$Vreserv_enddatetime_mm = substr($Vreserv_enddatetime,11,2);
				//$Vreserv_enddatetime_ss = substr($Vreserv_enddatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vreserv_enddatetime = $Vreserv_enddatetime_y."/".$Vreserv_enddatetime_m."/".$Vreserv_enddatetime_d." ".$Vreserv_enddatetime_hh.":".$Vreserv_enddatetime_mm;
			}else{
				$Vreserv_enddatetime = "0000/00/00 00:00";
			}

			//$Vreservstsname=get_1020sts($Vreserv_sts);

			//$Treservorder=COV_TAGSTR($Vreservorder);
			//$Treservstsname=COV_TAGSTR($Vreservstsname);



			//ここで、ホテル  のサービス IDをチェックする
			$PistrORDERBY  = "";
			$PistrKENSAK = "sts = '10' ";
			$PistrKENSAK .= "and jspot_khn_id = '".$Vjspot_khn_id."'";
			SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
			$sthtype = $sth;
			if ($intRet == 0){
			//
				$Vjspotname= "該当なし";
				$Vjspotadr="";
				$Vjspottelno="";
		                $Vjspotemail= "" ;
			}else{
			//
				$row = mysql_fetch_array($sthtype);
				$Vjspotname=$row['jspotname'] .'[' . $row[jspotarea] . ']';
				$Vjspotadr='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]  ;
				$Vjspottelno='TEL : ' . $row[jspotjtelno] ;
		                $Vjspotemail= trim($row[jspotemail]) ;
		        }


			//ここで、ホテル  のサービス IDをチェックする
			$PistrORDERBY  = "";
			$PistrKENSAK = "sts = '10' ";
			$PistrKENSAK .= "and jspot_khn_id = '".$Vjspot_khn_id."'";
			$PistrKENSAK .= "and svstype_khn_id = '".$Vsvstype_khn_id."'";
			SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
			$sthtype = $sth;
			if ($intRet == 0){
			//
		             $Vsvstypename  = "該当なし";
			}else{
			//
		             $row = mysql_fetch_array($sthtype);
		             $Vsvstypesuryo = $row['svstypesuryo'] ;
		             $Vsvstypename  = $row['svstypename'] ;
		        }


			//ここで、ホテル  のサービス IDをチェックする
			$PistrORDERBY  = "";
			$PistrKENSAK = "sts = '10' ";
			$PistrKENSAK .= "and jspot_khn_id = '".$Vjspot_khn_id."'";
			$PistrKENSAK .= "and svstime_khn_id = '".$Vsvstime_khn_id."'";
			SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
			$sthtime = $sth;
			if ($intRet == 0){
			//
		             $Vsvstimename  = "該当なし";
		             $Vsvstimekbn   = "00" ;
		             $Vsvsdtl       = "";
		             $Vsvstimeprice = "" ;
		             $Vchkintime    = "00:00" ;
		             $Vchkouttime   = "23:00" ;
			}else{
			//
		             $row = mysql_fetch_array($sthtime);
		             $Vsvstimename  = $row['svstimename'] ;
		             $Vsvstimekbn   = $row['svstimekbn'] ;
		             $Vsvstimeprice = $row['svstimeprice'] ;
		             $Vsvsdtl       = $row['svsdtl'] ;
		             $Vchkintime    = $row['chkintime'] ;
		             $Vchkouttime   = $row['chkouttime'] ;
		        }


			$Vsvstimekbnname = get_1030svstimekbn($Vsvstimekbn);

			/////
		       $strtime = $Vstrtim;
			$strtimes = substr($strtime,0,2);
		       $jspot_khn_ID = $Vjspot_khn_id;
		       $svstype_khn_ID = $Vsvstype_khn_id;
		       $svstime_khn_ID = $Vsvstime_khn_id;
		       $strymd = $Vstrymd;
	               $yokuday=0; //当日
			if ($strtimes > "24") {
	               //翌日
				$strtime = substr( ($strtimes - 24 + 100) ,1,2).':00';
				echo " strtimes=".$strtimes." strtime=".$strtime."\n";

	                       $yokuday=1;
	                       $targetTime = strtotime(substr($strymd,0,4).'-'.substr($strymd,4,2).'-'.substr($strymd,6,2).' 00:00:00');
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("+1 day"  ,$targetTime  ));
	                       $strtimem = 'ご来店予約日の★翌日'.$goraitenyoyakuday.'の'.substr($strtime,1,5); //お客様メール案内は翌日表記にしてあげる
	                       $strtime = substr((substr($strtime,1,2)+124),1,2).':00'; //DB記録は24時間法で翌日以降は24-
			}else{
	                       $strtimem = 'ご来店予約日の'.substr($strtime,0,5); //お客様メール案内時刻
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("$yymd"  ));
			}
		       $strtim = $strtime;
		       $endymd = $Strymd;
		       $endtim = '23:00';
			/////

		/*
			////////////////
		       //$user_khn_ID = $userid;
		       $jspot_khn_ID = $Vjspot_khn_id;
		       $svstype_khn_ID = $Vsvstype_khn_id;
		       $svstime_khn_ID = $Vsvstime_khn_id;
		       $strymd = $Vstrymd;
	               $yokuday=0; //当日
	               if(strlen($strtime)>5){
	               //翌日
	                       $yokuday=1;
	                       $targetTime = strtotime(substr($yymd,0,4).'-'.substr($yymd,4,2).'-'.substr($yymd,6,2).' 00:00:00');
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("+1 day"  ,$targetTime  ));
	                       $strtimem = 'ご来店予約日の★翌日'.$goraitenyoyakuday.'の'.substr($strtime,1,5); //お客様メール案内は翌日表記にしてあげる
	                       $strtime = substr((substr($strtime,1,2)+124),1,2).':00'; //DB記録は24時間法で翌日以降は24-
	               }else{
	                       $strtimem = 'ご来店予約日の'.substr($strtime,0,5); //お客様メール案内時刻
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("$yymd"  ));
	               }
		       $strtim = $strtime;
		       $endymd = $Strymd;
		       $endtim = '23:00';
			////////////////

		*/



			//ユーザー向けにメールを配信する
			$PistrKENSAK = "sts = '10' ";
			$PistrKENSAK .= "and user_khn_id = '".$Vuser_khn_id."'";
			SQL_CHK_HTL1050_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$row = mysql_fetch_array($sth);
				$username  = "お客様";
				$userid  = $row['user_khn_id'] ;
				$userpass  = $row['userpass'] ;
				$useremail = $row['useremail'] ;
				$userrank  = $row['userrank'] ;
				$emailsts  = $row['emailsts'] ;


			        //$RndoderID= mt_rand(0, 65536);
			        //$RndoderID=$RndoderID+100000;
			        //８文字マックスだった $Pass=$Trkymd.$hour.$min.$sec.$RndoderID.'fp';
			        //$reservorder=$RndoderID."-".$min.$Trkymd."-".$sec.$hour;
				$reservorder=$Vreservorder;


				//$enchourl=$PCSSL_10."/m.php?sc=dsp_user_em_entyo&ck=$userid&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";
				//$canurl=$PCSSL_10."/m.php?sc=dsp_user_em_cancel&ck=$userid&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";

				$daystrnowfull= date("Y/m/d", strtotime("$Vstrymd"  ));


				//$useremail    =
				$url          = $PCSSL_10."/m.php?sc=dsp_user_em_entyo2&ck=$Vreserv_khn_id&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";
				$canurl       = $PCSSL_10."/m.php?sc=dsp_user_em_can&ck=$Vreserv_khn_id&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";
				$user_khn_id  = $userid;
				//$userpass     =
				//$useremail    =
				//$reservorder  =
				//$daystrnowfull=
				//$strtimem     =
				$svstimename  = $Vsvstimename;
				$svstypename  = $Vsvstypename;
				//$useremail    =
				$jspotname    = $Vjspotname;
				$jspotadr     = $Vjspotadr;
				$jspottelno   = $Vjspottelno;
				//$now          =
				$svstimekbnname=$Vsvstimekbnname;
				$svstimeprice = $Vsvstimeprice;
				$chkintime    = $Vchkintime;
				$chkouttime   = $Vchkouttime;

				$yoyakuymdtime = $Vreserv_nkydatetime;

				require_once("./phmail/mail_jspotemailchkinselnext.php");
				mail_jspotemailchkinselnext($useremail,"hname",$url,$canurl,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime,$yoyakuymdtime);
				if (strlen($Vjspotemail)>3){
				//ホテルあてにもメールを飛ばす
					//mail_jspotemailchkinselnext($Vjspotemail,"hname",$url,$canurl,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime,$yoyakuymdtime);
				}
			}


			$PistrRESERV_KHN_ID = $Vreserv_khn_id;

	                $Sts=22;
			SQL_UPD_HTL1020_STS($PiobjRDB_Database);
	        	echo '遅刻確認中２回目確認'."reserv_khn_id: ".$Vreserv_khn_id." ($Vnkyymd $Vnkytim)$Vstrymd:$Vuser_khn_id<br>\n";


		}
	}

	echo "完了<br>"."\n";

?>
