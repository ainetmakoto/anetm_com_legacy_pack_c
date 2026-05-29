<?PHP
require_once("./phdsp/func_string.php"); //ストリング関数

//require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2010.php");
//require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2011.php");

//require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2012.php"); //センターヘルパー


$htmlbody = '';

/*
	$PistrKENSAK = "CENTER_KHN_ID='$Center_khn_ID'";
	$PistrKENSAK .= " and STS='10'";
	$PistrORDERBY = " CENTER_HLP_ID desc";
	SQL_CHK_SPS2012_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
		$htmlbody = "登録データはありません<br>\n";
	}else{

		$htmlbody .= "                            <div class=\"table-responsive\">\n";
		$htmlbody .= "                                <table class=\"table table-striped table-bordered table-hover\" id=\"dataTables-example\">\n";
		$htmlbody .= "                                    <thead>\n";
		$htmlbody .= "                                        <tr>\n";
		$htmlbody .= "                                            <th></th>\n";
		$htmlbody .= "                                            <th>お客様氏名</th>\n";

//		$htmlbody .= "                                            <th>住所</th>\n";
//		$htmlbody .= "                                            <th>連絡先</th>\n";
		$htmlbody .= "                                            <th>予定日時</th>\n";
		$htmlbody .= "                                            <th>ギャ残日数</th>\n";
		$htmlbody .= "                                            <th>投開き数</th>\n";
		$htmlbody .= "                                            <th>投全送完数</th>\n";
		$htmlbody .= "                                            <th>投Ｗ送完数</th>\n";
		$htmlbody .= "                                            <th>投Ｍ送完数</th>\n";
		$htmlbody .= "                                            <th>ギャ覧数</th>\n";
		$htmlbody .= "                                            <th>状態</th>\n";
		$htmlbody .= "                                        </tr>\n";
		$htmlbody .= "                                    </thead>\n";
		$htmlbody .= "                                    <tbody>\n";


		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$VCenter_hlp_ID = $ref['CENTER_HLP_ID'];
		       	$VHelpnamesei = $ref['HELPNAMESEI'];
		       	$VHelpnamemei = $ref['HELPNAMEMEI'];
		       	$VHelpnameseikana = $ref['HELPNAMESEIKANA'];
		       	$VHelpnamemeikana = $ref['HELPNAMEMEIKANA'];
		       	//$Helpop_khn_ID = $ref['HELPOP_KHN_ID'];
		       	$VHelp_khn_ID = $ref['HELP_KHN_ID'];
		       	$VHelpjtelno = $ref['HELPJTELNO'];
		       	$VHelphtelno = $ref['HELPHTELNO'];
		       	$VHelpzip = $ref['HELPZIP'];
		       	$VHelpadr1 = $ref['HELPADR1'];
		       	$VHelpadr2 = $ref['HELPADR2'];
		       	$VHelpadr3 = $ref['HELPADR3'];
		       	$VHelpemail = $ref['HELPEMAIL'];
		       	$VHelpsumzenh = $ref['HELPSUMZENH']; //前月工数
		       	$VHelpsumnowh = $ref['HELPSUMNOWH']; //当月工数

		       	$VSymd = $ref['SYMD'];
		       	$VStime = $ref['STIME'];
		       	$VEymd = $ref['EYMD'];
		       	$VEtime = $ref['ETIME'];

		       	$VOsts = $ref['OSTS'];

		       	$VFnocnt = $ref['FNOCNT'];
		       	$VFnoymd = $ref['FNOYMD'];
		       	$VFnotim = $ref['FNOTIM'];

		       	$VFncnt = $ref['FNCNT'];
		       	$VFnymd = $ref['FNYMD'];
		       	$VFntim = $ref['FNTIM'];

		       	$VFnwcnt = $ref['FNWCNT'];
		       	$VFnwymd = $ref['FNWYMD'];
		       	$VFnwtim = $ref['FNWTIM'];

		       	$VFnmcnt = $ref['FNMCNT'];
		       	$VFnmymd = $ref['FNMYMD'];
		       	$VFnmtim = $ref['FNMTIM'];

		       	$VGycnt = $ref['GYCNT'];
		       	$VGyymd = $ref['GYYMD'];
		       	$VGytim = $ref['GYTIM'];

		       	$VOpenzanday = $ref['OPENZANDAY'];


			$Kikannymdtime = $VSymd." ".$VStime."～".$VEtime;

			//デフォルトID
			$VLoginID = "//".$VHelp_khn_ID;
			$VPass = "//".$VHelp_khn_ID;


			$THelpnamesei=COV_TAGSTR($VHelpnamesei);
			$THelpnamemei=COV_TAGSTR($VHelpnamemei);
			$THelpname=COV_TAGSTR($VHelpnamesei." ".$VHelpnamemei);
			$THelpnameseikana=COV_TAGSTR($VHelpnameseikana);
			$THelpnamemeikana=COV_TAGSTR($VHelpnamemeikana);
			$THelpnamekana=COV_TAGSTR($VHelpnameseikana." ".$VHelpnamemeikana);

			$THelpjtelno=COV_TAGSTR($VHelpjtelno);
			$THelphtelno=COV_TAGSTR($VHelphtelno);

			$VAdr = "〒".$VHelpzip." ".$VHelpadr1.$VHelpadr2.$VHelpadr3;
			$THelpadr=COV_TAGSTR($VAdr);


			$Stsname2011=get_2011sts($VOsts);

			$htmlbody .= "                                        <tr class=\"odd gradeX\">\n";
			$htmlbody .= "                                          <td>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-success btn-xs\" onClick=doIt('dsp_centerhelpreg','$VCenter_hlp_ID') style=\"width:82px;margin-bottom:3px;\" ><i class=\"fa fa-pencil-square-o fa-lg\"></i>情報変更</button>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-primary btn-xs\" onClick=doItTarget('dsp_centerhelpimg','$VCenter_hlp_ID') style=\"width:82px;\" ><i class=\"fa fa-check-square fa-lg\"></i>画像ダウンロード</button>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-info btn-xs\" center_hlp_id=\"$VCenter_hlp_ID\" id=\"btn_qr\" style=\"width:82px;\" ><i class=\"fa fa-qrcode fa-lg\"></i>ＱＲコード</button>\n";
			$htmlbody .= "                                            <button type=\"button\" class=\"btn btn-primary btn-xs\" onClick=doItTarget('dsp_centerhelpsts','$VCenter_hlp_ID') style=\"width:82px;\" ><i class=\"fa fa-check-square fa-lg\"></i>状態変更</button>\n";
			$htmlbody .= "						</td>\n";
//			$htmlbody .= "                                          <td>$THelpname ($THelpnamekana)\n";
//			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                          <td>$THelpname \n";
			$htmlbody .= "						</td>\n";


			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$Kikannymdtime\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                          <td class=\"center\">\n";
			if ($VOsts==="60" || $VOsts==="50" || $VOsts==="51"){
				$htmlbody .= "						$VOpenzanday 日\n";
			}else{
				$htmlbody .= "						\n";
			}
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$VFnocnt\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$VFncnt\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$VFnwcnt\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$VFnmcnt\n";
			$htmlbody .= "						</td>\n";

			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$VGycnt\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                          <td class=\"center\">\n";
			$htmlbody .= "						$Stsname2011\n";
			$htmlbody .= "						</td>\n";
			$htmlbody .= "                                        </tr>\n";



		}

		$htmlbody .= "                                    </tbody>\n";
		$htmlbody .= "                                </table>\n";
		$htmlbody .= "\n";
		$htmlbody .= "                        </div>\n";

	}

echo $htmlbody;

$htmlbody = "<br>\n";
$htmlbody .= "ギャ残日数・・・ギャラリーを閲覧できる残日数（初期値３０日で毎日減算。０日到達で、利用完了となる）<br>\n";
$htmlbody .= "<br>\n";
$htmlbody .= "<br>\n";
$htmlbody .= "投開き数・・・フォト投げの写真投稿画面を表示した回数<br>\n";
$htmlbody .= "投全送完数・・・フォト投げの写真を投稿した合計数<br>\n";
$htmlbody .= "投Ｗ送完数・・・スマフォ含むＷｅｂ画面からフォト投げの写真を投稿した数<br>\n";
$htmlbody .= "投Ｍ送完数・・・メールに添付してフォト投げの写真を投稿した数<br>\n";
$htmlbody .= "ギャ覧数・・・ギャラリーの画面を表示した回数<br>\n";

echo $htmlbody;
*/

?>
