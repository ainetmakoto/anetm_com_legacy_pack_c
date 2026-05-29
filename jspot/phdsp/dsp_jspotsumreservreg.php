<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

$strarry=explode("_",$AC);

$yymd = $strarry[0];
$svstype_khn_id = $strarry[1];
$svstime_khn_id = $strarry[2];

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));


	//ここで、ホテル  のサービス IDをチェックする
	$PistrORDERBY  = "";
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$jspot_khn_id."'";
	$PistrKENSAK .= "and svstype_khn_id = '".$svstype_khn_id."'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	$sthtype = $sth;
	if ($intRet == 0){
	//
             $svstypename  = "該当なし";
	     $svstypesuryo = 0;
	}else{
	//
             $row = mysql_fetch_array($sthtype);
             $svstypesuryo = $row['svstypesuryo'] ;
             $svstypename  = $row['svstypename'] ;
        }



/*
	//ここで、ホテル  のサービス IDをチェックする
	$PistrORDERBY  = "";
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$jspot_khn_id."'";
	$PistrKENSAK .= "and svstime_khn_id = '".$svstime_khn_id."'";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$sthtime = $sth;
	if ($intRet == 0){
	//
             $svstimename  = "該当なし";
             $svstimekbn   = "00" ;
             $svsdtl       = "";
             $svstimeprice = "" ;
             $chkintime    = "00:00" ;
	}else{
	//
             $row = mysql_fetch_array($sthtime);
             $svstimename  = $row['svstimename'] ;
             $svstimekbn   = $row['svstimekbn'] ;
             $svstimeprice = $row['svstimeprice'] ;
             $svsdtl       = $row['svsdtl'] ;
             $chkintime    = $row['chkintime'] ;
        }
*/


	$PistrORDERBY  = "  jspot_khn_id desc";
	$PistrORDERBY .= " ,reserv_khn_id desc";

        //$PistrKENSAK   = " sts='10' ";
	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
        //$PistrKENSAK   .= " and concat(nkyymd,nkytim) <= '$PistrENKYYMDTIME' ";
        $PistrKENSAK   .= " and user_khn_id <> '0000000000' ";
        $PistrKENSAK   .= " and svstype_khn_id = '$svstype_khn_id' ";
        //$PistrKENSAK   .= " and svstime_khn_id = '$svstime_khn_id' ";
        $PistrKENSAK   .= " and strymd = '$yymd' ";


	SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
	$okyaku = $intRet;



        //$PistrKENSAK   = " sts='10' ";
	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
        //$PistrKENSAK   .= " and concat(nkyymd,nkytim) <= '$PistrENKYYMDTIME' ";
        $PistrKENSAK   .= " and user_khn_id = '0000000000' ";
        $PistrKENSAK   .= " and svstype_khn_id = '$svstype_khn_id' ";
        //$PistrKENSAK   .= " and svstime_khn_id = '$svstime_khn_id' ";
        $PistrKENSAK   .= " and strymd = '$yymd' ";


	SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
	$kanri = $intRet;

	$allyoyaku=$okyaku+$kanri;

	$Tsvstypename=COV_TAGSTR($svstypename);
	$Tsvsdtl=COV_TAGSTR($svsdtl);
	$Tsvstimename=COV_TAGSTR($svstimename);




//可能範囲
$kanoumin = 0;
$kanoumax = $svstypesuryo - $okyaku ;

?>

<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h1 class="page-header">ホテル（ホテル予約）のサマリー登録</h1>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

                                      <div class="form-group">
                                            <label>こちらは、「ホテル」（ホテル管理確保数）登録画面になります。</label>
<!--
                                            <p class="form-control-static">下記のフォームをご入力の上、「登録」ボタンを押してください。</p>
-->
                                        </div>
 
            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            <?PHP echo $daystrnowfull ?>ホテル（ホテル予約） 管理確保数 登録変更画面
<h3>
<?PHP echo "タイプ".$Tsvstypename  ?>
</h3>
<h3>
<?PHP echo "お客様予約済み".$okyaku ." /部屋数:".$svstypesuryo ?>
</h3>

<br>
                        </div>
                        <div class="panel-body">
                            <div class="row">


                       <form role="form" action="mm.php" method=POST name=Form>
                       <input type="hidden" name=AC value="" >
                       <input type="hidden" name=SC value="dsp_jspotsumreservlist" >

                       <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                       <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                       <input type="hidden" name=HOTEL_KHN_ID value="<?PHP echo $jspot_khn_id ?>" >
                       <input type="hidden" name=SVSTYPE_KHN_ID value="<?PHP echo $svstype_khn_id ?>" >
                       <input type="hidden" name=SVSTIME_KHN_ID value="<?PHP echo $svstime_khn_id ?>" >
                       <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >

                                <div class="col-lg-6">


                                        <div class="form-group">
                                            <label>管理確保数</label>
                                            <input class="form-control" placeholder="" name="kanrisu"  value="<?PHP echo $kanri ?>">
現在の可能範囲は 
<?PHP echo "最小".$kanoumin ." /最大:".$kanoumax ?>

<br>
<br>
管理確保数の数を増やすと、空き部屋が減ります。
<br>
管理確保数の数を減らすと、空き部屋が増えます。
<br>
<br>
※操作日付 <?PHP echo $daystrnowfull ?> で、同じタイプの部屋を使用しているプランの部屋数も同時に変動します。
                                        </div>

                                        <button type="button" class="btn btn-info"  onClick=doIt('dsp_jspotsumreservregok','AOK')>登録</button>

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
