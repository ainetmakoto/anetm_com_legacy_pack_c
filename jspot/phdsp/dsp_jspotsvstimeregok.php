<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";

//ID系のみ
$center_khn_ID=$Center_khn_ID;  //INSERT
$jspot_khn_ID=$Hotel_khn_ID;  //INSERT
$svstime_khn_ID=$Svstime_khn_ID;  //INSERT

$Pistrjspot_khn_id = $jspot_khn_ID;
$Pistrsvstime_khn_id = $svstime_khn_ID;


$Syorimsg = '';
$sts=10;


       	$svstimename    = COV_SINGQSTR2($svstimename);
       	$svstimeprice   = COV_SINGQSTR2($svstimeprice);
       	$svstimekbn     = COV_SINGQSTR2($svstimekbn);
       	$svstype_khn_id = COV_SINGQSTR2($svstype_khn_id);
       	$svsdtl         = COV_SINGQSTR2($svsdtl);
       	$chkintime      = COV_SINGQSTR2($chkintime);
       	$chkouttime     = COV_SINGQSTR2($chkouttime);
       	$modesel        = COV_SINGQSTR2($modesel);
       	$prnwsun        = COV_SINGQSTR2($prnwsun);
       	$prnwmon        = COV_SINGQSTR2($prnwmon);
       	$prnwtue        = COV_SINGQSTR2($prnwtue);
       	$prnwwed        = COV_SINGQSTR2($prnwwed);
       	$prnwthu        = COV_SINGQSTR2($prnwthu);
       	$prnwfri        = COV_SINGQSTR2($prnwfri);
       	$prnwsat        = COV_SINGQSTR2($prnwsat);
       	//$prnstrymd      = COV_SINGQSTR2($prnstrymd);
       	//$prnendymd      = COV_SINGQSTR2($prnendymd);
       	$modesuryo      = COV_SINGQSTR2($modesuryo);
       	$svstimesuryo   = COV_SINGQSTR2($svstimesuryo);

	if (strlen($prnstrymd)>10){
		$prnstrymd = substr($prnstrymd,0,4).substr($prnstrymd,5,2).substr($prnstrymd,8,2);
	}else{
		$prnstrymd = "00000000";
	}
	if (strlen($prnendymd)>10){
		$prnendymd = substr($prnendymd,0,4).substr($prnendymd,5,2).substr($prnendymd,8,2);
	}else{
		$prnendymd = "00000000";
	}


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

		if (strlen($svstimename) == 0 ) {
			$InputErrMsg1 = "名称がスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}



		$chkflg=0;
		if ($chk0 === "on"){
			$prnwsun="1";
			$chkflg=1;
		}else{
			$prnwsun="0";
		}
		if ($chk1 === "on"){
			$prnwmon="1";
			$chkflg=1;
		}else{
			$prnwmon="0";
		}
		if ($chk2 === "on"){
			$prnwtue="1";
			$chkflg=1;
		}else{
			$prnwtue="0";
		}
		if ($chk3 === "on"){
			$prnwwed="1";
			$chkflg=1;
		}else{
			$prnwwed="0";
		}
		if ($chk4 === "on"){
			$prnwthu="1";
			$chkflg=1;
		}else{
			$prnwthu="0";
		}
		if ($chk5 === "on"){
			$prnwfri="1";
			$chkflg=1;
		}else{
			$prnwfri="0";
		}
		if ($chk6 === "on"){
			$prnwsat="1";
			$chkflg=1;
		}else{
			$prnwsat="0";
		}



		if ($modesel == '1'){
		//曜日指定

			if ($chkflg == 0){
				$InputErrMsg1 = "曜日が一つもチェックされていません。";
				$InputErrMsg2 = "少なくとも一つにチェックを入れてください。";
				DSP_INPUTERRMSG();
			}

		}else if ($modesel == '2'){
		//日付期間指定あり
			if (strlen($prnstrymd) == 0 ) {
				$InputErrMsg1 = "開始日付がスペースです。";
				$InputErrMsg2 = "スペースは登録できません。";
				DSP_INPUTERRMSG();
			}
			if (strlen($prnendymd) == 0 ) {
				$InputErrMsg1 = "終了日付がスペースです。";
				$InputErrMsg2 = "スペースは登録できません。";
				DSP_INPUTERRMSG();
			}
			if ( $prnstrymd > $prnendymd ) {
				$InputErrMsg1 = "開始日付が終了日付を超えています。";
				$InputErrMsg2 = "開始～終了の範囲で設定してください。";
				DSP_INPUTERRMSG();
			}
		}else{
		//デフォルト　
		}


		$PistrKENSAK = "svstime_khn_id = '$Pistrsvstime_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加



			SQL_INS_HTL1030_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '追加しました。';
	        	//$Syorimsg = '追加しました。hid='.$jspot_khn_id.'/'.'/hID='.$jspot_khn_ID.'//cid='.$center_khn_id.'/'.'/cID='.$center_khn_ID.'/CID='.$Center_khn_ID.'/svstimesuryo'.$svstimesuryo.$svstimename;

			$PistrKENSAK = "svstimename='$svstimename'";
			$PistrKENSAK .= " and sts='10'";
			$PistrORDERBY = "svstime_khn_id desc";
			$PistrLIMIT = "1";
			SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
			//
				$ref = mysql_fetch_array($sth);

			       	$Svstime_khn_ID = $ref['svstime_khn_id'];

				$Pistrsvstime_khn_id = $svstime_khn_id;


                                //ID系のみ
                                $svstime_khn_ID=$Svstime_khn_ID;  //INSERT

			}
		}else{
			SQL_UPD_HTL1030_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '更新しました。';
	        	//$Syorimsg = '更新しました。hid='.$jspot_khn_id.'/'.'/hID='.$jspot_khn_ID.'//cid='.$center_khn_id.'/'.'/cID='.$center_khn_ID.'/CID='.$Center_khn_ID;
		}

		//今追加したセンターを取り出します。




	}else if ($AC == 'ADEL') {
	//削除ボタン

		$PistrKENSAK = "svstime_khn_id='$Pistrsvstime_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに削除されています。';
		}else{
			SQL_DEL_HTL1030_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '削除しました。';
		}


	}


	$AC='';

       	$svstimename    = '';
       	$svstimeprice   = '';
       	$svstimekbn     = '';
       	$svstype_khn_id = '';
       	$svsdtl         = '';
       	$chkintime      = '';
       	$chkouttime     = '';
       	$modesel        = '';
       	$prnwsun        = '';
       	$prnwmon        = '';
       	$prnwtue        = '';
       	$prnwwed        = '';
       	$prnwthu        = '';
       	$prnwfri        = '';
       	$prnwsat        = '';
       	$prnstrymd      = '';
       	$prnendymd      = '';

	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mm.php?SC=dsp_jspotsvstimelist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mm.php?SC=dsp_jspotsvstimelist&$key_line"; //初期画面へ戻るとき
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
