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
                    <h3 class="page-header"><i class="fa fa-user"></i>お客様管理 ＞ お客様の登録</h3>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

            <div class="form-group">
                <p class="form-control-static">下記のフォームをご入力の上、「登録」ボタンを押してください。</p>
            </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        
                        <div class="panel-heading">
                            <i class="fa fa-pencil-square-o"></i>お客様の登録・変更
                        </div>
                        
                        <div class="panel-body">

                            <form role="form" action="mmCenter.php" method=POST name=Form>
                                
                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_centerhelplist" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=CENTER_HLP_ID value="<?PHP echo $Center_hlp_ID ?>" >

                       <div class="panel-heading">
                            <i class="fa fa-clipboard"></i>式をする予定の日時を入力して、「フォトなび」予約を入れてください。
                        </div>




                         <div class="form-group">

                            <div class=row">

                                <div class="col-xs-12">
                                    
                                <p>
                                    <span class="datepicker"><input type="text" name="symd" style="width:100px;" /><span class="add-on"><i class="fa fa-calendar" style="cursor:pointer;"></i></span></span>

                                    <i class="fa fa-clock-o" style="margin:0 0 0 5px;"></i>
                                    <select id="stimhSelect"  name="stimh">
                                        <option>00</option>
                                        <option>01</option>
                                        <option>02</option>
                                        <option>03</option>
                                        <option>04</option>
                                        <option>05</option>
                                        <option>06</option>
                                        <option>07</option>
                                        <option>08</option>
                                        <option>09</option>
                                        <option>10</option>
                                        <option>11</option>
                                        <option>12</option>
                                        <option>13</option>
                                        <option>14</option>
                                        <option>15</option>
                                        <option>16</option>
                                        <option>17</option>
                                        <option>18</option>
                                        <option>19</option>
                                        <option>20</option>
                                        <option>21</option>
                                        <option>22</option>
                                        <option>23</option>
                                    </select>時
                                    
                                    <select id="stimmSelect"  name="stimm">
                                        <option>00</option>
                                        <option>10</option>
                                        <option>20</option>
                                        <option>30</option>
                                        <option>40</option>
                                        <option>50</option>
                                    </select>分
                                    
                                    から
                                
                                    <i class="fa fa-clock-o" style="margin:0 0 0 5px;"></i>
                                    <select id="etimhSelect"  name="etimh">
                                        <option>00</option>
                                        <option>01</option>
                                        <option>02</option>
                                        <option>03</option>
                                        <option>04</option>
                                        <option>05</option>
                                        <option>06</option>
                                        <option>07</option>
                                        <option>08</option>
                                        <option>09</option>
                                        <option>10</option>
                                        <option>11</option>
                                        <option>12</option>
                                        <option>13</option>
                                        <option>14</option>
                                        <option>15</option>
                                        <option>16</option>
                                        <option>17</option>
                                        <option>18</option>
                                        <option>19</option>
                                        <option>20</option>
                                        <option>21</option>
                                        <option>22</option>
                                        <option>23</option>
                                    </select>時
                                    
                                    <select id="etimmSelect"  name="etimm">
                                        <option>00</option>
                                        <option>10</option>
                                        <option>20</option>
                                        <option>30</option>
                                        <option>40</option>
                                        <option>50</option>
                                    </select>分
                                    まで
                                </p>
                                
                                </div><!-- /. col-xs-12 -->




                                <div class="col-xs-6">

                                        <div class="form-group">
                                            <label>式場名</label>
                                            <input class="form-control" placeholder="式場名" name="Helpnamesei"  value="<?PHP echo $Helpnamesei ?>">
                                        </div>
                                        <div class="form-group">
                                            <label>両家名</label>
                                            <input class="form-control" placeholder="両家名" name="Helpnamemei"  value="<?PHP echo $Helpnamemei ?>">
                                        </div>

                                        <div class="form-group">
                                            <label>フォトスクリーン ログインＩＤ</label>
                                            <input class="form-control" placeholder="loginid" name="LoginID"  value="<?PHP echo $HelploginID ?>">
                                        </div>
                                        <div class="form-group">
                                            <label>フォトスクリーン パスワード</label>
                                            <input class="form-control" placeholder="1234" name="Pass"  value="<?PHP echo $Helppass ?>">
                                        </div>

<!--

					<div class="form-group">
						<label>氏名（姓） カナ</label>
						<input class="form-control" placeholder="ヤマダ" name="Helpnameseikana"  value="<?PHP echo $Helpnameseikana ?>">
					</div>
					<div class="form-group">
						<label>氏名（名） カナ</label>
						<input class="form-control" placeholder="タロウ" name="Helpnamemeikana"  value="<?PHP echo $Helpnamemeikana ?>">
					</div>


					<div class="form-group">
						<label>連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="Helpjtelno"  value="<?PHP echo $Helpjtelno ?>">
					</div>
					<div class="form-group">
						<label>携帯連絡先電話</label>
						<input class="form-control" placeholder="0120-000-0000" name="Helphtelno"  value="<?PHP echo $Helphtelno ?>">
					</div>
					<div class="form-group">
						<label>メールアドレス</label>
						<input class="form-control" placeholder="email@exmple.net" name="Helpemail"  value="<?PHP echo $Helpemail ?>">
					</div>
					<div class="form-group">
						<label>郵便番号<i class="fa fa-search fa-lg" onClick="AjaxZip2.zip2addr('Helpzip','Helpadr1','Helpadr2');" style="cursor:pointer;"></i></label>
						<input class="form-control" placeholder="811-0000" name="Helpzip"  value="<?PHP echo $Helpzip ?>">
					</div>
					<div class="form-group">
						<label>都道府県</label>
						<input class="form-control" placeholder="茨城県" name="Helpadr1" value="<?PHP echo $Helpadr1 ?>">
					</div>
					<div class="form-group">
						<label>市町村郡 村区</label>
						<input class="form-control" placeholder="茨城市西区3" name="Helpadr2" value="<?PHP echo $Helpadr2 ?>">
					</div>
					<div class="form-group">
						<label>番地</label>
						<input class="form-control" placeholder="4-2" name="Helpadr3" value="<?PHP echo $Helpadr3 ?>">
					</div>


					<div class="form-group">
						<label>単価 ※半角数字のみ、カンマなし</label>
						<input class="form-control" placeholder="1500" name="Paymenthour" value="<?PHP echo $Paymenthour ?>">
					</div>

-->

                                        <button type="button" class="btn btn-info" onClick=doIt('dsp_centerhelpregok','AINS') ><i class="fa fa-save fa-lg"></i>登録</button>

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
