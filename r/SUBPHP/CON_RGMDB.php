<?php
function CON_RGMDB(){
	$link = mysql_connect("", "homepage", "mako")
		or die ("データベースに接続できませんでした");
	$database = mysql_select_db("rdb", $link);

        $hasil=mysql_query("SET NAMES sjis", $link);

	return $link;
}

?>
