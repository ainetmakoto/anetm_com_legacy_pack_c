<?php

$Data1 = file_get_contents("/home/homepage/public_html/ntj/T2appmk.apk"); 

$filename="T2appmk.apk";

//https://www.cloudappbase.com/application/index.php?type=app_android&sid=1001

$size = filesize( "/home/homepage/public_html/ntj/T2appmk.apk" );
header( "Content-Type: application/vnd.android.package-archive" );
header( "Content-disposition: attachment; filename=".$filename );
header( "Content-Length: $size" );
 
echo $Data1;

?>