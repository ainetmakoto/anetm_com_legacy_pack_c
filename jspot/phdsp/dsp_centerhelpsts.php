<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2012.php"); //センターヘルパー
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2013.php"); //センター端末

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS5011.php");

       	$Helpnamesei = '';
       	$Helpnameseikana = '';
       	$Helpnamemei = '';
       	$Helpnamemeikana = '';
       	//$Helpop_khn_ID = $ref['HELPOP_KHN_ID'];
       	$Center_hlp_ID = '';
       	$Helpjtelno = '';
       	$Helphtelno = '';
       	$Helpzip = '';
       	$Helpadr1 = '';
       	$Helpadr2 = '';
       	$Helpadr3 = '';
       	$Helpemail = '';

	$Paymenthour = '0';
	$Helpqualification1 = '';
	$Helpqualification2 = '';
	$Helpqualification3 = '';
	$Helpqualification4 = '';
	$Helpqualification5 = '';
	$Helpqualification6 = '';
	$Helpqualification7 = '';
	$Helpqualification8 = '';
	$Helpqualification9 = '';
	$Helpqualification10 = '';


$HelploginID = $year.$mon.$mday.".".$hour.$min.$sec;
$Helppass = $hour.$min.$sec;

	if (strlen($AC) == 10){
		$Center_hlp_ID=$AC;

		$PistrKENSAK = "CENTER_HLP_ID='$Center_hlp_ID'";
		$PistrKENSAK .= " and STS='10'";
		SQL_CHK_SPS2012_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
		       	$Helpnamesei = $ref['HELPNAMESEI'];
		       	$Helpnameseikana = $ref['HELPNAMESEIKANA'];
		       	$Helpnamemei = $ref['HELPNAMEMEI'];
		       	$Helpnamemeikana = $ref['HELPNAMEMEIKANA'];
		       	//$Helpop_khn_ID = $ref['HELPOP_KHN_ID'];
		       	$Center_hlp_ID = $ref['CENTER_HLP_ID'];
		       	$Helpjtelno = $ref['HELPJTELNO'];
		       	$Helphtelno = $ref['HELPHTELNO'];
		       	$Helpzip = $ref['HELPZIP'];
		       	$Helpadr1 = $ref['HELPADR1'];
		       	$Helpadr2 = $ref['HELPADR2'];
		       	$Helpadr3 = $ref['HELPADR3'];
		       	$Helpemail = $ref['HELPEMAIL'];

			$Paymenthour = $ref['PAYMENTHOUR'];
			$Helpqualification1 = $ref['HELPQUALIFICATION1'];
			$Helpqualification2 = $ref['HELPQUALIFICATION2'];
			$Helpqualification3 = $ref['HELPQUALIFICATION3'];
			$Helpqualification4 = $ref['HELPQUALIFICATION4'];
			$Helpqualification5 = $ref['HELPQUALIFICATION5'];
			$Helpqualification6 = $ref['HELPQUALIFICATION6'];
			$Helpqualification7 = $ref['HELPQUALIFICATION7'];
			$Helpqualification8 = $ref['HELPQUALIFICATION8'];
			$Helpqualification9 = $ref['HELPQUALIFICATION9'];
			$Helpqualification10 = $ref['HELPQUALIFICATION10'];

		       	$HelploginID = $ref['LOGINID'];
		       	$Helppass = $ref['PASS'];


		       	$symd = $ref['SYMD'];
		       	$stime = $ref['STIME'];
		       	$eymd = $ref['EYMD'];
		       	$etime = $ref['ETIME'];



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


		}
	}


$defjava = "<script language=JavaScript>";
$defsymd = $year."/".$mon."/".$mday;
$defstim = "09".":"."00";
$defeymd = $year."/".$mon."/".$mday;
$defetim = "19".":"."00";

if (strlen($AC) == 10){
	if (strlen($symd) >8 ){
		$defsymd = $symd;
		$defstim = $stime;
		$defeymd = $eymd;
		$defetim = $etime;
	}
}

$defstimh = substr($defstim,0,2);
$defstimm = substr($defstim,3,2);

$defetimh = substr($defetim,0,2);
$defetimm = substr($defetim,3,2);


$defjava .= "document.Form.symd.value = '$defsymd';";
//$defjava .= "document.Form.eymd.value = '$defeymd';";
//$defjava .= "$('#stimSelect option').filter(function(index){";
//$defjava .= "	return $(this).text() === '$defstim';";
//$defjava .= "}).prop('selected', true);";
//$defjava .= "$('#etimSelect option').filter(function(index){";
//$defjava .= "	return $(this).text() === '$defetim';";
//$defjava .= "}).prop('selected', true);";

$defjava .= "$('#stimhSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defstimh';";
$defjava .= "}).prop('selected', true);";
$defjava .= "$('#stimmSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defstimm';";
$defjava .= "}).prop('selected', true);";

$defjava .= "$('#etimhSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defetimh';";
$defjava .= "}).prop('selected', true);";
$defjava .= "$('#etimmSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defetimm';";
$defjava .= "}).prop('selected', true);";

