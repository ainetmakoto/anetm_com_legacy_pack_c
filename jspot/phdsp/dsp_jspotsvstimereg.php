<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<?PHP
//指定されたIDを検索して情報を表示する
require_once("./phdsp/func_string.php"); //ストリング関数

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTIME_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

	//$jspot_khn_id = '';
       	$svstimename    = '';
       	$svstimekbn     = '';
       	$svstimeprice   = '';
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
       	$modesuryo      = '';
       	$svstimesuryo   = '0';


	if (strlen($AC) == 10){
		$svstime_khn_id=$AC;

		$PistrKENSAK = "svstime_khn_id='$svstime_khn_id'";
		$PistrKENSAK .= " and sts='10'";
		SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//該当なし
		}else{
		//該当あり

			$ref = mysql_fetch_array($sth);
       			//$jspot_khn_id = $ref['jspot_khn_id'];
		       	$svstimename     = $ref['svstimename'];
		       	$svstimeprice    = $ref['svstimeprice'];
		       	$svstimekbn      = $ref['svstimekbn'];
		       	$svstype_khn_id  = $ref['svstype_khn_id'];
		       	$svsdtl          = $ref['svsdtl'];
		       	$chkintime       = $ref['chkintime'];
		       	$chkouttime      = $ref['chkouttime'];


		       	$modesel        = $ref['modesel'];
		       	$prnwsun        = $ref['prnwsun'];
		       	$prnwmon        = $ref['prnwmon'];
		       	$prnwtue        = $ref['prnwtue'];
		       	$prnwwed        = $ref['prnwwed'];
		       	$prnwthu        = $ref['prnwthu'];
		       	$prnwfri        = $ref['prnwfri'];
		       	$prnwsat        = $ref['prnwsat'];
		       	$prnstrymd      = $ref['prnstrymd'];
		       	$prnendymd      = $ref['prnendymd'];

		       	$modesuryo      = $ref['modesuryo'];
		       	$svstimesuryo   = $ref['svstimesuryo'];

			$chk0sel='';
			$chk1sel='';
			$chk2sel='';
			$chk3sel='';
			$chk4sel='';
			$chk5sel='';
			$chk6sel='';
			if ($prnwsun === "1")$chk0sel='checked';
			if ($prnwmon === "1")$chk1sel='checked';
			if ($prnwtue === "1")$chk2sel='checked';
			if ($prnwwed === "1")$chk3sel='checked';
			if ($prnwthu === "1")$chk4sel='checked';
			if ($prnwfri === "1")$chk5sel='checked';
			if ($prnwsat === "1")$chk6sel='checked';


			$modeselChecked0='checked';
			$modeselChecked1='';
			$modeselChecked2='';

			$modesuryoChecked0='checked';
			$modesuryoChecked1='';


		}
	}

	$svstimekbnname=get_1030svstimekbn($svstimekbn);


	if ($modesel === "1"){
	//
		$modeselChecked0='';
		$modeselChecked1='checked';
		$modeselChecked2='';
	}else if ($modesel === "2"){
	//
		$modeselChecked0='';
		$modeselChecked1='';
		$modeselChecked2='checked';
	}else{
		$modeselChecked0='checked';
		$modeselChecked1='';
		$modeselChecked2='';
	}


	if ($modesuryo === "1"){
	//
		$modesuryoChecked0='';
		$modesuryoChecked1='checked';
	}else{
		$modesuryoChecked0='checked';
		$modesuryoChecked1='';
	}


$defjava = "<script language=JavaScript>";
$defsymd = $year."/".$mon."/".$mday;
$defeymd = $year."/".$mon."/".$mday;

$defstim = "00".":"."00";
$defetim = "24".":"."00";
$defsvstype_khn_id = "0";
$defsvstimekbn = "10";

	$svstypeoption = '';
	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,svstype_khn_id desc";
        $PistrKENSAK   = "sts = '10' ";
        $PistrKENSAK  .= " and jspot_khn_id = '$jspot_khn_id' ";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
