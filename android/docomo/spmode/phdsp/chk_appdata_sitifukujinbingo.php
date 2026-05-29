<?php

/// 七福神のメールでビンゴ！

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //七福神のメールでビンゴ！ のサイトＩＤ
$sspcd='00073194402';  //七福神のメールでビンゴ！ のサイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_games.png';

$sscname='sitifukujinbingo';  //七福神のメールでビンゴ！ のサブphp

$appsuisyokisyu = '推奨機種:Android 1.6以上';
//$appkakaku = '販売金額：(税込み \\105)';
//$appkakaku = '販売金額：(税込み \\110)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)
$appkakaku = '販売金額：(無料)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$appver = 'バージョン:1.5';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '0';  //docomo sp mode は値下げ
$appsdspstr1 = '七福神のメールでビンゴ！は、ダウンロード出来ます。';
$appsdspstr2 = 'ダウンロード実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'sevenbingo.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='七福神のメールでビンゴ！';
$appmarkethtml='market://details?id=com.anetm.www.sevenbingo';

//iPhone add 20130920
$appstorehtml='http://itunes.apple.com/jp/app/sevenbingo/id781319600?ls=1&mt=8';
$appstoreappver = 'バージョン:1.2';  //apkファイルのバージョン
$appsuisyokisyu = '推奨機種:iPhone/iPad 両方に対応しています。iOS 5.1以上';
$appkakaku = '販売金額：(無料)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$apptitkeimg ='../../r/iconmaru/icon512.png';

$appdtlhtml='';
$appdtlhtml .= "１０年以上も続いている懸賞付きビンゴゲームが、遂にスマートフォン版、タブレット版で登場！しかもスピードくじもついてお楽しみ満載！<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "七福神のメールでビンゴ！は、ビンゴゲームをしてＢＰポイントを貯めて、図書カード獲得を狙う全国ランキング懸賞アプリです。「スピードくじ」もついてお楽しみ！息抜きにも最適です！無料ですので、どうぞお気軽にお楽しみください！<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "毎月、ランキングで　1位、2位、33位　入賞の方3名様。（重複順位は抽選）毎月月末締め切りで、翌月2日に発表！<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■ビンゴゲームルール<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "縦、横、斜めのラインのビンゴを当てるゲームです。<br>\n";
$appdtlhtml .= "見事、当たれば、ＢＰを獲得できます。<br>\n";
$appdtlhtml .= "１回のゲームで、１種類のビンゴカードのみで参加することが出来ます。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "ビンゴカードは、自分の好きな番号配置で作成できます。<br>\n";
$appdtlhtml .= "抽選は、全員一律で同じ番号になりますので、戦略性抜群です。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "01～25 までの25個の数字が自動抽選されて、オープンされていきます。番号抽選の回数は１５回です。<br>\n";
$appdtlhtml .= "番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。<br>\n";
$appdtlhtml .= "抽選が開始されるまではいつでも取り消しできます。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■チャンス要素<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "ラッキーラインでビンゴさせる事ができると、ラッキーライン数に応じて、獲得できるＢＰ（ビンゴポイント）が倍増します。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "抽選でオープンされる番号のいくつかを事前に知ることができる「予告マガジン」のメールがあります。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "事前にオープンされる番号がわかることで、ラッキーラインでビンゴさせる可能性が非常に高くなるはずです。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "本アプリ内に内蔵していますので、是非、活用してください。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "さらに、スピードくじがつけられていて、ビンゴ不成立であってもボーナスポイントの獲得チャンスがあります。<br>\n";
$appdtlhtml .= "スピードくじは、スピードくじのＵＲＬをタッチすると開封できます。空くじなしですので開封をお勧めします。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "こちらも、是非、活用してください。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■本アプリ限定のチャンス要素<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■アプリ内購入<br>\n";
$appdtlhtml .= "（予告５ナンバー）<br>\n";
$appdtlhtml .= "●５つまで抽選番号予告<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "さらに、アプリでは抽選番号を５つまで事前に知ることができるオプションがあります。<br>\n";
$appdtlhtml .= "このオプションを使用することで、少なくとも１ラインのラッキーラインでビンゴさせる事が可能なはずです。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "これは、大きなビッグチャンスです。<br>\n";
$appdtlhtml .= "無期限のオプションです。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■本懸賞について、「アイネットマコト」が行うものであり、「米国アップル社」は、一切関係ありません。<br>\n";
$appdtlhtml .= "<br>\n";
$appdtlhtml .= "■初回インストール後に懸賞へ参加できないお客様へのお願いです。<br>\n";
$appdtlhtml .= "■Push通知をオンにしてお使いください。<br>\n";
$appdtlhtml .= "「設定」「通知センター（通知）」「SevenBingo」で通知のスタイルで「バナー」か「ダイアログ」を選びます。 <br>\n";

 
$appdtlhtml .= "\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123303.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123413.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123426.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123454.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123511.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-123951.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../r/scr/device-2014-02-26-124024.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
