<?PHP

//echo LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php";
require_once("./phdsp/func_string.php"); //ストリング関数

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//echo "lib";

$htmlbody = '';

	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,reserv_khn_id desc";
//        $PistrKENSAK   = "sts = '10' ";
//        $PistrKENSAK  .= " and jspot_khn_id = '$jspot_khn_id' ";
        $PistrKENSAK   = "jspot_khn_id = '$jspot_khn_id' ";

	if (strlen($yymd) == 8){
                $PistrKENSAK  .= " and strymd = '$yymd' ";
        }

        $PistrKENSAK   .= " and user_khn_id <> '0000000000' ";

//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
//echo "lib";
	SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
//echo "SQL_CHK_HTL1010_ALLKENSAK";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
	if ($intRet == 0){
		$htmlbody = "登録データはありません<br>\n";
	}else{

		$htmlbody .= "                            <div class=\"table-responsive\">\n";
		$htmlbody .= "                                <table class=\"table table-striped table-bordered table-hover\" id=\"dataTables-example\">\n";
		$htmlbody .= "                                    <thead>\n";
		$htmlbody .= "                                        <tr>\n";
		$htmlbody .= "                                            <th></th>\n";
		$htmlbody .= "                                            <th>ホテル予約名</th>\n";
		$htmlbody .= "                                            <th>タイプ</th>\n";
		$htmlbody .= "                                            <th>サービス</th>\n";
		$htmlbody .= "                                            <th>チェックイン</th>\n";
//		$htmlbody .= "                                            <th>チェックアウト</th>\n";
		$htmlbody .= "                                            <th>ステータス</th>\n";
		$htmlbody .= "                                            <th>追加日時</th>\n";
		$htmlbody .= "                                            <th>更新日時</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vreserv_khn_id = $ref['reserv_khn_id'];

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

			$Vreservstsname=get_1020sts($Vreserv_sts);

			$Treservorder=COV_TAGSTR($Vreservorder);
			$Treservstsname=COV_TAGSTR($Vreservstsname);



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
			}else{
			//
		             $row = mysql_fetch_array($sthtime);
		             $Vsvstimename  = $row['svstimename'] ;
		             $Vsvstimekbn   = $row['svstimekbn'] ;
		             $Vsvstimeprice = $row['svstimeprice'] ;
		             $Vsvsdtl       = $row['svsdtl'] ;
		             $Vchkintime    = $row['chkintime'] ;
		        }



			$PistrORDERBY  = "";
			$PistrKENSAK = "sts = '10' ";
			$PistrKENSAK .= "and user_khn_id = '".$Vuser_khn_id."'";
			SQL_CHK_HTL1050_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 0){
			//
				$username  = "該当なし";
				$emailsts  = "0" ;
				$email  = "" ;

			}else{
			//
				$row = mysql_fetch_array($sth);
				$username  = "お客様";
				$userid  = $row['user_khn_id'] ;
				$emailsts  = $row['emailsts'] ;
				$email  = $row['useremail'] ;

				if ($emailsts == 10){
					$username  = "($email)確認済み";
				}else{
					if (strlen(trim($email))==0){
						$email='※アドレス未設定';
					}
					$username  = "($email):未確認";

				}

			}

			$Tusername=COV_TAGSTR($username);
			$Tsvstypename=COV_TAGSTR($Vsvstypename);
			$Tsvsdtl=COV_TAGSTR($Vsvsdtl);
			$Tsvstimename=COV_TAGSTR($Vsvstimename);


			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			//$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_jspotreservreg','$Vreserv_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_jspotreservchkin','$Vreserv_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>チェックイン</button>\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Treservorder <br>$Tusername\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                            <td>$Tsvstypename\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Tsvstimename\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vreserv_strdatetime<font color=#ff0000>$Vreserv_strdatetimeyoku</font>\n";
			$htmlbody .= "						</td>\n";


//			$htmlbody .= "                                            <td class=\"center\">\n";
//			$htmlbody .= "					        $Vreserv_enddatetime\n";
//			$htmlbody .= "						</td>\n";


			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vreserv_sts:$Treservstsname\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vreserv_nkydatetime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vreserv_trkdatetime\n";
			$htmlbody .= "						</td>\n";


			$htmlbody .= "                                        </tr>\n";
			$htmlbody .= "\n";
			$htmlbody .= "\n";
			$htmlbody .= "\n";


		}

		$htmlbody .= "                                    </tbody>\n";
		$htmlbody .= "                                </table>\n";
		$htmlbody .= "\n";
		$htmlbody .= "                        </div>\n";

	}

echo $htmlbody;


$htmlbody = "<br>\n";
/*
$htmlbody .= "本予・・・・本日の予約数<br>\n";
$htmlbody .= "本設室・・・本日の全室数（空き室＋予約数）<br>\n";
$htmlbody .= "明予・・・・明日の予約数<br>\n";
$htmlbody .= "明設室・・・明日の全室数全室数（空き室＋予約数）<br>\n";
$htmlbody .= "２予・・・・２ヶ月の予約数<br>\n";
$htmlbody .= "２設室・・・２ヶ月の全室数（空き室＋予約数）<br>\n";
$htmlbody .= "<br>\n";
$htmlbody .= "昨実・・・・昨日の予約数<br>\n";

echo $htmlbody;
*/

?>