//echo "lib";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	$PistrORDERBY  = "";
//echo "SQL_CHK_HTL1010_ALLKENSAK";
//echo "PistrKENSAK=$PistrKENSAK";
//echo "intRet=$intRet";
	if ($intRet == 0){
		//$htmlbody = "登録データはありません<br>\n";
//20180204
		//$svstypeoption .= '<option value="0">全室</option>';
		$svstypeoption .= '<option value="0">※未設定</option>';
		$sysoptionhelp = '※未設定（管理画面で部屋タイプの登録を先に完了してください）';
//20180204
	}else{
//20180204
/*
		//$svstypeoption .= '<option value="0">全室</option>';
		$svstypeoption .= '<option value="0">全室</option>';
		$sysoptionhelp = '※管理画面で部屋タイプの登録を行うと、ここの選択肢に表示されます';
*/
//20180204

		$sthroop=$sth;
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vsvstype_khn_id = $ref['svstype_khn_id'];

                        $Vsvstypesuryo   = $ref['svstypesuryo'];
                        $Vsvstypename    = $ref['svstypename'];

			$Tsvstypename=COV_TAGSTR($Vsvstypename);
			$svstypeoption .= '<option value="'.$Vsvstype_khn_id.'">'.$Tsvstypename.'</option>';

			if($Vsvstype_khn_id == $svstype_khn_id ){
				$svstypename = $Vsvstypename;
			}

		}
        }


if (strlen($prnstrymd) == 5){
	$defsymd = $prnstrymd;
	$defeymd = $prnendymd;
}else{
	$prnstrymd = $defsymd;
	$prnendymd = $defeymd;
}

if (strlen($chkintime) == 5){
	//$defsymd = $symd;
	$defstim = $chkintime;
	//$defeymd = $eymd;
	$defetim = $chkouttime;
}else{
	//$symd = $defsymd;
	$chkintime = $defstim;
	//$eymd = $defeymd;
	$chkouttime = $defetim;
}
if (strlen($svstype_khn_id) > 0){
	$defsvstype_khn_id = $svstype_khn_id;
	$defsvstypename = $svstypename;
}else{
	$svstype_khn_id = $defsvstype_khn_id;
	$svstypename = $defsvstypename;
}
if (strlen($svstimekbn) > 0){
	$defsvstimekbn = $svstimekbn;
	$defsvstimekbnname = $svstimekbnname;
}else{
	$svstimekbn = $defsvstimekbn;
	$svstimekbnname = $defsvstimekbnname;
}

//20180202 プラン開始日付 終了日付
$defjava .= "document.Form.prnstrymd.value = '$defsymd';";
$defjava .= "document.Form.prnendymd.value = '$defeymd';";
//20180202 プラン開始日付 終了日付

//$defjava .= "document.Form.symd.value = '$defsymd';";
//$defjava .= "document.Form.eymd.value = '$defeymd';";
$defjava .= "$('#stimSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defstim';";
$defjava .= "}).prop('selected', true);";
$defjava .= "$('#etimSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defetim';";
$defjava .= "}).prop('selected', true);";
$defjava .= "$('#svstype_khn_idSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defsvstypename';";
$defjava .= "}).prop('selected', true);";
$defjava .= "$('#svstimekbnSelect option').filter(function(index){";
$defjava .= "	return $(this).text() === '$defsvstimekbnname';";
$defjava .= "}).prop('selected', true);";



$defjava .= "</script>";


