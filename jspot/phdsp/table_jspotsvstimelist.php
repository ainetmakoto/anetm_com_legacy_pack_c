<?PHP

//echo LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php";
require_once("./phdsp/func_string.php"); //ストリング関数

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//echo "lib";

$htmlbody = '';

	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,svstime_khn_id desc";
        $PistrKENSAK   = "sts = '10' ";
        $PistrKENSAK  .= " and jspot_khn_id = '$jspot_khn_id' ";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
//echo "lib";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK  = "";
	$PistrORDERBY  = "";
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
		$htmlbody .= "                                            <th>ホテルサービス名</th>\n";
		$htmlbody .= "                                            <th>プラン区分</th>\n";
		$htmlbody .= "                                            <th>料金</th>\n";
		$htmlbody .= "                                            <th>部屋タイプ</th>\n";
		$htmlbody .= "                                            <th>ホテルサービス簡易説明</th>\n";
		$htmlbody .= "                                            <th>チェックイン（最短）時刻</th>\n";
		$htmlbody .= "                                            <th>チェックイン（最長）時刻</th>\n";
		$htmlbody .= "                                            <th>ステータス</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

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

			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_jspotsvstimereg','$Vsvstime_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Tsvstimename\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Tsvstimekbnname\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vsvstimeprice\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Tsvstypename\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Tsvsdtl\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vchkintime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vchkouttime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "						$Vsvstime_sts\n";
			$htmlbody .= "						</td>\n";
/*
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vsvstime_nkydatetime\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			$htmlbody .= "					        $Vsvstime_trkdatetime\n";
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

