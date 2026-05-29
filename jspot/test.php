<!DOCTYPE html>
<html lang="ja">

<head>

    <meta charset="Shift-JIS">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">

    <title>フォトなげ：フォトショット・ブライダル　本部コントロールパネル</title>

    <!-- Bootstrap Core CSS -->
    <link href="css/bootstrap.min.css" rel="stylesheet">

    <!-- MetisMenu CSS -->
    <link href="css/plugins/metisMenu/metisMenu.min.css" rel="stylesheet">

    <!-- DataTables CSS -->
    <link href="css/plugins/dataTables.bootstrap.css" rel="stylesheet">

    <!-- Timeline CSS -->
    <link href="css/plugins/timeline.css" rel="stylesheet">
	
    <!-- DatetimePicker CSS -->
    <link rel="stylesheet" type="text/css" href="js/bootstrap-datetimepicker/bootstrap-datetimepicker.min.css">

    <!-- Custom CSS -->
    <link href="css/sb-admin-2.css" rel="stylesheet">
    
    <!-- Morris Charts CSS -->
    <!--<link href="css/plugins/morris.css" rel="stylesheet">-->

    <!-- Custom Fonts -->
    <link href="font-awesome-4.3.0/css/font-awesome.min.css" rel="stylesheet" type="text/css">



    <!-- fallback.css CSS -->
    <link href="css/fallback.css" rel="stylesheet">


    
    <!-- apple touch icon -->
    <link href="img/page/appli_icon.png.png" rel="apple-touch-icon-precomposed" />
    
    <!-- user CSS -->
    <link href="css/style.css" rel="stylesheet">

    <!-- HTML5 Shim and Respond.js IE8 support of HTML5 elements and media queries -->
    <!-- WARNING: Respond.js doesn't work if you view the page via file:// -->
    <!--[if lt IE 9]>
        <script src="https://oss.maxcdn.com/libs/html5shiv/3.7.0/html5shiv.js"></script>
        <script src="https://oss.maxcdn.com/libs/respond.js/1.4.2/respond.min.js"></script>
    <![endif]-->

    <!-- jQuery Version 1.11.0 -->
    <script src="js/jquery-1.11.0.js"></script>

    <!-- Bootstrap Core JavaScript -->
    <script src="js/bootstrap.min.js"></script>

    <!-- Metis Menu Plugin JavaScript -->
    <script src="js/plugins/metisMenu/metisMenu.min.js"></script>

    <!-- DataTables JavaScript -->
    <script src="js/plugins/dataTables/jquery.dataTables.js"></script>
    <script src="js/plugins/dataTables/dataTables.bootstrap.js"></script>

    <!-- Morris Charts JavaScript -->
    <!--<script src="js/plugins/morris/raphael.min.js"></script>-->
    <!--<script src="js/plugins/morris/morris.min.js"></script>-->
    <!--<script src="js/plugins/morris/morris-data.js"></script>-->
	
    <!-- DatetimePicker JavaScript -->
    <script src="js/bootstrap-datetimepicker/bootstrap-datetimepicker.min.js"></script>
    <script src="js/bootstrap-datetimepicker/bootstrap-datetimepicker-ja.js"></script>
    
    <!-- Custom Theme JavaScript -->
    <script src="js/sb-admin-2.js"></script>
    
    <!-- ajax2zip -->
	<script src="/js/ajaxzip2/ajaxzip2.js" charset="UTF-8"></script>
    <script>AjaxZip2.JSONDATA = '/js/ajaxzip2/data';</script>

    <!-- Custom JavaScript -->
    <script src="js/scripts.js"></script>

</head>

<body>

    <div id="wrapper">
