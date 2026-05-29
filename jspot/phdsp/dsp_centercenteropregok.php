<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2010.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2011.php");

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";

$PistrCENTER_KHN_ID = $Center_khn_ID;
$PistrCENTEROP_KHN_ID = $Centerop_khn_ID;
$Syorimsg = '';
$Sts=10;


	if ($AC == 'AEND') {
	//完了ボタン

        	$Syorimsg = '終了しました。';

	}else if ($AC == 'AINS') {
	//登録ボタン

		//$TOpname=COV_TAGSTR($Opname);
		//$TOpnamekana=COV_TAGSTR($Opnamekana);
		//$TPass=COV_TAGSTR($Pass);
		//$TEmail=COV_TAGSTR($Email);
		//$TPass=COV_TAGSTR($Pass);

		if (strlen($Opnamesei) == 0 ) {
			$InputErrMsg1 = "オペレータ名（姓）がスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}
		if (strlen($Opnamemei) == 0 ) {
			$InputErrMsg1 = "オペレータ名（名）がスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}

		if (strlen($LoginID) == 0 ) {
			$InputErrMsg1 = "ログインＩＤがスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}
		if (strlen($Pass) == 0 ) {
			$InputErrMsg1 = "パスワードがスペースです。";
			$InputErrMsg2 = "スペースは登録できません。";
			DSP_INPUTERRMSG();
		}


		//重複するログインＩＤは許さないのでチェックします

		$PistrKENSAK = "LOGINID = '$LoginID'";
		$PistrKENSAK .= " and STS='10'";
		$PistrKENSAK .= " and CENTEROP_KHN_ID<>'$PistrCENTEROP_KHN_ID'";
		SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$InputErrMsg1 = "すでにそのＩＤは使われています。";
			$InputErrMsg2 = "別のＩＤで登録してください。";
			DSP_INPUTERRMSG();
		}

		//ログインＩＤの先頭に // ダブルスラッシュは予約語のため使えないように致します
		if (substr($LoginID,0,2) == '//' ) {
			$InputErrMsg1 = "すでにそのＩＤは使われています。";
			$InputErrMsg2 = "別のＩＤで登録してください。";
			DSP_INPUTERRMSG();
		}




		$PistrKENSAK = "CENTEROP_KHN_ID='$PistrCENTEROP_KHN_ID'";
		$PistrKENSAK .= " and STS='10'";
		SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加


			SQL_INS_SPS2011_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '追加しました。';

			$PistrKENSAK = "OPNAMESEI='$Opnamesei'";
			$PistrKENSAK .= " and STS='10'";
			$PistrKENSAK .= " and OPNAMEMEI='$Opnamemei'";
			$PistrORDERBY = "CENTEROP_KHN_ID desc";
			$PistrLIMIT = "1";
			SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
			//
				$ref = mysql_fetch_array($sth);
			       	$Opnamesei = $ref['OPNAMESEI'];
			       	$Opnamemei = $ref['OPNAMEMEI'];
			       	$Opnameseikana = $ref['OPNAMESEIKANA'];
			       	$Opnamemeikana = $ref['OPNAMEMEIKANA'];
			       	//$Op_khn_ID = $ref['CENTER_KHN_ID'];
			       	$Centerop_khn_ID = $ref['CENTEROP_KHN_ID'];

				$PistrCENTEROP_KHN_ID = $Centerop_khn_ID;
				$PistrCENTER_KHN_ID = $Op_khn_ID;

			}
		}else{
			SQL_UPD_SPS2011_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '更新しました。';
		}

		//今追加したセンターを取り出します。





	}else if ($AC == 'ADEL') {
	//削除ボタン

		$PistrKENSAK = "CENTEROP_KHN_ID='$PistrCENTEROP_KHN_ID'";
		$PistrKENSAK .= " and STS='10'";
		SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに解約されています。';
		}else{
			SQL_DEL_SPS2011_UNIQKEY($PiobjRDB_Database);
	        	$Syorimsg = '解約しました。';
		}


	}


	$AC='';

	//$Center_khn_ID='';
	$Centerop_khn_ID='';
	$Opname='';
	$Opnamekana='';
	$Opnamesei='';
	$Opnamemei='';
	$Opnameseikana='';
	$Opnamemeikana='';
	$LoginID='';
	$Pass='';


	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mmCenter.php?SC=dsp_centercenteroplist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mmCenter.php?SC=dsp_centercenteroplist&$key_line"; //初期画面へ戻るとき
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
