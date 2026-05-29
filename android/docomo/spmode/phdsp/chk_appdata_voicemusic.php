<?php

/// Voice Music 音声ピアノ

/////////////////////////////////////////////////////////////////////////////////////////
///////////////// アプリごとに必要な設定項目 ////////////////// ここから ///////////////

//$sspcd='00073194401';  //VoiceMusic のサイトＩＤ
$sspcd='00073194402';  //VoiceMusic のサイトＩＤ

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_btn2.png';

$sscname='voicemusic';  //VoiceMusic のサブphp

$appsuisyokisyu = '推奨機種:Android 2.1以上';
//$appkakaku = '販売金額：(税込み \\105)';
$appkakaku = '販売金額：(税込み ￥100)';  //docomo sp mode は値下げ(再ダウンロードのペナルティと決済の手軽さから)

$appver = 'バージョン:3.1';  //apkファイルのバージョン

$appsdate = $year.'-'.$mon.'-'.$mday.' '.$hour.':'.$min.':'.$sec;
//$appspric = '105';
$appspric = '100';  //docomo sp mode は値下げ
$appsdspstr1 = 'Voice Music(音声ピアノ)は、決済完了後ダウンロード出来ます。';
$appsdspstr2 = '購入実績参照にクッキーを利用しますので、クッキーを無効にされている場合は、事前に有効にしておいてください。';

$appapk = 'VoiceMusic.apk';  //apkファイルの名前 /home/docomo_dl_apk

$apptitlehtml='Voice Music <br />(音声ピアノ)';
$appmarkethtml='market://details?id=com.anetm.www.VoiceMusic';

$apptitkeimg ='../../vml/images/voicemusiclite.jpg';

$appdtlhtml='';
$appdtlhtml .= "Voice Music は、音声がキーボードになるアプリです。あなただけのオリジナル楽器が作れます。演奏を記録したり再生したりする事も出来ます。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "<b>1.オリジナル楽器が作れます</b><br />\n";
$appdtlhtml .= "  <br />\n";
$appdtlhtml .= "  音声や動物の鳴き声などさまざまな、音をキーボードの鍵盤に変換できます。<br />\n";
$appdtlhtml .= "  <br />\n";
$appdtlhtml .= "<b>2.演奏を記録したり再生したりする事も出来ます</b><br />\n";
$appdtlhtml .= "  スコアの記録では、演奏を記録したり再生したりする事も出来ます。<br />\n";
$appdtlhtml .= "  また、再生は好きなオリジナル音源で演奏する事も可能です。<br />\n";
$appdtlhtml .= "<br />\n";
$appdtlhtml .= "  マルチタッチ対応！流れるキータッチにも対応！<br />\n";
$appdtlhtml .= "  さらに、デフォルトの楽譜を数曲内臓しています。<br />\n";
$appdtlhtml .= "  演奏が苦手な方も、楽しめます！<br />\n";
$appdtlhtml .= "\n";
$appdtlhtml .= "さらに、デフォルト音源も８種類内蔵！<br />\n";
$appdtlhtml .= "<br />\n";

$appscrhtml = '';
$appscrhtml .= "スクリーンショット<br />\n";
$appscrhtml .= "   <img src=\"../../vml/scr_jp/s1.png\" border=\"0\" width=\"320\"><br />\n";
$appscrhtml .= "   <img src=\"../../vml/scr_jp/s2.png\" border=\"0\" width=\"320\"><br />\n";
//$appscrhtml .= "   <img src=\"../../vml/images/s1.png\" border=\"0\" width=\"320\"><br />\n";
//$appscrhtml .= "   <img src=\"../../vml/images/s4.png\" border=\"0\" width=\"320\"><br />\n";
//$appscrhtml .= "   <img src=\"../../vml/images/s8.png\" border=\"0\" width=\"320\"><br />\n";

//詳細の説明
	$appdtlhtml2 ='';
	//$appdtlhtml2 .= "Voice Music は、音声がキーボードになるアプリです。あなただけのオリジナル楽器が作れます。演奏を記録したり再生したりする事も出来ます。<br />\n";
	$appdtlhtml2 .= "<p><img src=\"../../m/images/yoseinerua2.gif\" border=\"0\" >「<font color=\"#ff1493\">デフォルト音源も搭載むにゃ！</font>」</p>\n";
	$appdtlhtml2 .= "<p>オレンジ色のボタンを押すと</p>\n";
	$appdtlhtml2 .= "<p>「音声」→「ピアノ」→「ＡＣ」→「ＤＲ」→「ＡＱ」→「ＢＬ」→「ＣＨ」→「ＶＬ」→「ＷＤ」</p>\n";
	$appdtlhtml2 .= "<p>と９種類の音源が切り替わります。</p>\n";
	$appdtlhtml2 .= "グランドピアノや、ヴァイオリン！、ウッドベースなどの音源も搭載！<br />\n";
	$appdtlhtml2 .= "また、ダンスっぽい音源もあるよ！<br />\n";
	$appdtlhtml2 .= "<br />\n";
	$appdtlhtml2 .= "<p>このうち、「音声」を選択されているときは、これまでどおりの録音音源となります。</p>\n";
	$appdtlhtml2 .= "<p>録音音源は、ユーザー（あなた様）が自由に撮った録音、音声、鳴き声などを利用する音源です。</p>\n";
	$appdtlhtml2 .= "<p>本アプリ「音源の作成」から自由に作成できます。</p>\n";
