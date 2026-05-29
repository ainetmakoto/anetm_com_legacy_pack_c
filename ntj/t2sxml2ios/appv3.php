<?php

$htmlbody='';
$htmlbodylist='';
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv3/*.ipa /home/homepage/public_html/ntj/ios/app/");
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv3/*.plist /home/homepage/public_html/ntj/ios/app/");
system ("/bin/cp -pf /home/homepage/public_html/ntj/ios/appv3/*.php /home/homepage/public_html/ntj/t2sxml2ios/phdsp/");

$htmldatas = 'OK V3';

echo $htmldatas ;


?>
