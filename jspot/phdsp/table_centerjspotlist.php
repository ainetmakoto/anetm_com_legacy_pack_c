<?PHP

//echo LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php";

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//echo "lib";

$htmlbody = '';

	$PistrORDERBY = " jspot_khn_id desc";
        $PistrKENSAK = "sts = '10' ";
//echo "lib";
	SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
//echo "SQL_CHK_HTL1010_ALLKENSAK";
//echo "intRet=$intRet";
	if ($intRet == 0){
		$htmlbody = "登録データはありません<br>\n";
	}else{

		$htmlbody .= "                            <div class=\"table-responsive\">\n";
		$htmlbody .= "                                <table class=\"table table-striped table-bordered table-hover\" id=\"dataTables-example\">\n";
		$htmlbody .= "                                    <thead>\n";
		$htmlbody .= "                                        <tr>\n";
		$htmlbody .= "                                            <th></th>\n";
		$htmlbody .= "                                            <th>ホテル画像</th>\n";
		$htmlbody .= "                                            <th>ホテル名</th>\n";
		$htmlbody .= "                                            <th>住所</th>\n";
		//$htmlbody .= "                                            <th>本予<br>本設室</th>\n";
		//$htmlbody .= "                                            <th>明予<br>明設室</th>\n";
		//$htmlbody .= "                                            <th>２予<br>２設室</th>\n";
		//$htmlbody .= "                                            <th>昨実</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id = $ref['jspot_khn_id'];
		       	$Vjspotname = $ref['jspotname'];
		       	$Vjspotnamekana = $ref['jspotnamekana'];
		       	$Vjspotjtelno = $ref['jspotjtelno'];
		       	$Vjspothtelno = $ref['jspothtelno'];
		       	$Vjspotemail = $ref['jspotemail'];
		       	$Vjspotzip = $ref['jspotzip'];
		       	$Vjspotadr1 = $ref['jspotadr1'];
		       	$Vjspotadr2 = $ref['jspotadr2'];
		       	$Vjspotadr3 = $ref['jspotadr3'];
		       	$Vjspotgrp = $ref['jspotgrp'];
		       	$Vjspotarea = $ref['jspotarea'];
		       	$Vjspotpict = $ref['jspotpict'];
		       	$Vjspotcmnt = $ref['jspotcmnt'];
		       	$Vjspotlat = $ref['jspotlat'];
		       	$Vjspotlon = $ref['jspotlon'];

			//デフォルトID
			$VLoginID = "//".$Vjspot_khn_id;
			$VPass = "//".$Vjspot_khn_id;

			$Tjspotname=COV_TAGSTR($Vjspotname);
			$Tjspotnamekana=COV_TAGSTR($Vjspotnamekana);
			$Tjspotjtelno=COV_TAGSTR($Vjspotjtelno);
			$Tjspothtelno=COV_TAGSTR($Vjspothtelno);

			$VAdr = "〒".$Vjspotzip." "." ".$Vjspotadr1." ".$Vjspotadr2." ".$Vjspotadr3;
			$TAdr=COV_TAGSTR($VAdr);

			$VAdrzip = "〒".$Vjspotzip;
			$TAdrzip=COV_TAGSTR($VAdrzip);
			$VAdradr1 = $Vjspotadr1;
			$TAdradr1=COV_TAGSTR($VAdradr1);
			$VAdradr2 = $Vjspotadr2;
			$TAdradr2=COV_TAGSTR($VAdradr2);
			$VAdradr3 =$Vjspotadr3;
			$TAdradr3=COV_TAGSTR($VAdradr3);

                        $VKyoRiyosu = 0;
                        $VKyoAkisu  = 0;
                        $VAsuRiyosu = 0;
                        $VAsuAkisu  = 0;
                        $VNigRiyosu = 0;
                        $VNigAkisu  = 0;
                        $VSakuJisu  = 0;

			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-primary btn-sm\" onClick=doIt('dsp_centerjspotreg','$Vjspot_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "						   <br><br>\n";
/*
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-sm\" onClick=doIt('dsp_centerjspotsvstimelist','$Vjspot_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>サービス</button>\n";
			$htmlbody .= "						   <br><br>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-info btn-sm\" onClick=doIt('dsp_centerjspotsvstypelist','$Vjspot_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>室タイプ</button>\n";
*/
			$htmlbody .= "                                <button type=\"button\" class=\"btn btn-primary\" onClick=doItLogin('mmLogin.php','dsp_helptop','$VLoginID','$VPass') >ログイン</button>\n";
			$htmlbody .= "						   <br><br>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-info btn-sm\" onClick=doIt('dsp_jspotoplist','$Vjspot_khn_id') ><i class=\"fa fa-pencil-square-o fa-lg\"></i>オペレータ</button>\n";

			$htmlbody .= "						</td>\n";
			//$htmlbody .= "                                            <td><div id=\"h_pict\"><img src=\"img/jspot_img/" . $Vjspotpict . "\" width=\"200\" alt=\"\"/></div>\n";
			$htmlbody .= "                                            <td><div id=\"h_pict\"><img src=\"upimg/0000000001/".$Vjspot_khn_id ."/" . $Vjspotpict . "\" width=\"200\" alt=\"\"/></div>\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td>$Tjspotname\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                            <td class=\"center\">\n";
			//$htmlbody .= "						$TAdr\n";
			$htmlbody .= "						エリア：$Vjspotarea <br>\n";
			$htmlbody .= "						$TAdrzip<br>$TAdradr1<br>$TAdradr2<br>$TAdradr3<br>\n";
			$htmlbody .= "						</td>\n";
			//$htmlbody .= "                                            <td class=\"center\">\n";
			//$htmlbody .= "						$VKyoRiyosu / $VKyoAkisu\n";
			//$htmlbody .= "						</td>\n";
			//$htmlbody .= "                                            <td class=\"center\">\n";
			//$htmlbody .= "						$VAsuRiyosu / $VAsuAkisu\n";
			//$htmlbody .= "						</td>\n";
			//$htmlbody .= "                                            <td class=\"center\">\n";
			//$htmlbody .= "						$VNigRiyosu / $VNigAkisu\n";
			//$htmlbody .= "						</td>\n";
			//$htmlbody .= "                                            <td class=\"center\">\n";
			//$htmlbody .= "						$VSakuJisu\n";
			//$htmlbody .= "						</td>\n";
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

/*
$htmlbody = "<br>\n";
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

