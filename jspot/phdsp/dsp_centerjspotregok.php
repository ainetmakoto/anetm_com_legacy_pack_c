<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";


//ID系のみ
$center_khn_ID=$Center_khn_ID;  //INSERT
$jspot_khn_ID=$Hotel_khn_ID;  //INSERT

$Pistrjspot_khn_id = $Hotel_khn_ID;


$Syorimsg = '';
$sts=10;


       	$jspotname    = COV_SINGQSTR2(trim($jspotname));
       	$jspotnamekana = COV_SINGQSTR2(trim($jspotnamekana));
       	$jspotjtelno  = COV_SINGQSTR2(trim($jspotjtelno));
       	$jspothtelno  = COV_SINGQSTR2(trim($jspothtelno));
       	$jspotemail   = COV_SINGQSTR2(trim($jspotemail));
       	$jspotzip     = COV_SINGQSTR2(trim($jspotzip));
       	$jspotadr1    = COV_SINGQSTR2(trim($jspotadr1));
       	$jspotadr2    = COV_SINGQSTR2(trim($jspotadr2));
       	$jspotadr3    = COV_SINGQSTR2(trim($jspotadr3));
       	$jspotgrp     = COV_SINGQSTR2(trim($jspotgrp));
       	$jspotarea    = COV_SINGQSTR2(trim($jspotarea));
       	$jspotpict    = COV_SINGQSTR2(trim($jspotpict));
       	$jspotcmnt    = COV_SINGQSTR2(trim($jspotcmnt));
       	$jspotlat     = COV_SINGQSTR2(trim($jspotlat));
       	$jspotlon     = COV_SINGQSTR2(trim($jspotlon));
       	$jspotimg01   = COV_SINGQSTR2(trim($jspotimg01));
       	$jspotimg02   = COV_SINGQSTR2(trim($jspotimg02));
       	$jspotimg03   = COV_SINGQSTR2(trim($jspotimg03));
       	$jspotimg04   = COV_SINGQSTR2(trim($jspotimg04));
       	$jspotimg05   = COV_SINGQSTR2(trim($jspotimg05));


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

		if (strlen($jspotname) == 0 ) {
			$InputErrMsg1 = "名称がスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}




		$PistrKENSAK = "jspot_khn_id = '$Pistrjspot_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
			SQL_INS_HTL1010_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '追加しました。';

			$PistrKENSAK = "jspotname='$jspotname'";
			$PistrKENSAK .= " and sts='10'";
			$PistrORDERBY = "jspot_khn_id desc";
			$PistrLIMIT = "1";
			SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
			//
				$ref = mysql_fetch_array($sth);

                                $Hotel_khn_ID = $ref['jspot_khn_id'];

				$Pistrjspot_khn_id = $Hotel_khn_ID;

                                //ID系のみ
                                $jspot_khn_ID=$Hotel_khn_ID;  //INSERT


			}
		}else{
			SQL_UPD_HTL1010_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '更新しました。';
	        	//$Syorimsg = '更新しました。hid='.$jspot_khn_id.'/'.'/hID='.$jspot_khn_ID.'//cid='.$center_khn_id.'/'.'/cID='.$center_khn_ID.'/CID='.$Center_khn_ID;
		}









		$sd = $jspot_khn_ID;  //新規登録時にまだ採番されていないので、ここでしか設定できない 20180219


		$maindir = $md;
		$subdir = $sd;



		if (file_exists("upimg/$maindir")){
		}else{
			mkdir("upimg/$maindir", 0777);
		}
		if (file_exists("upimg/$maindir/$subdir")){
		}else{
			mkdir("upimg/$maindir/$subdir", 0777);
		}


		//画像がアップロードされている場合は、テンポラリーディレクトリよりコピーします
		if ( $upload_f_jspotpict == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotpict;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotpict;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}
		if ( $upload_f_jspotimg01 == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotimg01;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotimg01;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}
		if ( $upload_f_jspotimg02 == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotimg02;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotimg02;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}
		if ( $upload_f_jspotimg03 == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotimg03;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotimg03;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}
		if ( $upload_f_jspotimg04 == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotimg04;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotimg04;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}
		if ( $upload_f_jspotimg05 == '1'){
			$copyfmoto = "uptmp/$maindir/$subdir"."/".$jspotimg05;
			$copyfsaki = "upimg/$maindir/$subdir"."/".$jspotimg05;
			// varディレクトリにコピーする
			if (copy($copyfmoto, $copyfsaki)) {
			//echo 'コピーしました。';
				chmod($copyfsaki, 0777);
			} else {
			//echo 'コピーできません！';

			}
		}

		//今追加したセンターを取り出します。


		//$LoginID = "/".(substr($Office_khn_ID,0,10)).$sec; // /で始まるIDは、一般では指定できない。管理者の予約語にする 語尾にマジックナンバーを追加しておく
		//$Pass = "/".(substr($Office_khn_ID,0,10)).$sec; // /で始まるIDは、一般では指定できない。管理者の予約語にする 語尾にマジックナンバーを追加しておく
		$loginID = "//".(substr($Hotel_khn_ID,0,10)); // /で始まるIDは、一般では指定できない。管理者の予約語にする 
		$pass = "//".(substr($Hotel_khn_ID,0,10)); // /で始まるIDは、一般では指定できない。管理者の予約語にする 
		//オペレーターも自動的に登録する
		$PistrKENSAK = "jspot_khn_id='$Pistrjspot_khn_id'";
		//$PistrKENSAK .= " and OFFICEOP_KHN_ID='$PistrOFFICEOP_KHN_ID'";
		$PistrKENSAK .= " and loginid='$loginID'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1012_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
			$opnamesei = $jspotname;
			$opnamemei = "代表";
			$opnameseikana = $jspotnamekana;
			$opnamemeikana = "ダイヒョウ";
			//$center_khn_id=$Office_khn_ID;
			SQL_INS_HTL1012_UNIQKEY($PiobjRDB_Database);
		}else{
			//SQL_UPD_SPS2011_UNIQKEY($PiobjRDB_Database);
		}






	}else if ($AC == 'ADEL') {
	//削除ボタン

		$PistrKENSAK = "jspot_khn_id='$Pistrjspot_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに削除されています。';
		}else{
			SQL_DEL_HTL1010_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '削除しました。';
		}

		//オペレーターも自動的に削除する
		$PistrKENSAK = "jspot_khn_id='$Pistrjspot_khn_id'";
		//$PistrKENSAK .= " and OFFICEOP_KHN_ID='$PistrOFFICEOP_KHN_ID'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1012_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			SQL_DEL_HTL1012_UNIQKEY($PiobjRDB_Database);
		}

	}


	$AC='';

       	$jspotname    = '';
       	$jspotnamekana = '';
       	$jspotjtelno  = '';
       	$jspothtelno  = '';
       	$jspotemail   = '';
       	$jspotzip     = '';
       	$jspotadr1    = '';
       	$jspotadr2    = '';
       	$jspotadr3    = '';
       	$jspotgrp     = '';
       	$jspotarea    = '';
       	$jspotpict    = '';
       	$jspotcmnt    = '';
       	$jspotlat     = '';
       	$jspotlon     = '';
       	$jspotimg01 = '';
       	$jspotimg02 = '';
       	$jspotimg03 = '';
       	$jspotimg04 = '';
       	$jspotimg05 = '';


	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mmCenter.php?SC=dsp_centerjspotlist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mmCenter.php?SC=dsp_centerjspotlist&$key_line"; //初期画面へ戻るとき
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
