<?PHP

//echo LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php";

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//echo "lib";

$htmlbody = '';

	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,svstype_khn_id desc";
        $PistrKENSAK   = "sts = '10' ";
        $PistrKENSAK  .= " and jspot_khn_id = '$jspot_khn_id' ";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
//echo "lib";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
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
		$htmlbody .= "                                            <th>タイプ名</th>\n";
		$htmlbody .= "                                            <th>数量</th>\n";
		$htmlbody .= "                                            <th>ステータス</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vsvstype_khn_id = $ref['svstype_khn_id'];

                        $Vsvstypesuryo   = $ref['svstypesuryo'];
                        $Vsvstypename    = $ref['svstypename'];

                        $Vsvstype_sts    = $ref['sts'];
                        $Vsvstype_nkyymd = $ref['nkyymd'];
                        $Vsvstype_nkytim = $ref['nkytim'];
                        $Vsvstype_trkymd = $ref['trkymd'];
                        $Vsvstype_trktim = $ref['trktim'];

                        $Vsvstype_nkydatetime = $Vsvstype_nkyymd.$Vsvstype_nkytim;
                        $Vsvstype_trkdatetime = $Vsvstype_trkymd.$Vsvstype_trktim;


			if (strlen($Vsvstype_nkydatetime)>=14){
				$Vsvstype_nkydatetime_y = substr($Vsvstype_nkydatetime,0,4);
				$Vsvstype_nkydatetime_m = substr($Vsvstype_nkydatetime,4,2);
				$Vsvstype_nkydatetime_d = substr($Vsvstype_nkydatetime,6,2);
				$Vsvstype_nkydatetime_hh = substr($Vsvstype_nkydatetime,8,2);
				$Vsvstype_nkydatetime_mm = substr($Vsvstype_nkydatetime,11,2);
				$Vsvstype_nkydatetime_ss = substr($Vsvstype_nkydatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vsvstype_nkydatetime = $Vsvstype_nkydatetime_y."/".$Vsvstype_nkydatetime_m."/".$Vsvstype_nkydatetime_d." ".$Vsvstype_nkydatetime_hh.":".$Vsvstype_nkydatetime_mm;
			}else{
				$Vsvstype_nkydatetime = "0000/00/00 00:00";
			}

			if (strlen($Vsvstype_trkdatetime)>=14){
				$Vsvstype_trkdatetime_y = substr($Vsvstype_trkdatetime,0,4);
				$Vsvstype_trkdatetime_m = substr($Vsvstype_trkdatetime,4,2);
				$Vsvstype_trkdatetime_d = substr($Vsvstype_trkdatetime,6,2);
				$Vsvstype_trkdatetime_hh = substr($Vsvstype_trkdatetime,8,2);
				$Vsvstype_trkdatetime_mm = substr($Vsvstype_trkdatetime,11,2);
				$Vsvstype_trkdatetime_ss = substr($Vsvstype_trkdatetime,14,2);
				//$VJSymdtime_full = $VJSymdtime_y."/".$VJSymdtime_m."/".$VJSymdtime_d." ".$VJSymdtime_hh.":".$VJSymdtime_mm.":".$VJSymdtime_ss;
				$Vsvstype_trkdatetime = $Vsvstype_trkdatetime_y."/".$Vsvstype_trkdatetime_m."/".$Vsvstype_trkdatetime_d." ".$Vsvstype_trkdatetime_hh.":".$Vsvstype_trkdatetime_mm;
			}else{
				$Vsvstype_trkdatetime = "0000/00/00 00:00";
			}

			$Tsvstypename=COV_TAGSTR($Vsvstypename);


			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_jspotsvstypereg','$Vsvstype_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Tsvstypename\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vsvstypesuryo\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vsvstype_sts\n";
			$htmlbody .= "						</td>\n";
/*
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vsvstype_nkydatetime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vsvstype_trkdatetime\n";
			$htmlbody .= "						</td>\n";
*/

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

