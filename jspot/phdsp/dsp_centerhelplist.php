<?PHP require_once "pageHeadCenter.php";?>
<?PHP require_once "pageNavigationCenter.php";?>


<!-- Contents Start -->
<script>
    //-----ÉÇÅ[É_Éãï\é¶
    $(document).on('click','#btn_qr',function(){

        var center_hlp_id   = $(this).attr('center_hlp_id');
        //var item_kind = $(this).attr('item_kind');

        $.ajax({
            url: 'mmCenter.php',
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
                    <h3 class="page-header"><i class="fa fa-users"></i>ä«óùâÊñ </h3>
                    <?PHP if(strlen($Syorimsg)!=0):?>
                    <div class="alert alert-warning alert-dismissable">
                    <button type="button" class="close" data-dismiss="alert" aria-hidden="true">Å~</button>
                    <?PHP echo $Syorimsg ?>
                    </div> 
                    <?PHP endif;?>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

            <div class="form-group">
            <!-- <button type="button" class="btn btn-primary" onClick=doIt('dsp_centerhelpreg','')><i class="fa fa-user-plus"></i>Ç®ãqól êVãKìoò^</button> -->
            </div>

            <div class="row">
                <div class="col-lg-12">
                    <div class="panel panel-default">
                        
                        <div class="panel-heading">
                            <!-- Ç®ãqólàÍóóâÊñ  -->
                        </div>

                        <div class="panel-body">
                            
                            <form role="form" action="mmCenter.php" method=POST name=Form>
                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_centerhelplist" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=CENTER_HLP_ID value="<?PHP echo $Center_hlp_ID ?>" >
                            <input type="hidden" name=ORDER_KHN_ID value="<?PHP echo $Order_khn_ID ?>" >
                            </form>
                            
<?PHP //require_once "phdsp/table_centerhelplist.php"; 
?>
ä«óùâÊñ ç∂ÉÅÉjÉÖÅ[ÇÇ®ëIÇ—Ç≠ÇæÇ≥Ç¢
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
