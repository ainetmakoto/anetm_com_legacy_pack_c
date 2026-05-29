<?php 
session_start();
//DB接続
require_once("../db.php");
$sql = "SELECT * FROM jspot_db order by id DESC LIMIT 0 , 5"; // SQL文

$url_id = mb_convert_encoding($_GET[id],"UTF-8","auto");
$sql = "SELECT * FROM jspot_db order by id DESC LIMIT 0 , 5"; // SQL文
//$sql_place_ranking= "SELECT * FROM place order by access_count DESC LIMIT 0 , 5";
$sql_place = "SELECT * FROM place order by id DESC LIMIT 0 , 2";


$rs = mysql_query($sql,$db);
$num = mysql_num_fields($rs);
$rs_place = mysql_query($sql_place,$db); //最新の投稿
//$rs_place_ranking = mysql_query($sql,$db); //人気の投稿

$srv = "localhost"; // サーバー名
$id = "jspot"; // ユーザーID
$passwd = "real0039"; // パスワード
$dbn = "jspot"; // データベース名
$sql = "SELECT * FROM jspot_db order by id DESC "; // SQL文
//$sql = "SELECT name,subname,hp,tel,fax,pict,detail,address,kamoku, id FROM com "; // SQL文

$db = mysql_connect($srv,$id,$passwd);
mysql_select_db($dbn,$db);

if(!empty($_GET[search])) {
 $search = mb_convert_encoding(addslashes($_GET[search]),"UTF-8","auto");
 $where .= "`title` like '%$search%' or `city` LIKE '%$search%' or `add` LIKE '%$search%' or `tel` LIKE '%$search%' or `cat` LIKE '%$search%' or `body` LIKE '%$search%') and";
}

if(!empty($_GET[search1])) {
 $search1 = mb_convert_encoding(addslashes($_GET[search1]),"UTF-8","auto");
 $where .= "`city` LIKE '%$search1%' and ";
}
 //print "配列の要素数 " . $where . "</br>" ;
if(!empty($where)) {
 $where = substr($where, 0, -5);
 $where = "WHERE " . $where;
}

$sql .= $where;

$rs_row = mysql_query($sql,$db);
//print "SQLの実行結果の行数 " . mysql_num_rows($rs_row) . "</br>" ;

//print $_GET[search1];

if($_GET[i]=="") {$i = 0;}

$sql .= " LIMIT " . $_GET[i] * 5 . ",5";
$rs = mysql_query($sql,$db);

?>

<!doctype html>
<html>
<head>
<meta charset="UTF-8">
<title>Easy to Find</title>
<meta name="viewport" content="width=device-width, initial-scale=1, minimum-scale=1, maximum-scale=2, user-scalable=yes">
<link rel="stylesheet" type="text/css" href="css/import.css" media="all" />
<link rel="stylesheet" type="text/css" href="css/font_style.css" media="all" />
<script src="http://ajax.googleapis.com/ajax/libs/jquery/1.10.2/jquery.min.js"></script>
<link rel="stylesheet" href="mmenu/jquery.mmenu.all.css" />
<link rel="stylesheet" href="mmenu/mmenu_base.css" />
</head>

<body>
<div id="outline">
<!--global_menu-->
	<!--/header-->
    <header id="header">
    <a class="menu-btn" href="#menu"></a>
    <a class="tooltip-btn" href="#tooltip"><div class="tooltip-btn_in"><span class="month">Aug</span><br><span class="day">31</span></div></a>
    </header>
    <!--/header-->
    
    <!--/nav-->
    <nav id="menu">
    <ul>
        <a href="#" class="close">×</a><br clear="all">
        <li><a href="./">Top</a></li>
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
          </div>
        </div>
    </div>
    <!--/tooltip-->
<!--global_menu-->    
<div id="container">
    <section>
        <article>
            <h1>HAYAMA HOTELS</h1>
            <div id="search_box" class="clearfix">
            <img src="img/common/gps_search.jpg" width="100%" alt=""/>
                <div id="area_box"><img src="img/common/area_search.jpg" width="100%" alt=""/></div>
                <div id="keyword_box">キーワード検索：<br>
                <form action="#" method="post">
                    <input type="text" name="name" id="name" value="" placeholder="キーワード検索" />
                    <input class="submit" type="submit" name="submit" value="">
                </form>
                </div>
            </div>
        </article>
    </section>
