<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2010.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2011.php");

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


       	$Opnamesei = '';
       	$Opnamemei = '';
       	$Opnameseikana = '';
       	$Opnamemeikana = '';
       	//$Opop_khn_ID = $ref['OPOP_KHN_ID'];
       	$Centerop_khn_ID = '';
       	$Opjtelno = '';
       	$Ophtelno = '';
       	$Opzip = '';
       	$Opadr1 = '';
       	$Opadr2 = '';
       	$Opadr3 = '';
       	$Opemail = '';

	$LoginID = '';
	$Pass = '';

	if (strlen($AC) == 10){
		$Centerop_khn_ID=$AC;

		$PistrKENSAK = "CENTEROP_KHN_ID='$Centerop_khn_ID'";
		$PistrKENSAK .= " and STS='10'";
		SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
		       	$Opnamesei = $ref['OPNAMESEI'];
		       	$Opnamemei = $ref['OPNAMEMEI'];
		       	$Opnameseikana = $ref['OPNAMESEIKANA'];
		       	$Opnamemeikana = $ref['OPNAMEMEIKANA'];
		       	//$Opop_khn_ID = $ref['OPOP_KHN_ID'];
		       	//$Op_khn_ID = $ref['OP_KHN_ID'];
		       	$Opjtelno = $ref['OPJTELNO'];
		       	$Ophtelno = $ref['OPHTELNO'];
		       	$Opzip = $ref['OPZIP'];
		       	$Opadr1 = $ref['OPADR1'];
		       	$Opadr2 = $ref['OPADR2'];
		       	$Opadr3 = $ref['OPADR3'];
		       	$Opemail = $ref['OPEMAIL'];

			$LoginID = $ref['LOGINID'];
			$Pass = $ref['PASS'];

		}
	}




?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header"><?PHP echo $Centername ?> オペレータの登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            本部オペレータ 登録・変更画面
                        </div>
                        <div class="panel-body">
                            <div class="row">


                            <form role="form" action="mmCenter.php" method=POST name=Form>
                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_centercenteroplist" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=CENTEROP_KHN_ID value="<?PHP echo $Centerop_khn_ID ?>" >

                                <div class="col-xs-6">

                                        <div class="form-group">
                                            <label>本部オペレータ名（姓）</label>
                                            <input class="form-control" placeholder="山田" name="Opnamesei"  value="<?PHP echo $Opnamesei ?>">
                                        </div>
                                        <div class="form-group">
                                            <label>本部オペレータ名（名）</label>
                                            <input class="form-control" placeholder="花子" name="Opnamemei"  value="<?PHP echo $Opnamemei ?>">
                                        </div>

<!--

					<div class="form-group">
						<label>本部オペレータ名（姓） カナ</label>
						<input class="form-control" placeholder="ヤマダ" name="Opnameseikana"  value="<?PHP echo $Opnameseikana ?>">
					</div>
					<div class="form-group">
						<label>本部オペレータ名（名） カナ</label>
						<input class="form-control" placeholder="ハナコ" name="Opnamemeikana"  value="<?PHP echo $Opnamemeikana ?>">
					</div>

					<div class="form-group">
						<label>本部 連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="Opjtelno"  value="<?PHP echo $Opjtelno ?>">
					</div>
					<div class="form-group">
						<label>本部 携帯連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="Ophtelno"  value="<?PHP echo $Ophtelno ?>">
					</div>
					<div class="form-group">
						<label>本部 メールアドレス</label>
						<input class="form-control" placeholder="email@exmple.net" name="Opemail"  value="<?PHP echo $Opemail ?>">
					</div>
					<div class="form-group">
						<label>本部 郵便番号</label>
						<input class="form-control" placeholder="811-0000" name="Opzip"  value="<?PHP echo $Opzip ?>">
					</div>
					<div class="form-group">
						<label>本部 都道府県</label>
						<input class="form-control" placeholder="岡山県" name="Opadr1" value="<?PHP echo $Opadr1 ?>">
					</div>
					<div class="form-group">
						<label>本部 市町村郡 村区</label>
						<input class="form-control" placeholder="岡山市西区3" name="Opadr2" value="<?PHP echo $Opadr2 ?>">
					</div>
					<div class="form-group">
						<label>本部 番地</label>
						<input class="form-control" placeholder="4-2" name="Opadr3" value="<?PHP echo $Opadr3 ?>">
					</div>

-->

                                        <div class="form-group">
                                            <label>ログインＩＤ</label>
                                            <input class="form-control" placeholder="yamada" name="Loginid"  value="<?PHP echo $LoginID ?>">
                                        </div>

                                        <div class="form-group">
                                            <label>パスワード</label>
                                            <input class="form-control" placeholder="password1234" name="Pass"  value="<?PHP echo $Pass ?>">
                                        </div>

                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_centercenteropregok','AINS')><i class="fa fa-save fa-lg"></i>登録</button>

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
