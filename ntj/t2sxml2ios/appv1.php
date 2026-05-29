<?php

$htmlbody='';
$htmlbodylist='';
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv1/*.ipa /home/homepage/public_html/ntj/ios/app/");
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv1/*.plist /home/homepage/public_html/ntj/ios/app/");
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv1/*.php /home/homepage/public_html/ntj/t2sxml2ios/phdsp/");

$htmldatas = 'OK V1';

echo $htmldatas ;


?>
