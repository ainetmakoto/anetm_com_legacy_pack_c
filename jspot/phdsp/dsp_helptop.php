<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

$hki=$jspot_khn_id;


/*
			//5011.php"); //ヘルパー
			$V5011Cnt=0;
			$PistrSELECT = " COUNT(*) AS C1";
			$PistrKENSAK = "OFFICE_KHN_ID='$Office_khn_ID'";
			$PistrKENSAK .= " and STS ='10'";
			SQL_CHK_SPS5011_SELALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
				$ref = mysql_fetch_array($sth);
	       			$V5011Cnt = $ref['C1'];
			}
			//3011.php"); //顧客数
			$V3011Cnt=0;
			$PistrSELECT = " COUNT(*) AS C1";
			$PistrKENSAK = "OFFICE_KHN_ID='$Office_khn_ID'";
			$PistrKENSAK .= " and STS ='10'";
			SQL_CHK_SPS3011_SELALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
				$ref = mysql_fetch_array($sth);
	       			$V3011Cnt = $ref['C1'];
			}
			//8010.php"); //端末数
			$V8010Cnt=0;
			$PistrSELECT = " COUNT(*) AS C1";
			$PistrKENSAK = "OFFICE_KHN_ID='$Office_khn_ID'";
			$PistrKENSAK .= " and STS ='10'";
			SQL_CHK_SPS8010_SELALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
				$ref = mysql_fetch_array($sth);
	       			$V8010Cnt = $ref['C1'];
			}
			////6010.php"); //スケジュール数
			$V6010Cnt=0;
			$PistrSELECT = " COUNT(*) AS C1";
			$PistrKENSAK = "OFFICE_KHN_ID='$Office_khn_ID'";
			$PistrKENSAK .= " and STS in ('10','20','40','50','60','65')";
			SQL_CHK_SPS6010_SELALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
				$ref = mysql_fetch_array($sth);
	       			$V6010CntSc = $ref['C1'];
			}
			////6010.php"); //介護予約数
			$V6010Cnt=0;
			$PistrSELECT = " COUNT(*) AS C1";
			$PistrKENSAK = "OFFICE_KHN_ID='$Office_khn_ID'";
			$PistrKENSAK .= " and STS in ('10','20','40')";
			SQL_CHK_SPS6010_SELALLKENSAK($PiobjRDB_Database);
			if ($intRet == 1){
				$ref = mysql_fetch_array($sth);
	       			$V6010CntYo = $ref['C1'];
			}

*/


$calref1="SC=dsp_jspotreservlist";
$calref2="SC=dsp_jspotsumreservlist";

$calnam1="SC=dsp_jspotreservlist";
$calnam2="SC=dsp_jspotsumreservlist";

?>


        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテルトップ画面</h1><font color="#ff0000"><?PHP echo $Syorimsg ?></font>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->
            
            <div class="row">
            

         
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            <i class="fa fa-info-circle"></i>お客様予約管理カレンダー
                        </div>
                        <!-- /.panel-heading -->
                        <div class="panel-body">
                            <div class="table-responsive">

<?php
//require("phdsp/dsp_jspotcalender.php");
require("phdsp/dsp_jspotcalender2.php");
?>




                            </div>
                            <!-- /.table-responsive -->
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

    </div>
    <!-- /#wrapper -->

<?PHP require_once "phdsp/dsp_forml.php";?>

    <!-- Custom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
