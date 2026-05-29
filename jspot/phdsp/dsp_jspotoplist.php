<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>

<?PHP
//指定されたIDを検索して情報を表示する

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_HOTELOP_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_HOTELOP_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

	//$PistrHOTEL_KHN_ID=$jspot_khn_ID;
        //
        //Offce_khn_id = Hotel_khn_id とします 
        //
	if (strlen($AC) == 10){
		$jspot_khn_ID=$AC;
	}

        $PistrKENSAK = "sts = '10' ";
        $PistrKENSAK .= " and jspot_khn_id = '$jspot_khn_ID' ";
        SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
	if ($intRet == 0){
	//該当なし
	}else{
	//該当あり

		$ref = mysql_fetch_array($sth);

       		$jspot_khn_id = $ref['jspot_khn_id'];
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


		$Tjspotname=COV_TAGSTR($jspotname);
		$Tjspotnamekana=COV_TAGSTR($jspotnamekana);
		$Tjspotjtelno=COV_TAGSTR($jspotjtelno);
		$Tjspothtelno=COV_TAGSTR($jspothtelno);

		$Adr = "〒".$jspotzip." "." ".$jspotadr1." ".$jspotadr2." ".$jspotadr3;
		$TAdr=COV_TAGSTR($Adr);

		$Adrzip = "〒".$jspotzip;
		$TAdrzip=COV_TAGSTR($Adrzip);
		$Adradr1 = $jspotadr1;
		$TAdradr1=COV_TAGSTR($Adradr1);
		$Adradr2 = $jspotadr2;
		$TAdradr2=COV_TAGSTR($Adradr2);
		$Adradr3 =$jspotadr3;
		$TAdradr3=COV_TAGSTR($Adradr3);

                $KyoRiyosu = 0;
                $KyoAkisu  = 0;
                $AsuRiyosu = 0;
                $AsuAkisu  = 0;
                $NigRiyosu = 0;
                $NigAkisu  = 0;
                $SakuJisu  = 0;



	}





?>


<!-- Contents Start -->
<script>
    //-----モーダル表示
    $(document).on('click','#btn_qr',function(){

        var center_hlp_id   = $(this).attr('center_hlp_id');
        //var item_kind = $(this).attr('item_kind');

        $.ajax({
            url: 'mm.php',
            type: 'POST',
            data: {
                    //act:'open_item',
                SC: 'ajax_officehelpqr',    
                AC: center_hlp_id
            },
            dataType: 'html',
            success: function( data ) {
                if( data.length > 0){

                    $('.modal').html( data );

                    //BootstrapDialog.show({
                    $('.modal').modal({
                      show: true
                    })
                }
            }
        });
    });
</script>

<div class="modal fade"></div><!-- /.modal -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h3 class="page-header"><i class="fa fa-users"></i>ホテルフロントオペレータ管理 ＞ ホテルフロントオペレータ一覧</h3>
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

            <div class="form-group">
            <button type="button" class="btn btn-primary" onClick=doIt('dsp_jspotopreg','')><i class="fa fa-user-plus"></i>ホテルフロントオペレータ 新規登録</button>
            </div>

            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        
                        <div class="panel-heading">
                            ホテルフロントオペレータ一覧画面
                        </div>

                        <div class="panel-body">
                            
                            <form role="form" action="mmCenter.php" method=POST name=Form>
                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_jspotoplist" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=CENTER_HLP_ID value="<?PHP echo $Center_hlp_ID ?>" >
                            <input type="hidden" name=ORDER_KHN_ID value="<?PHP echo $Order_khn_ID ?>" >
                            <input type="hidden" name=jspot_khn_id value="<?PHP echo $jspot_khn_id ?>" >
                            </form>
                            
<?PHP require_once "phdsp/table_jspotoplist.php";?>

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