/*
$defstim='07';

$defjava .= "$('#stimSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defstim';";
$defjava .= "}).prop('selected', true);";


$defjava .= "alert($defstimm);";
*/

$defjava .= "</script>";




?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h3 class="page-header"><i class="fa fa-user"></i>お客様管理 ＞ お客様の状態変更</h3>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

            <div class="form-group">
                <p class="form-control-static">下記をご確認の上、「状態変更」ボタンを押してください。</p>
            </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        
                        <div class="panel-heading">
                            <i class="fa fa-pencil-square-o"></i>お客様の状態・変更
                        </div>
                        
                        <div class="panel-body">

                            <form role="form" action="mmCenter.php" method=POST name=Form>
                                
                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_centerhelplist" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=CENTER_HLP_ID value="<?PHP echo $Center_hlp_ID ?>" >

                       <div class="panel-heading">
                            <i class="fa fa-clipboard"></i>

<?PHP

$htmlbodysel='';
$seltext='';
	if ($VOsts === "0" || $VOsts === "10"){

		if ($VFncnt>0){
		//投稿件数が 1 以上ならギャラリーできる
$seltext='このフォト投げを終了にして、ギャラリーのみにします。';

			$htmlbodysel = "";
			//$htmlbodysel .= "                                        <i class=\"fa fa-clock-o\" style=\"margin-left:5px;\"></i>\n";
			$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
			$htmlbodysel .= "                                            <option selected value=\"50\">このフォト投げを終了にして、ギャラリーのみにします。</option>\n";
			$htmlbodysel .= "                                        </select>\n";

		}else{

		//投稿件数が 0 ならキャンセルできる
$seltext='このオーダーをキャンセルにする';
			$htmlbodysel = "";
			$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
			$htmlbodysel .= "                                            <option selected value=\"30\">このオーダーをキャンセルにする</option>\n";
			$htmlbodysel .= "                                        </select>\n";

		}


	}


	if ($VOsts === "15"){

		if ($VFncnt>0){
		//投稿件数が 1 以上ならギャラリーできる
$seltext='このフォト投げを終了にして、ギャラリーのみにします。';
			$htmlbodysel = "";
			//$htmlbodysel .= "                                        <i class=\"fa fa-clock-o\" style=\"margin-left:5px;\"></i>\n";
			$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
			$htmlbodysel .= "                                            <option selected value=\"51\">このフォト投げを終了にして、ギャラリーのみにします。</option>\n";
			$htmlbodysel .= "                                        </select>\n";

		}else{

		//投稿件数が 0 ならキャンセルできる
$seltext='このオーダーをキャンセルにする';
			$htmlbodysel = "";
			$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
			$htmlbodysel .= "                                            <option selected value=\"30\">このオーダーをキャンセルにする</option>\n";
			$htmlbodysel .= "                                        </select>\n";

		}


	}

	if ($VOsts === "50" || $VOsts === "51" ){

$seltext='ギャラリーを終了して、このオーダーを完了にする';
		$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
		$htmlbodysel .= "                                            <option selected value=\"60\">ギャラリーを終了して、このオーダーを完了にする</option>\n";
		$htmlbodysel .= "                                        </select>\n";

	}

	if ($VOsts === "30" ){

$seltext='受付の状態に戻します(フォト投げが可能になります)';
		$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
		$htmlbodysel .= "                                            <option selected value=\"15\">受付の状態に戻します(フォト投げが可能になります)</option>\n";
		$htmlbodysel .= "                                        </select>\n";

	}

	if ($VOsts === "60"){

$seltext='ギャラリーの状態に戻します';
		$htmlbodysel .= "                                        <select  name=\"odrsts\" style=\"width:520px;\" >\n";
		$htmlbodysel .= "                                            <option selected value=\"51\">ギャラリーの状態に戻します</option>\n";
		$htmlbodysel .= "                                        </select>\n";

	}



echo $htmlbodysel;


?>


                        </div>




                         <div class="form-group">

                            <div class=row">

                                <div class="col-xs-12">
                                    

                                <div class="col-xs-6">

                                        <div class="form-group">
                                            <label>氏名（姓）</label>
                                            <?PHP echo $Helpnamesei ?>
                                        </div>
                                        <div class="form-group">
                                            <label>氏名（名）</label>
                                            <?PHP echo $Helpnamemei ?>
                                        </div>


<!--                                        <button type="button" class="btn btn-info" onClick=doIt('dsp_centerhelpstsok','AINS') ><i class="fa fa-save fa-lg"></i>フォト投げを完了にして、ギャラリーのみにする</button> -->
                                        <button type="button" class="btn btn-info" onClick=doIt('dsp_centerhelpstsok','AINS') ><i class="fa fa-save fa-lg"></i><?PHP echo $seltext; ?></button>

                                </div>


                            </form>

                         </div>


                        </div>
                        <!-- /.panel-body -->
                    </div>
                    <!-- /.panel -->
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->
        </div>
        <!-- /#page-wrapper -->

<?PHP echo $defjava;?>


    <!-- Helpom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>


<?PHP require_once "phdsp/dsp_forml.php";?>




<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
