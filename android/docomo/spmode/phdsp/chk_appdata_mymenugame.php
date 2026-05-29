<?php

/// Gps Recorder X 

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //Gps Recorder X のサイトＩＤ
//$sspcd='00073194402';  //Reversi Plus のサイトＩＤ 試験のためダミー(サイトＩＤは共通)
$sspcd='00073265802';  //試験用サイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_games.png';

$sscname='mymenugame';  //Gps Recorder X のサブphp

$appsuisyokisyu = '';
//$appkakaku = '販売金額：(税込み \\105)';
$appkakaku = '(無料)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$appver = '';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '0';  //docomo sp mode は値下げ
$appsdspstr1 = 'マイメニューを登録します。';
$appsdspstr2 = 'マイメニューを登録するとアプリ更新情報にすばやくアクセスできます。';

$appapk = 'mymenu.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='アプリいれちゃおっ！（ＧＡＭＥ）<br />';
$appmarkethtml='';

$apptitkeimg ='images/android_apr_icon72e.png';

$appdtlhtml='';
$appdtlhtml .= "アプリをご購入の際には、マイメニューへの登録が必要です。<br />\n";
$appdtlhtml .= "<br />\n";


 
$appdtlhtml .= "\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
//$appscrhtml .= "スクリーンショット<br />\n";
//$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/gps_s1.png\" border=\"0\" width=\"320\"><br />\n";
//$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/s45.png\" border=\"0\" width=\"320\"><br />\n";
//$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/s6.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
