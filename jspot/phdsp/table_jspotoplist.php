<?PHP

//echo LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php";

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_HOTELOP_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_HOTELOP_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

//echo "lib";

$htmlbody = '';

	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,jspotop_khn_id desc";
        $PistrKENSAK   = "sts = '10' ";
        $PistrKENSAK  .= " and jspot_khn_id = '$jspot_khn_id' ";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
//echo "lib";
	SQL_CHK_HTL1012_ALLKENSAK($PiobjRDB_Database);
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
		$htmlbody .= "                                            <th>姓</th>\n";
		$htmlbody .= "                                            <th>名</th>\n";
		$htmlbody .= "                                            <th>ログイン</th>\n";
		$htmlbody .= "                                            <th>パスワード</th>\n";
		$htmlbody .= "                                            <th>ステータス</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vjspotop_khn_id = $ref['jspotop_khn_id'];

		       	$Vopnamesei = $ref['opnamesei'];
		       	$Vopnamemei = $ref['opnamemei'];
		       	$Vopnameseikana = $ref['opnameseikana'];
		       	$Vopnamemeikana = $ref['opnamemeikana'];
		       	$Vopjtelno = $ref['opjtelno'];
		       	$Vophtelno = $ref['ophtelno'];
		       	$Vopemail = $ref['opemail'];
		       	$Vopzip = $ref['opzip'];
		       	$Vopadr1 = $ref['opadr1'];
		       	$Vopadr2 = $ref['opadr2'];
		       	$Vopadr3 = $ref['opadr3'];
		       	$Vloginid = $ref['loginid'];
		       	$Vpass = $ref['pass'];

                        $Vjspotop_sts    = $ref['sts'];
                        $Vjspotop_nkyymd = $ref['nkyymd'];
                        $Vjspotop_nkytim = $ref['nkytim'];
                        $Vjspotop_trkymd = $ref['trkymd'];
                        $Vjspotop_trktim = $ref['trktim'];

                        $Vjspotop_nkydatetime = $Vjspotop_nkyymd.$Vjspotop_nkytim;
                        $Vjspotop_trkdatetime = $Vjspotop_trkymd.$Vjspotop_trktim;


			if (strlen($Vjspotop_nkydatetime)>=14){
				$Vjspotop_nkydatetime_y = substr($Vjspotop_nkydatetime,0,4);
				$Vjspotop_nkydatetime_m = substr($Vjspotop_nkydatetime,4,2);
				$Vjspotop_nkydatetime_d = substr($Vjspotop_nkydatetime,6,2);
				$Vjspotop_nkydatetime_hh = substr($Vjspotop_nkydatetime,8,2);
				$Vjspotop_nkydatetime_mm = substr($Vjspotop_nkydatetime,11,2);
				$Vjspotop_nkydatetime_ss = substr($Vjspotop_nkydatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vjspotop_nkydatetime = $Vjspotop_nkydatetime_y."/".$Vjspotop_nkydatetime_m."/".$Vjspotop_nkydatetime_d." ".$Vjspotop_nkydatetime_hh.":".$Vjspotop_nkydatetime_mm;
			}else{
				$Vjspotop_nkydatetime = "0000/00/00 00:00";
			}

			if (strlen($Vjspotop_trkdatetime)>=14){
				$Vjspotop_trkdatetime_y = substr($Vjspotop_trkdatetime,0,4);
				$Vjspotop_trkdatetime_m = substr($Vjspotop_trkdatetime,4,2);
				$Vjspotop_trkdatetime_d = substr($Vjspotop_trkdatetime,6,2);
				$Vjspotop_trkdatetime_hh = substr($Vjspotop_trkdatetime,8,2);
				$Vjspotop_trkdatetime_mm = substr($Vjspotop_trkdatetime,11,2);
				$Vjspotop_trkdatetime_ss = substr($Vjspotop_trkdatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vjspotop_trkdatetime = $Vjspotop_trkdatetime_y."/".$Vjspotop_trkdatetime_m."/".$Vjspotop_trkdatetime_d." ".$Vjspotop_trkdatetime_hh.":".$Vjspotop_trkdatetime_mm;
			}else{
				$Vjspotop_trkdatetime = "0000/00/00 00:00";
			}

			$Topnamesei=COV_TAGSTR($Vopnamesei);
			$Topnamemei=COV_TAGSTR($Vopnamemei);


if(substr($Vloginid,0,2)=="//"){
}else{
			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_jspotopreg','$Vjspotop_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Topnamesei\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Topnamemei\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vloginid\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vpass\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vjspotop_sts\n";
			$htmlbody .= "						</td>\n";
/*
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vjspotop_nkydatetime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vjspotop_trkdatetime\n";
			$htmlbody .= "						</td>\n";
*/

			$htmlbody .= "                                        </tr>\n";
}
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