</div><!--container_end-->
    
    <!-- HOTEL-LIST -->
    <?php
    while( $row = mysql_fetch_array( $rs) ){
        print'
    <section>
    	<article>
        	<div id="h_title"><h1>' . $row[jspotname] . '</h1><h2>[' . $row[jspotarea] . ']</h2></div>
            <div id="container">
                <div class="clearfix">
                <div id="h_pict"><img src="img/jspot_img/' . $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>
				<div id="h_status">空室状況：</div>
                <div id="h_status"></div>
				</div>
                <div id="h_add">〒' . $row[jspotzip] . ' ' . $row[jspotadr1] . '</div>
                <div id="h_tel">TEL : ' . $row[jspotjtelno] . '</div>
            </div>
        </article>
    </section>'
    ;
    }
    ?>
    <!-- HOTEL-LIST -->
    					<!--pager--->
						<?PHP
						if( $_GET[i] == 0 ){
						if(mysql_num_rows($rs_row) == 0){
							print "該当しません";
						}elseif(mysql_num_rows($rs_row) < 6){
							print "<p align='center' class='mb30'>1 ～ " . mysql_num_rows($rs_row) . " 位表示 ／ ";
						}else{
							print "<p align='center' class='mb30'>1 ～ 5 位表示";
							print " ／ ";
						}
						}elseif(mysql_num_rows($rs_row) < ($_GET[i]+1)*5){
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " ～ " . mysql_num_rows($rs_row)  . " 位表示 ";
						print " ／ ";
						}else{
						print '<p align="center" class="mb30">';
						print ($_GET[i]*5+1) . " ～ " . ($_GET[i]*5+5) . " 位表示 
						";
						
							print " ／ ";
						}
						print mysql_num_rows($rs_row) . "位中</p>";
						
						print '
						<p align="center">';
						if(mysql_num_rows($rs_row) > 5) { //レコードが6件以上あるか
						if($_GET[i] >= 1) {
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . ($_GET[i]-1) ;
						print '" class="pager">';
						print '<<  --';
						print '</a>';
						print ' ';
						print '  ';	
						}
						if($_GET[i] < 5){ //25件目まで移動しない
						$i = 0;
						}elseif($_GET[i]+5 > ceil(mysql_num_rows($rs_row) / 5) ){ //残レコード数が25件？以下
						$i = ceil(mysql_num_rows($rs_row) / 5) - 10;
						}else{
						$i = $_GET[i] - 5; //25件目以降
						}
						if(mysql_num_rows($rs_row) >= 50){ //レコードが50件以上ある場合
						$int = 10;
						}else{
						$int = ceil(mysql_num_rows($rs_row)/5);
						}
						for($num = 0 ; $num < $int ; $num+=1){
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . $i ;
						print '" ';
						if($_GET[i]+1 == $i+1){
							print 'class="pagers">';
						}else{
							print 'class="pager">';
						}
						print $i+1;
						print '</a>';
						print '  ';
						$i++;
						}
						if(mysql_num_rows($rs_row) > ($_GET[i]+1)*5) {
						print '<a href="';
						print "index.php?&search=" . $_GET[search] . "&search1=" . $_GET[search1] . "&i=" . ($_GET[i]+1) ;
						print '" class="pager">';
						print '--  >>';
						print '</a>';
						}
						}
						?>
					</p>
                    <!--pager--->
</div><!--container_end-->
<hr>
<footer>
	<div id="footer_bnr" class="clearfix">
    	<div id="bnr_box"><img src="img/common/bnr1.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr2.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr3.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr4.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr5.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr6.jpg" width="100%" alt=""/></div>
    </div>
    <div id="copy">
    &copy;EASY TO FIND
    </div>
</footer>

</div><!--outline_end-->
    
<script src="mmenu/jquery.mmenu.min.js"></script>
<script>
$(function() {
	$('#menu').mmenu({
		slidingSubmenus: false //入れ子のメニューをドロップダウン風にする
	});
});

$(function() {
	$('#tooltip').mmenu({
		classes: 'mm-light', //カラーテーマ変更
		position:'right', //右から開く
		zposition: 'next' //スライドさせる位置
	});
	$('a.close').click(function() {
		$(this).closest( '.mm-menu' ).trigger( 'close' );
	});
});

</script>
</body>
</html>