<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once("phdsp/func_string.php"); //ストリング関数

	//$jspot_khn_id = '';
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


	if (strlen($AC) == 10){
		$reserv_khn_id=$AC;

		$PistrKENSAK = "reserv_khn_id='$reserv_khn_id'";
		//$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
       			//$jspot_khn_id = $ref['jspot_khn_id'];
		       	$reservorder = $ref['reservorder'];
		       	$reservcmnt = $ref['reservcmnt'];
		       	$user_khn_id = $ref['user_khn_id'];
		       	$svstime_khn_id = $ref['svstime_khn_id'];
		       	$svstype_khn_id = $ref['svstype_khn_id'];
		       	$jspot_khn_id = $ref['jspot_khn_id'];
		       	$reservlat = $ref['reservlat'];
		       	$reservlon = $ref['reservlon'];
		       	$reservacc = $ref['reservacc'];
		       	$strymd = $ref['strymd'];
		       	$strtim = $ref['strtim'];
		       	$endymd = $ref['endymd'];
		       	$endtim = $ref['endtim'];





		       	$Vjspot_khn_id = $ref['jspot_khn_id'];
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
				//$url          = $PCSSL_10."/m.php?sc=dsp_user_em_entyo&ck=$userid&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";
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

				//require_once("./phmail/mail_jspotemailstsautocan.php");
				//mail_jspotemailstsautocan($useremail,"hname",$url,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime,$yoyakuymdtime);

			}


		}
	}




?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテル（ホテル予約）のチェックイン完了登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

                                      <div class="form-group">
                                            <label>こちらは、「ホテル」（ホテル予約）チェックイン完了登録画面になります。</label>
<!--
                                            <p class="form-control-static">下記のフォームをご確認の上、「チェックイン」ボタンを押してください。</p>
-->
                                        </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            ホテル（ホテル予約） チェックイン完了登録画面
                        </div>
                        <div class="panel-body">
                            <div class="row">


                       <form role="form" action="mm.php" method=POST name=Form>
                       <input type="hidden" name=AC value="" >
                       <input type="hidden" name=SC value="dsp_jspotreservlist" >

                       <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" name=HOTEL_KHN_ID value="<?PHP echo $jspot_khn_id ?>" >
                       <input type="hidden" name=RESERV_KHN_ID value="<?PHP echo $reserv_khn_id ?>" >

                                <div class="col-lg-6">


                                        <div class="form-group">
                                            <label>ホテル予約名ID</label>
                                            <input class="form-control" placeholder="" name="reservorder"  value="<?PHP echo $reservorder ?>">
                                        </div>

					<div class="form-group">
						<label>	メッセージ</label>
						<input class="form-control" placeholder="" name="reservcmnt"  value="<?PHP echo $reservcmnt ?>">
					</div>

					<div class="form-group">
						<label>	チェックイン　日付</label>
						<input class="form-control" placeholder="0" name="strymd"  value="<?PHP echo $strymd ?>">
					</div>

					<div class="form-group">
						<label>	チェックイン　時刻</label>
						<input class="form-control" placeholder="30" name="strtim"  value="<?PHP echo $strtimem ?>">
					</div>

					<div class="form-group">
						<label>	プラン</label>
						<input class="form-control" placeholder="30" name="strtim"  value="<?PHP echo $svstimename ?>">
					</div>

					<div class="form-group">
						<label>	タイプ</label>
						<input class="form-control" placeholder="30" name="strtim"  value="<?PHP echo $svstypename ?>">
					</div>

					<div class="form-group">
						<label>	メールアドレス</label>
						<input class="form-control" placeholder="30" name="strtim"  value="<?PHP echo $useremail ?>">
					</div>

                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_jspotreservchkinok','AOK')>チェックイン</button>

                                </div>


                       </form>


                            </div>
                            <!-- /.row (nested) -->
                        </div>
                        <!-- /.panel-body -->
                    </div>
                    <!-- /.panel -->
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->
        </div>
        <!-- /#page-wrapper -->

<?PHP require_once "phdsp/dsp_forml.php";?>

    <!-- Custom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
