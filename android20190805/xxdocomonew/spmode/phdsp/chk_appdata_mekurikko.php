<?php

/// Mekurikko! めくりっこ！

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //Mekurikko! のサイトＩＤ
$sspcd='00073194402';  //Reversi Plus のサイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_games.png';

$sscname='mekurikko';  //Mekurikko! のサブphp

$appsuisyokisyu = '推奨機種:Android 1.6以上';
//$appkakaku = '販売金額：(税込み \\105)';
$appkakaku = '販売金額：(税込み \\100)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$appver = 'バージョン:2.6';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '100';  //docomo sp mode は値下げ
$appsdspstr1 = 'Mekurikko!(めくりっこ！)は、決済完了後ダウンロード出来ます。';
$appsdspstr2 = '購入実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'Mekurikko.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='Mekurikko! <br />(めくりっこ！)';
$appmarkethtml='market://details?id=com.anetm.www.Mekurikko';

$apptitkeimg ='../../mekurikko/images/mekuri.jpg';

$appdtlhtml='';
$appdtlhtml .= "\n";
$appdtlhtml .= "めくりっこ！は、白、黒の駒でお互いの駒を挟んで、反転しあって、最終的に、駒の色が多いほうの色が勝ちとなるゲームアプリです。<br />\n";
$appdtlhtml .= "様々なステージをクリアして世界中の方とランキングバトルが行えます。<br />\n";
$appdtlhtml .= "世界でランキング <br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "1.めくりっこ！は、パズル感覚のリバーシです。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "本バージョンでは、２０のステージをご用意いたしました。<br />\n";
$appdtlhtml .= "パズル感覚で、一風変わったリバーシをご堪能ください。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "2.いつでも、中断と再開ができます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "携帯ならではの手軽さを重視しました。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "3.ステージをクリアしてくランキング対応ゲーム<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "ランキング対応ゲームは、得点を稼いで世界中の方とランキングで競う事が出来るゲームです。<br />\n";
$appdtlhtml .= "様々なステージを順にクリアしていき、得点を稼いでください。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "世界中の方の参加者で、得点をベースにランキングをしています。<br />\n";
$appdtlhtml .= "様々なステージをクリアして、世界ランキングのランカーになろう！<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "4.ランキング対応ゲームでのステージクリア条件<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "あなたが勝利した場合、隠れている文字をあてるクイズが出題されます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "反転できた黒の駒の部分が取り除かれ、隠れている文字の一部が見えているはずです。<br />\n";
$appdtlhtml .= "反転できなかった白の駒が邪魔をしています。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "さあ、何の文字かを当ててください。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "見事正解なされますと、クイズの正解得点が加算され、次のステージへ進む事が出来ます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "5.あなたのアシスタント（ツクル君）が応援します<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "ツクル君が喜べば、勝利は目前です！<br />\n";
$appdtlhtml .= "あなたが優勢になると、ツクル君が、大ハシャギをしますよ。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "6.めくりっこの盤面で、人間同士の対戦が行える。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "人間同士の対戦をご用意いたしました。<br />\n";
$appdtlhtml .= "めくりっこ！のパズルのような反転を、人間同士の対戦でお楽しみいただけます。 <br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../mekurikko_an/images/s2.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../mekurikko_an/images/s6.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
