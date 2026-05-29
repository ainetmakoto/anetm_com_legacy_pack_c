<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

	//$jspot_khn_id = '';
       	$svstypename    = '';
       	$svstypesuryo   = '';


	if (strlen($AC) == 10){
		$svstype_khn_id=$AC;

		$PistrKENSAK = "svstype_khn_id='$svstype_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
       			//$jspot_khn_id = $ref['jspot_khn_id'];
		       	$svstypename = $ref['svstypename'];
		       	$svstypesuryo = $ref['svstypesuryo'];

		}
	}




?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテル（部屋タイプ）の登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

                                      <div class="form-group">
                                            <label>こちらは、「ホテル」（部屋タイプ）登録画面になります。</label>
                                            <p class="form-control-static">下記のフォームをご入力の上、「登録」ボタンを押してください。</p>
                                        </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            ホテル（部屋タイプ） 登録変更画面
                        </div>
                        <div class="panel-body">
                            <div class="row">


                       <form role="form" action="mm.php" method=POST name=Form>
                       <input type="hidden" name=AC value="" >
                       <input type="hidden" name=SC value="dsp_jspotsvstypelist" >

                       <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" name=HOTEL_KHN_ID value="<?PHP echo $jspot_khn_id ?>" >
                       <input type="hidden" name=SVSTYPE_KHN_ID value="<?PHP echo $svstype_khn_id ?>" >

                                <div class="col-lg-6">


                                        <div class="form-group">
                                            <label>部屋タイプ名</label>
                                            <input class="form-control" placeholder="A TYPE" name="svstypename"  value="<?PHP echo $svstypename ?>">
                                        </div>

					<div class="form-group">
						<label>室数</label>
						<input class="form-control" placeholder="99" name="svstypesuryo"  value="<?PHP echo $svstypesuryo ?>">
					</div>

                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_jspotsvstyperegok','AINS')>登録</button>

                                </div>


                       </form>


                            </div>
                            <!-- /.row (nested) -->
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