//	$appdtlhtml2 .= "<br />\n";
//	$appdtlhtml2 .= "<br />\n";
//	$appdtlhtml2 .= "<p><br />\n";
//	$appdtlhtml2 .= "<a href=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/68/56/p/o0800045010809660042.png\"><img width=\"220\" height=\"124\" alt=\"Android プロジェクト-音源作成\" src=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/68/56/p/t02200124_0800045010809660042.png\" border=\"0\" complete=\"true\" /></a>\n";
//	$appdtlhtml2 .= " <br />\n";
//	$appdtlhtml2 .= "</p>\n";
//	$appdtlhtml2 .= "<p><br />\n";
//	$appdtlhtml2 .= "<a href=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/19/43/p/o0800045010809660043.png\"><img width=\"220\" height=\"124\" alt=\"Android プロジェクト-録音\" src=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/19/43/p/t02200124_0800045010809660043.png\" border=\"0\" complete=\"true\" /></a>\n";
//	$appdtlhtml2 .= " <br />\n";
//	$appdtlhtml2 .= "</p>\n";
//	$appdtlhtml2 .= "<p><br />\n";
//	$appdtlhtml2 .= "<a href=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/a5/f6/p/o0800045010809660044.png\"><img width=\"220\" height=\"124\" alt=\"Android プロジェクト-変換\" src=\"http://stat.ameba.jp/user_images/20101019/12/anetmcom/a5/f6/p/t02200124_0800045010809660044.png\" border=\"0\" complete=\"true\" /></a>\n";
//	$appdtlhtml2 .= " <br />\n";
//	$appdtlhtml2 .= "</p>\n";
//	$appdtlhtml2 .= "<br />\n";
	$appdtlhtml2 .= "<p>録音は、携帯端末 に向かってしゃべるだけ</p>\n";
//	$appdtlhtml2 .= "<br />\n";
	$appdtlhtml2 .= "<p>あとは、アプリが勝手にやってくれます！</p>\n";
//	$appdtlhtml2 .= "<br />\n";
	$appdtlhtml2 .= "<p>「<font color=\"#ff0000\"><strong>あー！</strong></font>」とか「<strong><font color=\"#ff1493\">うふ！</font></strong>」とか、好きな一言でやると、<font color=\"#ff0000\"><strong>オモシロイ</strong></font>ですよ！</p>\n";
//	$appdtlhtml2 .= "<p>о(ж＞▽＜)ｙ ☆</p>\n";
	$appdtlhtml2 .= "<br />\n";
	$appdtlhtml2 .= "<p>「<font color=\"#ff1493\">キーボードも光り輝きます！</font>」<img src=\"../../m/images/yoseisyocka2.gif\" border=\"0\" ></p>\n";
//	$appdtlhtml2 .= "<br />\n";
//	$appdtlhtml2 .= "<p><br />\n";
//	$appdtlhtml2 .= "<a href=\"http://stat.ameba.jp/user_images/20101019/11/anetmcom/7b/10/p/o0480085410809655811.png\"><img width=\"220\" height=\"391\" alt=\"Android プロジェクト-鍵盤\" src=\"http://stat.ameba.jp/user_images/20101019/11/anetmcom/7b/10/p/t02200391_0480085410809655811.png\" border=\"0\" complete=\"true\" /></a>\n";
//	$appdtlhtml2 .= " <br />\n";
//	$appdtlhtml2 .= "</p>\n";
	$appdtlhtml2 .= "<p><img src=\"../../m/images/yoseiwaraua2.gif\" border=\"0\" >「<font color=\"#ff1493\">演奏だけでも楽しいです！</font>」</p>\n";
	$appdtlhtml2 .= "<p>「<font color=\"#ff1493\">携帯を楽器にしちゃおっ！</font>」<img src=\"../../m/images/seityowaraua2.gif\" border=\"0\" ></p>\n";



///////////////// アプリごとに必要な設定項目 ////////////////// ここまで ///////////////
/////////////////////////////////////////////////////////////////////////////////////////


?>
