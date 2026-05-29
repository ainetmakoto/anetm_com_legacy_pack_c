<?php
//ƒZƒbƒVƒ‡ƒ“
//20190525        require_once("Common.php");
        session_start();

//20190725
require_once("/home/homepage/docomo/rp/lib5.6/Docomo.php");

use Docomo\Docomo;

$rpcnfpath="/home/homepage/docomo/rp/conf/rplib_androidtestem.conf";
$docomo = new Docomo($rpcnfpath);
//20190725

$authUrl = $docomo->getAuthorizationUrl();
//echo "verificationKey = ".$docomo->getVerificationKey()."<br/>";

header("HTTP/1.1 302 Moved Temporary");
header("Location: ".$authUrl);

?>