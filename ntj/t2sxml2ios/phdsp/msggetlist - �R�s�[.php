<?php
//sc=dsp_devicespec
//メッセージ取得


$htmlbody .= "<data>";
$htmlbody .= "<ret>ok</ret>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>10</messageid>";
$htmlbody .= "<attr>1</attr>";
$htmlbody .= "<subject>限定企画！</subject>";
$htmlbody .= "<body>有力な情報をお届け！\nこれは見逃せません！</body>";
$htmlbody .= "<contentnum></contentnum>";
$htmlbody .= "<limit></limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>20</messageid>";
$htmlbody .= "<attr>2</attr>";
$htmlbody .= "<subject>セキュリティは万全に！</subject>";
$htmlbody .= "<body>ウィルス対策を行ってください。おすすめはマカピー！</body>";
$htmlbody .= "<contentnum></contentnum>";
$htmlbody .= "<limit></limit>";
$htmlbody .= "</message>";
$htmlbody .= "<message>";
$htmlbody .= "<messageid>30</messageid>";
$htmlbody .= "<attr>3</attr>";
$htmlbody .= "<subject>あのアプリが更新された！</subject>";
$htmlbody .= "<body>更新情報があります。ここから最新をゲットしてね。</body>";
$htmlbody .= "<contentnum>02</contentnum>";
$htmlbody .= "<limit></limit>";
$htmlbody .= "</message>";


//指示書を追加
//$htmlbody .= "<order>";
//$htmlbody .= "<command>upapplist</command>";
//$htmlbody .= "<object1></object1>";
//$htmlbody .= "<object2></object2>";
//$htmlbody .= "<from></from>";
//$htmlbody .= "<to></to>";
//$htmlbody .= "<span></span>";
//$htmlbody .= "<freq></freq>";
//$htmlbody .= "</order>";



$htmlbody .= "</data>";



$htmldatas = '';


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
