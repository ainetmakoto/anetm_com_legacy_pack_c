<?php

/// 唐津くんち！曳山ナビ！ 

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //Gps Recorder X のサイトＩＤ
$sspcd='00073194402';  //Reversi Plus のサイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_gps.png';

$sscname='karatsukunchi';  //唐津くんち！曳山ナビ！ のサブphp

//$appsuisyokisyu = '推奨機種:Android 1.6以上';
//$appsuisyokisyu = '推奨機種:Android 2.1以上';
$appsuisyokisyu = '推奨機種:Android 4.0.3以上';
//$appkakaku = '販売金額：(税込み \\105)';
//$appkakaku = '販売金額：(税込み \\110)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)
$appkakaku = '販売金額：(無料)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

//$appver = 'バージョン:2.5';  //apkファイルのバージョン
//$appver = 'バージョン:4.1.4';  //apkファイルのバージョン
$appver = 'バージョン:3.3';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
//$appspric = '110';  //docomo sp mode は値下げ
$appspric = '0';  //docomo sp mode は値下げ
$appsdspstr1 = '唐津くんち！曳山ナビ！ は、ダウンロード出来ます。';
$appsdspstr2 = 'ダウンロード実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'YamaNavi.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='唐津くんち！曳山ナビ！ <br />';
$appmarkethtml='market://details?id=com.anetm.www.YamaNavi';

//iPhone add 20130920
$appstorehtml='http://itunes.apple.com/jp/app/yamanavi/id398891445?ls=1&mt=8';
$appstoreappver = 'バージョン:3.4';  //apkファイルのバージョン
$appstoresuisyokisyu = '推奨機種:iPhone/iPad 両方に対応しています。iOS 5.1以上';
$appstorekakaku = '販売金額：(無料)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$apptitkeimg ='../../karakunnavi/images/yamanavi_512.png';

$appdtlhtml='';
$appdtlhtml .= "唐津くんち！限定版 YamaNavi(曳山ナビ)は、iPhone,iPad で現在の曳山の居所を簡易的に知るナビゲーションアプリです。<br>\n";
$appdtlhtml .= "本アプリでは巡行スケジュールによって時刻毎に曳山の推定位置を特定しています。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "また、自身の現在位置をGPSで取得して、推定される曳山位置との距離、また曳山通過点までの距離を知る事が出来ます。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "唐津くんちは、「11月2日、11月3日、11月4日」の３日間、佐賀県唐津市で行われる、秋季例大祭です。<br>\n";
$appdtlhtml .= "祭り期間中の人出は延べ50万人を超える（唐津市の統計による）。<br>\n";
$appdtlhtml .= "昭和55年（1980年）には「唐津くんちの曳山行事」が国の重要無形民俗文化財に指定された。<br>\n";
$appdtlhtml .= "世界的にも類を見ない豪華な漆の工芸品の曳山は、現代の制作費に換算すると1～2億円に上るといわれ、九州はおろか世界でも大きな注目を集めている。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "本アプリは、位置情報確認時は、GPSを使います。<br>\n";
$appdtlhtml .= "電波が届く場所でお使い頂く事で能力を発揮します。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "本アプリケーションは、佐賀県唐津市において、「11月2日、11月3日、11月4日」の３日間限定で活躍するアプリケーションです。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "コンビニ情報を追加しました。<br>\n";
$appdtlhtml .= "セブンイレブン、ローソン、ファミリーマートを検索できます。<br>\n";
$appdtlhtml .= "土産情報を追加しました。<br>\n";
$appdtlhtml .= "ふるさと会館アルピノ、など検索できます。<br>\n";
$appdtlhtml .= "お食事処情報、トイレ情報、駐車場情報、観光情報、宿泊ホテル、旅館処情報を追加しました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "曳山歴史情報を追加しました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "曳山囃子を同梱してます。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "各１４台の曳山情報を追加しました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "唐津神社の神祭と曳山に関する抄録のリンクを追加しました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "各曳山の推定位置情報を確認できるようにしました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "曳山巡行のデモ巡行機能を追加しました。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "１１月２日、３日、４日の「本番」に備えて、事前に巡行路を把握できます。 <br>\n";


 
$appdtlhtml .= "\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-132737.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-132818.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-132850.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-132954.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-133013.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../karakunnavi/androidimg/device-2013-10-23-133048.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
