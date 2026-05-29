<?php

/// Gps Recorder X 

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //Gps Recorder X のサイトＩＤ
$sspcd='00073194402';  //Reversi Plus のサイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_gps.png';

$sscname='gpsrecorderx';  //Gps Recorder X のサブphp

//$appsuisyokisyu = '推奨機種:Android 1.6以上';
//$appsuisyokisyu = '推奨機種:Android 2.1以上';
$appsuisyokisyu = '推奨機種:Android 4.0.3以上';
//$appkakaku = '販売金額：(税込み \\105)';
$appkakaku = '販売金額：(税込み \\110)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

//$appver = 'バージョン:2.5';  //apkファイルのバージョン
//$appver = 'バージョン:4.1.4';  //apkファイルのバージョン
$appver = 'バージョン:6.0.1';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '110';  //docomo sp mode は値下げ
$appsdspstr1 = 'GPS Recorder X は、決済完了後ダウンロード出来ます。';
$appsdspstr2 = '購入実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'GPSRecorderX4.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='Gps Recorder X <br />';
$appmarkethtml='market://details?id=com.anetm.www.GPSRecorderX4';

//iPhone add 20130920
$appstorehtml='http://itunes.apple.com/jp/app/gps-recorder-x/id353482327?mt=8';
$appstoreappver = 'バージョン:7.5.0';  //apkファイルのバージョン
$appstoresuisyokisyu = '推奨機種:iPhone/iPad 両方に対応しています。iOS 5.1以上';
$appstorekakaku = '販売金額：(税込み \\85)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$apptitkeimg ='../../gpsrecorder/images/gpsrec_512512.jpg';

$appdtlhtml='';
$appdtlhtml .= "GPS Recorder X は、研究、仕事、ドライブ、探検など総合的な測定環境に対応した、レコーダーです。プレビュー機能も完備しています。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "多機能ですが、操作性はシンプルなので利用当初でも迷いなく使えます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "1.通常のＧＰＳ測定<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「測定精度」、「移動距離」、「測定時間」、「速度(m/s,km/h,kn)」、「高度」、「平均速度」、「最高速度」、「平均高度」、「最高高度」、の各種情報を記録できます。<br />\n";
$appdtlhtml .= "測定中は、開始点からの距離も常に確認できます。<br />\n";
$appdtlhtml .= "画面ロック機能で、誤作動を防止する機能も搭載しています。<br />\n";
$appdtlhtml .= "前回の測定記録からの「再開」も可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "測定をバックグラウンドで実行出来ます。バックグラウンド動作時は、バッテリーの保ちが大幅に向上します。<br />\n";
$appdtlhtml .= "(バックグラウンドにするためには、GPS計測を開始した直後に、実機のホームボタンを押してください。)<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "2.マップ<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「Google Map」 と連動されたマップでリアルタイムでも位置情報を確認できます。<br />\n";
$appdtlhtml .= "マップを見やすくするための「速度に合わせて拡大縮小する機能」や、常に移動範囲のすべてを１画面で確認できる「１画面機能」も搭載しています。<br />\n";
//$appdtlhtml .= "余計なボタンを隠して、全画面マップへの切り替えも簡単です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "目的地を設定すると、目的地までの距離と、方角、到着までに要する、所要時間が表示されます。<br />\n";
$appdtlhtml .= "目的地の検索は、住所、ショップ名、スペース区切りによるキーワード検索に対応しています。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "ナビゲーションに近い感覚で目的地を目指せます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "オリジナルで作成したオフラインマップにも対応して、オフラインマップ使用時は、３Ｇ回線も不要です。<br />\n";
$appdtlhtml .= "３Ｇ回線が届かない山や海からもご利用出来ます。<br />\n";
$appdtlhtml .= "ギャラリーから地図の画像を取得設定可能。<br />\n";
$appdtlhtml .= "メールから添付ファイルの kmz ファイルを取得して地図のインポートする事も可能。<br />\n";
$appdtlhtml .= "オフラインマップの自動切り替えスイッチを搭載。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= " <br />\n";
$appdtlhtml .= "3.書きメモ、音声メモ、カメラの３種類によるメモ機能を完備<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "取ったメモは、位置情報と完全に連動しています。<br />\n";
$appdtlhtml .= "記録された各メモのファイル名が、「日付時刻と位置情報」となっているため、ファイル単体でも判断が出来ます。<br />\n";
$appdtlhtml .= "メモの内容も、移動の軌跡に沿って、再確認する事が可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「書きメモ」「音声メモ」「カメラ」からのメモ情報も、位置情報を住所として確認出来ます。<br />\n";
$appdtlhtml .= "メールも、位置情報付きで個別に送信出来ます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "4.メモ機能の簡略化にこだわりました。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "出先から手軽にメモを楽しむために、「書きメモ」は、ワンタッチで記録できる機能も搭載。「音声メモ」は、録音の自動停止を秒数で設定出来ます。<br />\n";
//$appdtlhtml .= "出先から手軽にメモを楽しむために、「音声メモ」は、録音の自動停止を秒数で設定出来ます。<br />\n";
$appdtlhtml .= "なるべく自動に、そして手軽にメモライフをサポートします。お仕事へのご利用にも最適です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "5.プレビュー機能搭載<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "記録したデータは「プレビュー」でプレゼン式に再現したり、「GoogleMAP」 で再現する事が可能です。 <br />\n";
$appdtlhtml .= "「高度」「速度」「距離」のグラフ表示を搭載。測定中も、測定後も確認可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
//$appdtlhtml .= "6.「ECOモード」を搭載<br />\n";
//$appdtlhtml .= "<br />\n";
//$appdtlhtml .= "<br />\n";
//$appdtlhtml .= "フォアグラウンドでの動作中に、消費電力を抑えながら、連続稼動を実現する機能を搭載しています。<br />\n";
//$appdtlhtml .= "<br />\n";
//$appdtlhtml .= "<br />\n";
$appdtlhtml .= "6.設定により、さまざまな環境に対応<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "a) 研究、各種情報採取。<br />\n";
$appdtlhtml .= "b) 一日フルタイム、長時間の測定記録。<br />\n";
$appdtlhtml .= "c) 短時間の詳細な測定記録。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "各種設定の変更は、測定中でも変更が可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "7.データ転送機能も充実<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「記録された位置情報」、「書きメモ」、「音声メモ」、「カメラ撮影の写真」、「ＧＰＳ測定からの分析情報」、「GoogleMapのプレビューhtmlファイル」、「kml 形式ファイル」、「gpx 形式ファイル」による情報など、すべてをメールで送信できます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「 Google Earth 」からも経路の確認が行えます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "8.おまけ<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "あなたの足跡を残して、過去の振り返りも。そして、未来のビジョンとして、「月まであと何km」の目標要素を、おまけで加えておきました。 <br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "あなたは、月まで辿り着けるのか。健闘を祈ります。 <br />\n";

 
$appdtlhtml .= "\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/gps_s1.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/s45.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../gpsrecorder_an/images/s6.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
