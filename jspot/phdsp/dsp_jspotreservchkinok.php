<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN
require_once("./phdsp/func_string.php"); //ストリング関数

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";

//ID系のみ
$center_khn_ID=$Center_khn_ID;  //INSERT
$jspot_khn_ID=$Hotel_khn_ID;  //INSERT
$reserv_khn_ID=$Reserv_khn_ID;  //INSERT

$Pistrjspot_khn_id = $jspot_khn_ID;
$Pistrreserv_khn_id = $reserv_khn_ID;


$Syorimsg = '';
$sts=10;
$yymd=$strymd;

       	$reservname    = COV_SINGQSTR2($reservname);
       	$reservprice   = COV_SINGQSTR2($reservprice);
       	$reservsel   = COV_SINGQSTR2($reservsel);
       	$reservmin   = COV_SINGQSTR2($reservmin);
       	$reservendtime   = COV_SINGQSTR2($reservendtime);


	if ($AC == 'AEND') {
	//完了ボタン

        	$Syorimsg = '終了しました。';

	}else if ($AC == 'AINS') {
	//登録ボタン

		//$TOfficename=COV_TAGSTR($Officename);
		//$TOfficenamekana=COV_TAGSTR($Officenamekana);
		//$TPass=COV_TAGSTR($Pass);
		//$TEmail=COV_TAGSTR($Email);
		//$TPass=COV_TAGSTR($Pass);

		if (strlen($reservname) == 0 ) {
			$InputErrMsg1 = "名称がスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}


		$PistrKENSAK = "reserv_khn_id = '$Pistrreserv_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加



			SQL_INS_HTL1020_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '追加しました。';
	        	//$Syorimsg = '追加しました。hid='.$jspot_khn_id.'/'.'/hID='.$jspot_khn_ID.'//cid='.$center_khn_id.'/'.'/cID='.$center_khn_ID.'/CID='.$Center_khn_ID.'/reservsuryo'.$reservsuryo.$reservname;

			$PistrKENSAK = "reservname='$reservname'";
			$PistrKENSAK .= " and sts='10'";
			$PistrORDERBY = "reserv_khn_id desc";
			$PistrLIMIT = "1";
			SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
			//
				$ref = mysql_fetch_array($sth);

			       	$Reserv_khn_ID = $ref['reserv_khn_id'];

				$Pistrreserv_khn_id = $reserv_khn_id;


                                //ID系のみ
                                $reserv_khn_ID=$Reserv_khn_ID;  //INSERT

			}
		}else{
			SQL_UPD_HTL1020_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '更新しました。';
	        	//$Syorimsg = '更新しました。hid='.$jspot_khn_id.'/'.'/hID='.$jspot_khn_ID.'//cid='.$center_khn_id.'/'.'/cID='.$center_khn_ID.'/CID='.$Center_khn_ID;
		}

		//今追加したセンターを取り出します。




	}else if ($AC == 'ADEL') {
	//削除ボタン

/*
		$PistrKENSAK = "reserv_khn_id='$Pistrreserv_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに削除されています。';
		}else{
			SQL_DEL_HTL1020_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '削除しました。';
		}
*/
                $Sts=30;
		$PistrKENSAK = "reserv_khn_id='$Pistrreserv_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでにキャンセルされています。';
		}else{
			$PistrRESERV_KHN_ID = $Pistrreserv_khn_id;
			SQL_UPD_HTL1020_STS($PiobjRDB_Database);
	        	$Syorimsg = 'キャンセルしました。';
		}

	}else if ($AC == 'AOK') {
	//復活ボタン

/*
		$PistrKENSAK = "reserv_khn_id='$Pistrreserv_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに削除されています。';
		}else{
			SQL_DEL_HTL1020_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '削除しました。';
		}
*/


                $Sts=60;
		$PistrKENSAK = "reserv_khn_id='$Pistrreserv_khn_id'";
//		$PistrKENSAK .= " and sts in('10','15','20')";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでにチェックイン完了されています。';
		}else{


			$ref = mysql_fetch_array($sth);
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
			}else{
			//
				$row = mysql_fetch_array($sthtype);
				$Vjspotname=$row['jspotname'] .'[' . $row[jspotarea] . ']';
				$Vjspotadr='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]  ;
				$Vjspottelno='TEL : ' . $row[jspotjtelno] ;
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
				$url          = $PCSSL_10."/m.php?sc=dsp_user_em_entyo&ck=$Vreserv_khn_id&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";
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

				require_once("./phmail/mail_jspotemailchkinok.php");
				mail_jspotemailchkinok($useremail,"hname",$url,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime,$yoyakuymdtime);

			}


			$PistrRESERV_KHN_ID = $Vreserv_khn_id;

	                $Sts=50;
			SQL_UPD_HTL1020_STS($PiobjRDB_Database);
	        	$Syorimsg = 'チェックイン完了しました。';
		}

	}


	$AC='';

       	$reservorder    = '';
       	$reservcmnt   = '';
       	$user_khn_id   = '';
       	$svstime_khn_id   = '';
       	$svstype_khn_id   = '';
       	$jspot_khn_id   = '';
       	$reservlat   = '';
       	$reservlon   = '';
       	$reservacc   = '';
       	$strymd   = '';
       	$strtim   = '';
       	$endymd   = '';
       	$endtim   = '';


	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&yymd=$yymd&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mm.php?SC=dsp_jspotreservlist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mm.php?SC=dsp_jspotreservlist&$key_line"; //初期画面へ戻るとき
	}


	$htmlbody .= "<br>\n";
	#$htmlbody .= "正常に処理は終了しました。\n";
	#$htmlbody .= "画面を読み込んでいます。しばらくお待ちください・・・。\n";
	$htmlbody .= "<font color=#CCCCCC>処理を行なっています。しばらくお待ちください・・・。</font>\n";
	$htmlbody .= "              <br>\n";
	#$htmlbody .= "<a href=\"$PCCGINAME_00?SC=DSP_SYSMAINMENU&$key_line\" ><font size=\"4\" color=\"#000099\">・メニューへ戻る</font></a><br>\n";
	#$htmlbody .= "<br>\n";
	#$htmlbody .= "このページは、ここまま閉じて下さい。<br>\n";
	#$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	#$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	#$htmlbody .= ">\n";

	$htmlbody .= "	<SCRIPT language=JavaScript>\n";
	$htmlbody .= " <!--\n";
	$htmlbody .= "		document.location.href = '$Urlnam';\n";
	$htmlbody .= "	//-->\n";
	$htmlbody .= "	</SCRIPT>\n";



	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";




	echo $htmlbody ;

?>

<?PHP require_once "phdsp/dsp_forml.php";?>

    <!-- Custom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
