<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2012.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS5011.php");

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";

$PistrCENTER_HLP_ID = $Center_hlp_ID;
$PistrHELP_KHN_ID = $Help_khn_ID;
$PistrOP_KHN_ID = $Op_khn_ID;
$Syorimsg = '';
$Sts=10;

$stim = $stimh.":".$stimm;
$etim = $etimh.":".$etimm;

$eymd = $symd;

$Symdtime = $symd." ".$stim;
$Eymdtime = $eymd." ".$etim;


	if ($AC == 'AEND') {
	//完了ボタン

        	$Syorimsg = '終了しました。';

	}else if ($AC == 'AINS') {
	//登録ボタン

		//$THelpname=COV_TAGSTR($Helpname);
		//$THelpnamekana=COV_TAGSTR($Helpnamekana);
		//$TPass=COV_TAGSTR($Pass);
		//$TEmail=COV_TAGSTR($Email);
		//$TPass=COV_TAGSTR($Pass);


		if ($odrsts === ""){
	        	$Syorimsg = 'ステータスを変更できません';
		}else{

			$PistrKENSAK = "CENTER_HLP_ID='$PistrCENTER_HLP_ID'";
			$PistrKENSAK .= " and STS='10'";
			SQL_CHK_SPS2012_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 0){
			//新規追加

			}else{

				$ref = mysql_fetch_array($sth);

	       			$VOsts = $ref['OSTS'];
			       	$VFncnt = $ref['FNCNT'];

				if ($VOsts === "0" || $VOsts === "10"){

					if ($VFncnt>0){
					//投稿件数が 1 以上ならギャラリーできる
						$Syorimsg='このフォト投げを終了にして、ギャラリーのみにしました。';

						$Osts=50;

						SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);
				        	//$Syorimsg = '更新しました。';

						$Openzanday=30;
						SQL_UPD_SPS2012_OPENZANDAY($PiobjRDB_Database);


					}else{

					//投稿件数が 0 ならキャンセルできる
						$Syorimsg='このオーダーをキャンセルしました';

						$Osts=30;

						SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);


					}


				}


				if ($VOsts === "15"){

					if ($VFncnt>0){
					//投稿件数が 1 以上ならギャラリーできる
						$Syorimsg='このフォト投げを終了にして、ギャラリーのみにしました。';


						$Osts=51;

						SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);
				        	//$Syorimsg = '更新しました。';

						//$Openzanday=30;
						//SQL_UPD_SPS2012_OPENZANDAY($PiobjRDB_Database);

					}else{

					//投稿件数が 0 ならキャンセルできる
						$Syorimsg='このオーダーをキャンセルにしました';
						$Osts=30;

						SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);

					}


				}

				if ($VOsts === "50" || $VOsts === "51" ){

					$Syorimsg='ギャラリーを終了して、このオーダーを完了にしました';

					$Osts=60;

					SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);

				}

				if ($VOsts === "30" ){
	
					$Syorimsg='受付の状態に戻しました(フォト投げが可能になりました)';

					$Osts=15;

					SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);

				}

				if ($VOsts === "60"){

					$Syorimsg='ギャラリーの状態に戻しました';

					$Osts=51;

					SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);

				}

			/*

				if ($VOsts === "0"){
					//$Osts=50;
					$Osts=$odrsts;

					SQL_UPD_SPS2012_OSTS($PiobjRDB_Database);
			        	$Syorimsg = '更新しました。';

					$Openzanday=30;
					SQL_UPD_SPS2012_OPENZANDAY($PiobjRDB_Database);
				}else{

			        	$Syorimsg = 'すでにギャラリーにされています。';
				}


			*/

			}

		}






	}else if ($AC == 'ADEL') {
	//削除ボタン

		$PistrKENSAK = "HELP_KHN_ID='$PistrHELP_KHN_ID'";
		$PistrKENSAK .= " and STS='10'";
		SQL_CHK_SPS5011_STS($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加
	        	$Syorimsg = 'すでに削除(解約)されています。';
		}else{
			$Sts=30;
			SQL_UPD_SPS5011_STS($PiobjRDB_Database);
	        	$Syorimsg = '削除しました。(解約)';
		}


	}


	$AC='';

	$Center_hlp_ID='';
	$Help_khn_ID='';
	$Helpop_khn_ID='';
	$Helpname='';
	$Helpnamekana='';
	$Opnamesei='';
	$Opnamemei='';
	$Opnameseikana='';
	$Opnamemeikana='';
	$LoginID='';
	$Pass='';


	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mmCenter.php?SC=dsp_centerhelplist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mmCenter.php?SC=dsp_centerhelplist&$key_line"; //初期画面へ戻るとき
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

    <!-- Helpom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
