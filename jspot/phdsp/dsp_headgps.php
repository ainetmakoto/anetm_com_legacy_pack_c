<!doctype html>
<html>
<head>
<meta charset="Shift-JIS">
<title>Easy to Find</title>
<meta name="viewport" content="width=device-width, initial-scale=1, minimum-scale=1, maximum-scale=2, user-scalable=yes">

<link rel="stylesheet" type="text/css" href="css/import.css" media="all" />
<link rel="stylesheet" type="text/css" href="css/font_style.css" media="all" />
<link rel="stylesheet" href="mmenu/jquery.mmenu.all.css" />
<link rel="stylesheet" href="mmenu/mmenu_base.css" />

    <!-- Bootstrap Core CSS -->
    <!-- <link href="css/bootstrap.min.css" rel="stylesheet"> -->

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
    
    <!-- apple touch icon -->
    <link href="img/page/appli_icon.png.png" rel="apple-touch-icon-precomposed" />
    
    <!-- user CSS -->
    <link href="css/style.css" rel="stylesheet">

    <!-- Accordion 2017/11/19-->
    <link href="css/ereamenu_base.css" rel="stylesheet" type="text/css"> 
      
    <!-- Accordion 2017/11/19-->
    <link href="css/googlemap.css" rel="stylesheet" type="text/css"> 

    <!-- HTML5 Shim and Respond.js IE8 support of HTML5 elements and media queries -->
    <!-- WARNING: Respond.js doesn't work if you view the page via file:// -->
    <!--[if lt IE 9]>
        <script src="https://oss.maxcdn.com/libs/html5shiv/3.7.0/html5shiv.js"></script>
        <script src="https://oss.maxcdn.com/libs/respond.js/1.4.2/respond.min.js"></script>
    <![endif]-->


    <!-- スタイルシートの読み込み 20171114-->
    <link href="css/accordion-designed.css" rel="stylesheet">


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
    
    <!-- Custom JavaScript -->
    <script src="js/scripts.js"></script>

    <!-- Accordion JavaScript 20171114 -->
    <!-- <script src="js/accordion.js"></script> -->

    <style>
      /* Always set the map height explicitly to define the size of the div
       * element that contains the map. */
      #map {
        height: 100%;
      }
      #outline {
        height: 100%;
      }
      /* Optional: Makes the sample page fill the window. */
      html, body {
        height: 100%;
        margin: 0;
        padding: 0;
      }
    </style>

</head>

<?PHP

require("$PCMOJPATH/phdsp/chk_yymd.php");

?>

<body>
<div id="outline">

<!--global_menu-->
	<!--/header-->
    <header id="header">
    <a class="menu-btn" href="#menu"></a>
    <a class="tooltip-btn" href="#tooltip"><div class="tooltip-btn_in"><span class="month"><?PHP echo $yymdmon ?></span><br><span class="day"><?PHP echo $yymdday ?></span></div></a>
    </header>
    <!--/header-->
    
    <!--/nav-->
    <nav id="menu">
    <ul>
        <a href="#" class="close">×</a><br clear="all">
        <li><a href="m.php?sc=dsp_top&yymd=<?PHP echo $yymd ?>">Top</a></li>
        <li>
        <span>お知らせ</span>
            <ul>
            <li><a href="#">NEWS1</a></li>
            <li><a href="#">NEWS2</a></li>
            <li><a href="#">NEWS3</a></li>
            </ul>
        </li>
        <li>
        <a href="#">Pick Up Event</a>
            <ul>
            <li><a href="#">Event1</a></li>
            <li><a href="#">Event2</a></li>
            <li><a href="#">Event3</a></li>
            </ul>
        </li>
        <li><a href="#">人気ホテル</a></li>
        <li><a href="#">ホットディール(準備中)</a></li>
        <br>
        <br>
        <li><a href="#">全てのホテルへ(準備中)</a></li>
    </ul>
    </nav>
    <!--/nav-->

    <!--/tooltip-->
    <div id="tooltip">
        <div>
            <div>
                <a href="#" class="close">×</a>
                カレンダー表示部分
<?php
require("$PCMOJPATH/phdsp/dsp_calender.php");
?>
          </div>
        </div>
    </div>
    <!--/tooltip-->

