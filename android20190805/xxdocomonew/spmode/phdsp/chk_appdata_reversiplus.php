<?php

/// Reversi Plus リバーシプラス！

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //Reversi Plus のサイトＩＤ
$sspcd='00073194402';  //Reversi Plus のサイトＩＤ 試験のためダミー(サイトＩＤは共通)

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_games.png';

$sscname='reversiplus';  //Reversi Plus のサブphp

$appsuisyokisyu = '推奨機種:Android 1.6以上';
//$appkakaku = '販売金額：(税込み \\105)';
$appkakaku = '販売金額：(税込み \\110)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$appver = 'バージョン:1.7';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '110';  //docomo sp mode は値下げ
$appsdspstr1 = 'Reversi!Plus!(リバーシ！プラス！)は、決済完了後ダウンロード出来ます。';
$appsdspstr2 = '購入実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'ReversiPlus.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='Reversi Plus <br />(リバーシプラス！)';
$appmarkethtml='market://details?id=com.anetm.www.ReversiPlus';

$apptitkeimg ='../../reversip/images/rivp_100.jpg';

$appdtlhtml='';
$appdtlhtml .= "テーブルゲームの王道ともいえるリバーシゲームが楽しめます。<br />\n";
$appdtlhtml .= "さらに、この「リバーシ プラス！」は、灰色の駒を加え、難易度が上がっています。<br />\n";
$appdtlhtml .= "白色、黒色、灰色の３種類の駒を使ったリバーシです。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "灰色の駒は、白色の駒同士で挟んでも、黒色の駒同士で挟んでも、自身の駒に反転可能な駒です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "また、あらかじめ灰色の駒は、動物や自然をモチーフにして配置されて様々なステージが用意されています。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "新感覚のリバーシです。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "最終的に、駒の色が多いほうの色が勝ちとなるゲームアプリです。<br />\n";
$appdtlhtml .= "様々なステージをクリアして世界中の方とランキングバトルが行えます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "ゲームメニューは、「VS War」、「World War」 の２種類あります。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= " <br />\n";
$appdtlhtml .= "1)「VS War」 は、対戦です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "対人や、対コンピュータ、コンピュータ同士の対戦も可能です。<br />\n";
$appdtlhtml .= "好きなステージで自由に遊戯が行えます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "このモードのゲームは、戦歴に残りません。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "2)「World War」は、世界ランキング戦です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "戦績に応じて、得点が蓄積されていきます。この得点状態は、「Status」で確認ができます。<br />\n";
$appdtlhtml .= "また、自身のランキング状態も確認できます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "「World War」は、「黒」の駒がプレイヤーとなります。<br />\n";
$appdtlhtml .= "プレイヤーは、各ステージを戦って勝利して、得点を重ねていきます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "3)「World War」のステージクリア条件<br />\n";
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
//$appdtlhtml .= "--------------------------------------------------------------------------------<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "世界ランキングの一覧<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "ゲームは、常に自動保存されてますので、中断と再開はいつでも可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "得点の配点は、以下のとおりです。<br />\n";
$appdtlhtml .= "黒が勝つと、2点<br />\n";
$appdtlhtml .= "パーフェクト 10点<br />\n";
$appdtlhtml .= "引き分け 1点<br />\n";
$appdtlhtml .= "クイズ正解で 2点<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "得点は累積です。ランキングは累積得点によるランキングです。<br />\n";
 
$appdtlhtml .= "\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../reversip_an/images/s3.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../reversip_an/images/s5.png\" border=\"0\" width=\"320\"><br />\n";


///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
