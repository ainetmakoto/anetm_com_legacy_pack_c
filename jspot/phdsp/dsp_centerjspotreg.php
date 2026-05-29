<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

	//$jspot_khn_id = '';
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

	if (strlen($AC) == 10){
		$jspot_khn_id=$AC;

		$PistrKENSAK = "jspot_khn_id='$jspot_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
       			//$jspot_khn_id = $ref['jspot_khn_id'];
		       	$jspotname = $ref['jspotname'];
		       	$jspotnamekana = $ref['jspotnamekana'];
		       	$jspotjtelno = $ref['jspotjtelno'];
		       	$jspothtelno = $ref['jspothtelno'];
		       	$jspotemail = $ref['jspotemail'];
		       	$jspotzip = $ref['jspotzip'];
		       	$jspotadr1 = $ref['jspotadr1'];
		       	$jspotadr2 = $ref['jspotadr2'];
		       	$jspotadr3 = $ref['jspotadr3'];
		       	$jspotgrp = $ref['jspotgrp'];
		       	$jspotarea = $ref['jspotarea'];
		       	$jspotpict = $ref['jspotpict'];
		       	$jspotcmnt = $ref['jspotcmnt'];
		       	$jspotlat = $ref['jspotlat'];
		       	$jspotlon = $ref['jspotlon'];

		       	$jspotimg01 = $ref['jspotimg01'];
		       	$jspotimg02 = $ref['jspotimg02'];
		       	$jspotimg03 = $ref['jspotimg03'];
		       	$jspotimg04 = $ref['jspotimg04'];
		       	$jspotimg05 = $ref['jspotimg05'];


		}
	}