<!-- Contents Start -->

        <div id="page-wrapper">
            <div class="row">
                <div class="col-lg-12">
                    <h3 class="page-header"><i class="fa fa-user"></i><?PHP echo $THelpname; ?>さんの勤務不可設定 １回のみ（日時指定）の登録</h3>
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->

            <div class="form-group">
                <label><i class="fa fa-times-circle"></i>勤務不可 １回のみ（日時指定）を登録します。</label>
            </div>
 
            <div class="row">
                <div class="col-lg-12">
                    
                    <form role="form" action="mm.php" method=POST name=Form>
                    
                    <div class="panel panel-default">
                        
                        <div class="panel-heading">
                            <i class="fa fa-times-circle"></i>勤務不可 今回のみ（日時指定）登録変更画面
                        </div>
                        <div class="panel-body">
                            
                        <div class="row">

                            <input type="hidden" name=AC value="" >
                            <input type="hidden" name=SC value="dsp_helpfuka" >

                            <input type="hidden" name=CENTER_KHN_ID value="<?PHP echo $Center_khn_ID ?>" >
                            <input type="hidden" name=OFFICE_KHN_ID value="<?PHP echo $Office_khn_ID ?>" >
                            <input type="hidden" name=HELP_KHN_ID value="<?PHP echo $Help_khn_ID ?>" >
                            <input type="hidden" name=HELP_NWM_ID value="<?PHP echo $Help_nwm_ID ?>" >
                            <input type="hidden" name=HELP_NWS_ID value="<?PHP echo $Help_nws_ID ?>" >


                            <div class="panel-body">

                            <div class="form-group">
                                <label>勤務不可の日時範囲</label>
                                
                                <div class=row">
                                    <div class="col-xs-12">

                                    <p>
                                        <span class="datepicker"><input type="text" name="symd" style="width:100px;" /><span class="add-on"><i class="fa fa-calendar" style="cursor:pointer;" title="カレンダー表示"></i></span></span>   

                                        <i class="fa fa-clock-o" style="margin-left:5px;"></i>
                                        <select id="stimSelect" name="stim" style="width:80px;" >
                                            <option>00:00</option>
                                            <option>01:00</option>
                                            <option>02:00</option>
                                            <option>03:00</option>
                                            <option>04:00</option>
                                            <option>05:00</option>
                                            <option>06:00</option>
                                            <option>07:00</option>
                                            <option>08:00</option>
                                            <option selected>09:00</option>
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
                                    から


                                        <span class="datepicker"><input type="text" name="eymd" style="width:100px;" /><span class="add-on"><i class="fa fa-calendar" style="cursor:pointer;" title="カレンダー表示"></i></span></span>

                                        <i class="fa fa-clock-o" style="margin-left:5px;"></i>
                                        <select id="etimSelect" name="etim" style="width:80px;" >
                                            <option>00:59</option>
                                            <option>01:59</option>
                                            <option>02:59</option>
                                            <option>03:59</option>
                                            <option>04:59</option>
                                            <option>05:59</option>
                                            <option>06:59</option>
                                            <option>07:59</option>
                                            <option>08:59</option>
                                            <option>09:59</option>
                                            <option>10:59</option>
                                            <option>11:59</option>
                                            <option>12:59</option>
                                            <option>13:59</option>
                                            <option>14:59</option>
                                            <option>15:59</option>
                                            <option>16:59</option>
                                            <option>17:59</option>
                                            <option selected>18:59</option>
                                            <option>19:59</option>
                                            <option>20:59</option>
                                            <option>21:59</option>
                                            <option>22:59</option>
                                            <option>23:59</option>
                                        </select>     
                                    まで
                                    <button type="button" class="btn btn-primary" onClick=doIt('dsp_helporder','AY')>期間指定</button>
                                    </p>
                        </div>
                        <!-- /. col-xs-12 -->
                    </div>
                    <!-- /.row -->

                            </div>
                            <!-- /. form-group -->
                            
                            </div>
                            <!-- /.panel-body -->                            
                            
                            <div class="panel-footer">
                            
                            <div class="col-xs-6">
                                <button type="button" class="btn btn-info" onClick=doIt('dsp_helpfukanwsregok','AINS') ><i class="fa fa-plus-square"></i>登録</button>
                                &nbsp;&nbsp;&nbsp;
                                <button type="button" class="btn btn-danger" onClick=doIt('dsp_helpfukanwsregok','ADEL') ><i class="fa fa-minus-square"></i>削除</button>
                            </div>

                            </div>
                            <!-- /.panel-footer -->

                            

                            </div>
                            <!-- /.row (nested) -->
                        </div>
                        <!-- /.panel-body -->
                    </div>
                    <!-- /.panel -->
                    
                    </form>
                    
                </div>
                <!-- /.col-lg-12 -->
            </div>
            <!-- /.row -->
        </div>
        <!-- /#page-wrapper -->

    </div>
    <!-- /#wrapper -->

</body>

</html>
