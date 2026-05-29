<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<?PHP require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2010.php");?>
<?PHP require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2011.php");?>

<?PHP


	if (strlen($Center_khn_ID) == 0){
		$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	}else if (strlen($Center_khn_ID) == 10){
		$_SESSION['CENTER_KHN_ID'] = $Center_khn_ID;
	}


	$PistrKENSAK = "CENTER_KHN_ID='$Center_khn_ID'";
	$PistrKENSAK .= " and STS='10'";
	SQL_CHK_SPS2010_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
	//該当なし
	}else{
	//該当あり

		$ref = mysql_fetch_array($sth);
	       	$Centername = $ref['CENTERNAME'];
	       	$Centernamekana = $ref['CENTERNAMEKANA'];
	       	//$Centerop_khn_ID = $ref['CENTEROP_KHN_ID'];
	       	$Center_khn_ID = $ref['CENTER_KHN_ID'];
	       	$Centerjtelno = $ref['CENTERJTELNO'];
	       	$Centerhtelno = $ref['CENTERHTELNO'];
	       	$Centerzip = $ref['CENTERZIP'];
	       	$Centeradr1 = $ref['CENTERADR1'];
	       	$Centeradr2 = $ref['CENTERADR2'];
	       	$Centeradr3 = $ref['CENTERADR3'];
	       	$Centeremail = $ref['CENTEREMAIL'];

	}

?>

<!-- Contents Start -->




        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header"><?PHP echo $Centername ?> のオペレータ一覧</h1>
                    <?PHP if(strlen($Syorimsg)!=0):?>
                    <div class="alert alert-warning alert-dismissable">
                    <button type="button" class="close" data-dismiss="alert" aria-hidden="true">×</button>
                    <?PHP echo $Syorimsg ?>
                    </div> 
                    <?PHP endif;?>                      

                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->


<!--
            <div class="form-group">
            <button type="button" class="btn btn-primary" onClick=doIt('dsp_centercenteropreg','')><i class="fa fa-user-plus"></i>オペレータ 新規登録</button>
            </div>
-->

            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            本部オペレータ 登録・変更画面
                        </div>
                        
                        <div class="panel-body">
                            
                        <p class="form-control-static">「情報変更」クリックで情報を変更できます。</p>

                        <form role="form" action="mmCenter.php" method=POST name=Form>
                        <input type="hidden" name=AC value="" >
                        <input type="hidden" name=SC value="dsp_centercenteroplist" >
                        <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >

<?PHP require_once "phdsp/table_centercenteroplist.php";?>
                        
                        </form>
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

<?PHP require_once "phdsp/dsp_forml.php";?>

    <!-- Custom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