?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテル（支部）の登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

                                      <div class="form-group">
                                            <label>こちらは、「ホテル」（支部）登録画面になります。</label>
                                            <p class="form-control-static">下記のフォームをご入力の上、「登録」ボタンを押してください。</p>
                                        </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            ホテル（支部） 登録変更画面
                        </div>
                        <div class="panel-body">
                            <div class="row">


                       <form role="form" action="mmCenter.php" method=POST name=Form>
                       <input type="hidden" name=AC value="" >
                       <input type="hidden" name=SC value="dsp_centerjspotlist" >

                       <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" name=HOTEL_KHN_ID value="<?PHP echo $jspot_khn_id ?>" >

                       <input type="hidden" id="cs" name="cs" value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" id="of" name="of" value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" id="hi" name="hi" value="<?PHP echo $jspot_khn_id ?>" >
                       <input type="hidden" id="md" name="md" value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" id="sd" name="sd" value="<?PHP echo $jspot_khn_id ?>" >

                                <div class="col-lg-6">


                                        <div class="form-group">
                                            <label>ホテル名</label>
                                            <input class="form-control" placeholder="ホテルホンブ" name="jspotname"  value="<?PHP echo $jspotname ?>">
                                        </div>

					<div class="form-group">
						<label>ホテル名 カナ</label>
						<input class="form-control" placeholder="ホテルホンブ" name="jspotnamekana"  value="<?PHP echo $jspotnamekana ?>">
					</div>
					<div class="form-group">
						<label>ホテル 連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="jspotjtelno"  value="<?PHP echo $jspotjtelno ?>">
					</div>
					<div class="form-group">
						<label>ホテル 携帯連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="jspothtelno"  value="<?PHP echo $jspothtelno ?>">
					</div>
					<div class="form-group">
						<label>ホテル メールアドレス</label>
						<input class="form-control" placeholder="email@exmple.net" name="jspotemail"  value="<?PHP echo $jspotemail ?>">
					</div>
					<div class="form-group">
						<label>ホテル 郵便番号</label>
						<input class="form-control" placeholder="811-0000" name="jspotzip"  value="<?PHP echo $jspotzip ?>">
					</div>
					<div class="form-group">
						<label>ホテル 都道府県</label>
						<input class="form-control" placeholder="岡山県" name="jspotadr1" value="<?PHP echo $jspotadr1 ?>">
					</div>
					<div class="form-group">
						<label>ホテル 市町村郡 村区</label>
						<input class="form-control" placeholder="岡山市西区3" name="jspotadr2" value="<?PHP echo $jspotadr2 ?>">
					</div>
					<div class="form-group">
						<label>ホテル 番地</label>
						<input class="form-control" placeholder="4-2" name="jspotadr3" value="<?PHP echo $jspotadr3 ?>">
					</div>

					<div class="form-group">
						<label>ホテル 位置情報 緯度</label>
						<input class="form-control" placeholder="33.123456" name="jspotlat" value="<?PHP echo $jspotlat ?>">
					</div>

					<div class="form-group">
						<label>ホテル 位置情報 経度</label>
						<input class="form-control" placeholder="133.123456" name="jspotlon" value="<?PHP echo $jspotlon ?>">
					</div>


					<div class="form-group">
						<label>ホテル エリア</label>
						<input class="form-control" placeholder="博多区" name="jspotarea" value="<?PHP echo $jspotarea ?>">
					</div>

					<div class="form-group">
						<label>ホテル グループ</label>
						<input class="form-control" placeholder="HAYAMA" name="jspotgrp" value="<?PHP echo $jspotgrp ?>">
					</div>

					<div class="form-group">
						<label>ホテル コメント</label>
						<input class="form-control" placeholder="ＵＮＤＥＲ２９キャンペーンＳＴＡＲＴ!!" name="jspotcmnt" value="<?PHP echo $jspotcmnt ?>">
					</div>



					<div class="form-group">
						<label>ホテル 画像</label>

						<input class="form-control" placeholder="jspot_enzo.jpg" id="jspotpict" name="jspotpict" value="<?PHP echo $jspotpict ?>">


							<div id="photoptogress_f_jspotpict" class="photoptogress" style="visibility:hidden;">
								<progress id="progressBar_f_jspotpict" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotpict">
								<input type="file" id="file_f_jspotpict" name="f_jspotpict"  class="upimg" accept="image/jpeg, image/jpg, image/png;capture=camera"  >
							</div>
							<div id="bg_f_jspotpict"></div>
				                       <input type="hidden" id="upload_f_jspotpict" name="upload_f_jspotpict" value="" >


					</div>

					<div class="form-group">
						<label>ホテル 部屋画像１</label>
						<input class="form-control" placeholder="jspot_enzo_heyam01.jpg" id="jspotimg01" name="jspotimg01" value="<?PHP echo $jspotimg01 ?>">


							<div id="photoptogress_f_jspotimg01" class="photoptogress"  style="visibility:hidden;">
								<progress id="progressBar_f_jspotimg01" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotimg01" >
								<input type="file" id="file_f_jspotimg01" name="f_jspotimg01" class="upimg"  accept="image/jpeg, image/jpg, image/png;capture=camera" >
							</div>
							<div id="bg_f_jspotimg01"></div>
				                       <input type="hidden" id="upload_f_jspotimg01" name="upload_f_jspotimg01"  value="" >

					</div>

					<div class="form-group">
						<label>ホテル 部屋画像２</label>
						<input class="form-control" placeholder="jspot_enzo_heyam02.jpg" id="jspotimg02" name="jspotimg02" value="<?PHP echo $jspotimg02 ?>">

							<div id="photoptogress_f_jspotimg02" class="photoptogress" style="visibility:hidden;">
								<progress id="progressBar_f_jspotimg02" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotimg02" >
								<input type="file" id="file_f_jspotimg02" name="f_jspotimg02" class="upimg"  accept="image/jpeg, image/jpg, image/png;capture=camera" >
							</div>
							<div id="bg_f_jspotimg02"></div>
				                       <input type="hidden" id="upload_f_jspotimg02" name="upload_f_jspotimg02"  value="" >

					</div>

					<div class="form-group">
						<label>ホテル 部屋画像３</label>
						<input class="form-control" placeholder="jspot_enzo_heyam03.jpg" id="jspotimg03" name="jspotimg03" value="<?PHP echo $jspotimg03 ?>">

							<div id="photoptogress_f_jspotimg03" class="photoptogress" style="visibility:hidden;">
								<progress id="progressBar_f_jspotimg03" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotimg03" >
								<input type="file" id="file_f_jspotimg03" name="f_jspotimg03" class="upimg"  accept="image/jpeg, image/jpg, image/png;capture=camera" >
							</div>
							<div id="bg_f_jspotimg03"></div>
				                       <input type="hidden" id="upload_f_jspotimg03" name="upload_f_jspotimg03"  value="" >

					</div>

					<div class="form-group">
						<label>ホテル 部屋画像４</label>
						<input class="form-control" placeholder="jspot_enzo_heyam04.jpg" id="jspotimg04" name="jspotimg04" value="<?PHP echo $jspotimg04 ?>">

							<div id="photoptogress_f_jspotimg04" class="photoptogress" style="visibility:hidden;">
								<progress id="progressBar_f_jspotimg04" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotimg04" >
								<input type="file" id="file_f_jspotimg04" name="f_jspotimg04" class="upimg"  accept="image/jpeg, image/jpg, image/png;capture=camera" >
							</div>
							<div id="bg_f_jspotimg04"></div>
				                       <input type="hidden" id="upload_f_jspotimg04" name="upload_f_jspotimg04"  value="" >
					</div>

					<div class="form-group">
						<label>ホテル 部屋画像５</label>
						<input class="form-control" placeholder="jspot_enzo_heyam05.jpg" id="jspotimg05" name="jspotimg05" value="<?PHP echo $jspotimg05 ?>">

							<div id="photoptogress_f_jspotimg05" class="photoptogress" style="visibility:hidden;">
								<progress id="progressBar_f_jspotimg05" class="progressBar" value="0" max="100" style="width:200px;"></progress>
							</div>
							<div id="photosel_f_jspotimg05" >
								<input type="file" id="file_f_jspotimg05" name="f_jspotimg05" class="upimg"  accept="image/jpeg, image/jpg, image/png;capture=camera" >
							</div>
							<div id="bg_f_jspotimg05"></div>
				                       <input type="hidden" id="upload_f_jspotimg05" name="upload_f_jspotimg05"  value="" >

					</div>

                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_centerjspotregok','AINS')>登録</button>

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


<!-- File Upload Start -->
<?PHP require_once "sub_fileuploadscript.php";?>
<!-- File Upload End -->


<?PHP require_once "pageFoot.php";?>