?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテル（ホテルサービス）の登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

                                      <div class="form-group">
                                            <label>こちらは、「ホテル」（ホテルサービス）登録画面になります。</label>
                                            <p class="form-control-static">下記のフォームをご入力の上、「登録」ボタンを押してください。</p>
                                        </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            ホテル（ホテルサービス） 登録変更画面
                        </div>
                        <div class="panel-body">
                            <div class="row">


                       <form role="form" action="mm.php" method=POST name=Form>
                       <input type="hidden" name=AC value="" >
                       <input type="hidden" name=SC value="dsp_jspotsvstimelist" >

                       <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" name=HOTEL_KHN_ID value="<?PHP echo $jspot_khn_id ?>" >
                       <input type="hidden" name=SVSTIME_KHN_ID value="<?PHP echo $svstime_khn_id ?>" >



                                <div class="col-lg-6">


                                        <div class="form-group">
                                            <label>ホテルサービス名</label>
                                            <input class="form-control" placeholder="一般" name="svstimename"  value="<?PHP echo $svstimename ?>">
                                        </div>

					<div class="form-group">
						<label>	プラン区分</label>
						<br>
						<!-- <input class="form-control" placeholder="10:00" name="chkintime"  value="<?PHP echo $chkintime ?>"> -->
		                                    <select id="svstimekbnSelect" name="svstimekbn">
		                                        <option value="10">休憩</option>
		                                        <option value="20">宿泊</option>
		                                    </select>

					</div>

					<div class="form-group">
						<label>	料金</label>
						<input class="form-control" placeholder="3000" name="svstimeprice"  value="<?PHP echo $svstimeprice ?>">
					</div>

					<div class="form-group">
						<label>	部屋タイプ</label>
						<br>
						<!-- <input class="form-control" placeholder="0" name="svstype_khn_id"  value="<?PHP echo $svstype_khn_id ?>"> -->
	                                        <select id="svstype_khn_idSelect" name="svstype_khn_id" style="width:280px;" >
	                                            <?php echo $svstypeoption ?>

	                                        </select>
                                                <br>     
                                                <?php echo $sysoptionhelp ?>
					</div>

					<div class="form-group">
						<label>	サービス簡易説明</label>
						<input class="form-control" placeholder="[朝早いお客様]　10:00までのチェックアウト限定　特別価格" name="svsdtl"  value="<?PHP echo $svsdtl ?>">
					</div>

					<div class="form-group">
						<label>	チェックイン（最短）時刻</label>
						<!-- <input class="form-control" placeholder="10:00" name="chkintime"  value="<?PHP echo $chkintime ?>"> -->
		                                    <select id="stimSelect" name="chkintime">
		                                        <option>00:00</option>
		                                        <option>01:00</option>
		                                        <option>02:00</option>
		                                        <option>03:00</option>
		                                        <option>04:00</option>
		                                        <option>05:00</option>
		                                        <option>06:00</option>
		                                        <option>07:00</option>
		                                        <option>08:00</option>
		                                        <option>09:00</option>
		                                        <option>10:00</option>
		                                        <option>11:00</option>
		                                        <option>12:00</option>
		                                        <option>13:00</option>
		                                        <option>14:00</option>
		                                        <option>15:00</option>
		                                        <option>16:00</option>
		                                        <option>17:00</option>
		                                        <option>18:00</option>
		                                        <option>19:00</option>
		                                        <option>20:00</option>
		                                        <option>21:00</option>
		                                        <option>22:00</option>
		                                        <option>23:00</option>
		                                    </select>

					</div>

					<div class="form-group">
						<label>	チェックイン（最長）時刻</label>
						<!-- <input class="form-control" placeholder="18:00" name="chkouttime"  value="<?PHP echo $chkouttime ?>"> -->
		                                    <select id="etimSelect" name="chkouttime">
		                                        <option>00:00</option>
		                                        <option>01:00</option>
		                                        <option>02:00</option>
		                                        <option>03:00</option>
		                                        <option>04:00</option>
		                                        <option>05:00</option>
		                                        <option>06:00</option>
		                                        <option>07:00</option>
		                                        <option>08:00</option>
		                                        <option>09:00</option>
		                                        <option>10:00</option>
		                                        <option>11:00</option>
		                                        <option>12:00</option>
		                                        <option>13:00</option>
		                                        <option>14:00</option>
		                                        <option>15:00</option>
		                                        <option>16:00</option>
		                                        <option>17:00</option>
		                                        <option>18:00</option>
		                                        <option>19:00</option>
		                                        <option>20:00</option>
		                                        <option>21:00</option>
		                                        <option>22:00</option>
		                                        <option>23:00</option>
		                                        <!-- <option>24:00</option> -->
		                                    </select>
					</div>





					<div class="form-group">
						<label>	表示指定</label>

						<br>
                                                <label class="radio-inline">
                                                    <input name="modesel" id="modesel" value="0" <?PHP echo $modeselChecked0 ?> type="radio">全期間
                                                </label>
						<br>
                                                <label class="radio-inline">
                                                    <input name="modesel" id="modesel" value="1" <?PHP echo $modeselChecked1 ?> type="radio">曜日指定
                                                </label>
						<br>
                                                <label class="radio-inline">
                                                    <input name="modesel" id="modesel" value="2" <?PHP echo $modeselChecked2 ?> type="radio">期間指定
                                                </label>
						<br>

					</div>

                                                <hr>     

					■表示指定が曜日指定の場合に設定します
					<br>
					<div class="form-group">
						<label>	曜日指定</label>

		                                    <div class="checkbox">
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk0" <?PHP echo $chk0sel ?>>日
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk1" <?PHP echo $chk1sel ?>>月
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk2" <?PHP echo $chk2sel ?>>火
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk3" <?PHP echo $chk3sel ?>>水
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk4" <?PHP echo $chk4sel ?>>木
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk5" <?PHP echo $chk5sel ?>>金
		                                        </label>
		                                        <label class="checkbox-inline">
		                                            <input type="checkbox" value="on" name="chk6" <?PHP echo $chk6sel ?>>土
		                                        </label>
		                                    </div>


					</div>

                                                <hr>     

					■表示指定が期間指定の場合に設定します
					<br>
					<div class="form-group">

		                                <div class=row">
		                                    <div class="col-xs-12">

		                                    <p>


								<label>	プラン開始日付</label>
			                                        <span class="datepicker"><input type="text" name="prnstrymd" style="width:100px;" /><span class="add-on"><i class="fa fa-calendar" style="cursor:pointer;" title="カレンダー表示"></i></span></span>   

								<label>	プラン終了日付</label>
			                                        <span class="datepicker"><input type="text" name="prnendymd" style="width:100px;" /><span class="add-on"><i class="fa fa-calendar" style="cursor:pointer;" title="カレンダー表示"></i></span></span>   





		                                    </p>
						    </div>
	                        		</div>
		                        	<!-- /. col-xs-12 -->

					</div>


                                                <hr>     

					★当日に、このホテルサービス独自で数量を限定したい場合に設定します
					<br>
					設定しない場合は、部屋タイプの数量までが上限となります。<br>
					<br>

					<div class="form-group">
						<label>	限定数量指定</label>

						<br>
                                                <label class="radio-inline">
                                                    <input name="modesuryo" id="modesuryo" value="0" <?PHP echo $modesuryoChecked0 ?> type="radio">部屋タイプの数量上限まで予約可能にする
                                                </label>
						<br>
                                                <label class="radio-inline">
                                                    <input name="modesuryo" id="modesuryo" value="1" <?PHP echo $modesuryoChecked1 ?> type="radio">このホテルサービス独自で数量を限定する
                                                </label>

						<br>
						■限定数量指定が「このホテルサービス独自で数量を限定する」の場合に設定します
						<br>
						<div class="form-group">
							<div class="form-group">
								<label>	このホテルサービス独自限定数量</label>
								<input class="form-control" placeholder="30" name="svstimesuryo"  value="<?PHP echo $svstimesuryo ?>">
								※「部屋タイプの数量上限まで予約可能にするの場合」設定時は無視されます

							</div>
						</div>

						<br>
						<br>

					</div>


					<div class="form-group">
		                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_jspotsvstimeregok','AINS')>登録</button>

					</div>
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

<?PHP echo $defjava;?>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
