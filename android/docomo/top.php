<?php
//セッション
//20190910        require_once("Common.php");
        session_start();
//セッション

//新ＳＰインターフェースを使う場合は、セッションに使うフラグを記述するだけです。
//新ＳＰインターフェースを使うを記憶します。
$_SESSION['NEWIF'] = 1; //1:新ＳＰインターフェースを使う それ以外の値:使わない
//$_SESSION['NEWIF'] = 0; //1:新ＳＰインターフェースを使う それ以外の値:使わない

//メインのルーチン
// 文字セットの定義
define("CHARSET", "SJIS");

$debug_sql='';

//$testflg=1;  //テスト
$testflg=0;  //本番


// ヘッダー送信
header("Content-Type: text/html; charset=".CHARSET);

//言語設定、内部エンコーディングを指定する
mb_language("Japanese");
mb_internal_encoding ("SJIS");

//定数と参照ライブラリ、フォーム変数の読み込み
require_once("./dom01.php");

require_once("./head.php");


if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
    header("Location:iphonetop.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
    header("Location:iphonetop.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
    header("Location:iphonetop.php");  
    exit();  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
    header("Location:iphonetop.php");  
    exit();  

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
    header("Location:tizentop.php");  
    exit();  

}else{

    header("Location:/android/docomo/err.php");  

    exit();  

}  


//////////////20190910


//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);

//クッキーを確認して、購入済みのクッキーファイル一式の購入期限をすべて更新します。
//クッキーの読み込み


//20190725
require_once("/home/homepage/docomo/rp/lib5.6/Docomo.php");

use Docomo\Docomo;

$rpcnfpath="/home/homepage/docomo/rp/conf/rplib_androidapp.conf";
$docomo = new Docomo($rpcnfpath);
//20190725


//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");


/////////////20190910


//クッキーを確認して、購入済みのクッキーファイル一式の購入期限をすべて更新します。
//クッキーの読み込み


// ディレクトリの一覧を取得
$dir_list = getDirList("$PCMOJPATH/phdsp");
		
//$rirekihtml .= "path : $PCMOJPATH/phdsp <br />";

foreach( $dir_list as $dir ){
		
//$rirekihtml .= "dir : $dir <br />";

	
	//dsp_appdtl_voicemusic.php
	if (preg_match("/dsp_appdtl_/", $dir)) {
		$appname = substr($dir,11,strlen($dir)-4-11);
		
		if (isset($_COOKIE[$appname."sspnm"])){
			$sspnm = $_COOKIE[$appname."sspnm"];  //注文番号
			$nextpagrfile = $appname;

			//期間を延長します

			//クッキーの書き込み
			$cok_ret=0;
			$cok_name = $nextpagrfile."sspnm";

			$VSspnm = $sspnm; //注文番号

			//time()+60*60*24*30 はクッキーの有効期限を 30 日後にセットします。
			$cok_rimit=time()+60*60*24*365;  //365日（一年間有効となります）
		//	$cok_rimit=time()+60*60*24*360*10;  //１０年間（十年間有効となります）

			//$cok_ret = setcookie ($cok_name,"$VSspnm",$cok_rimit,"/android/","www.anetm.com");
			$cok_ret = setcookie ($cok_name,"$VSspnm",$cok_rimit,"/android/",".anetm.com");

			//bool setcookie ( string name [, string value [, int expire [, string path
			//     [, string domain [, int secure]]]]] )
			//
			//パラメータ:
			//  name  クッキーの名前
			//  value  クッキーの値
			//  expire  クッキーの有効期限
			//  path  サーバー上での、クッキーを有効としたいパス
			//  domain  クッキーが有効なドメイン
			//  secure  1をセットすると セキュアなHTTPS接続の場合にのみクッキーが
			//    送信されるようになります。 デフォルトは0です
			//返り値:
			//  正常に実行されるとTRUE
			//



		}



	}
}

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_main.png';


$htmldatas .= $rirekihtml;

$htmldatas .= "<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Strict//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd\">\n";
$htmldatas .= "<html>\n";
$htmldatas .= "<head>\n";
$htmldatas .= "<meta http-equiv=\"content-type\" content=\"text/html; charset=UTF-8\"/>\n";
$htmldatas .= "<meta name=\"description\" content=\"\">\n";
$htmldatas .= "<meta name=\"keywords\" content=\"Android,\">\n";
$htmldatas .= "<meta name=\"google-site-verification\" content=\"yXRI_iChtusiq65CnV4NlFCPXFwfwXKSzf63Vly1gX8\" />\n";
$htmldatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \"> \n";

//新ＳＰモード対応
$htmldatas .= "<meta http-equiv=\"x-xrds-location\" content=\"https://www.anetm.com/android/xrds.php\" />\n";

$htmldatas .= "<title>Android</title>\n";
$htmldatas .= "<link rel=\"shortcut icon\" href=\"favicon.ico\" >\n";
$htmldatas .= "<link rel=\"icon\" type=\"image/gif\" href=\"animated_favicon1.gif\" >\n";
$htmldatas .= "</head>\n";
$htmldatas .= "<body leftmargin=\"0\" topmargin=\"0\">\n";
$htmldatas .= "<table border=\"0\" cellpadding=\"0\" cellspacing=\"0\" width=\"100%\" height=\"100%\">\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td valign=\"top\" bgcolor=\"#000000\">\n";
$htmldatas .= "<image src=\"$PC_MBUSERHEADIMAGE\" />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td valign=\"top\" >\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";


//$htmldatas .= "ainetmakoto android アプリケーション！\n";
//$htmldatas .= "<br />\n";

//新ＳＰモード対応
//////////////////////////////////////////////////////////
//SUID をもとに、ユーザーデータを検索します。
//11/14 以降 このコメントを外せます 

//require("./phdsp/mbuserlogin.php");


//20190910
require("./mbuserloginopcnapp.php");
//20190910


//11/14 以降 このコメントを外せます 
//////////////////////////////////////////////////////////


$htmldatas .= "\n";


//新着順
$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../r/iconmaru/icon512.png\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>七福神のメールでビンゴ！</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_sitifukujinbingo\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "   </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "ビンゴ！賞品争奪ランキングバトル！毎月プレゼント！\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";

//新着順
$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../karakunnavi/images/yamanavi_512.png\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>唐津くんち！曳山ナビ！</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_karatsukunchi\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "   </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "唐津くんちは、「11月2日、11月3日、11月4日」の３日間、佐賀県唐津市で行われる、秋季例大祭です。\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";

//新着順
$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../gpsrecorder/images/gpsrec_512512.jpg\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>GPS Recorder X</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_gpsrecorderx\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "   </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "高機能GPSロガー！プレビュー機能も完備！書き、音声、カメラのメモ機能搭載！「 Google Earth 」からも経路の確認が行えます。\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";



$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../vml/images/voicemusiclite.jpg\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\">\n";
$htmldatas .= "<font size=\"4\"><b>Voice Music <br />(音声ピアノ)</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_voicemusic\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "音声がキーボードになるアプリです。あなただけのオリジナル楽器が作れます（ドレミの音階になります）。演奏を記録したり再生したりする事も出来ます。\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
//$htmldatas .= "※Galaxy Tab にも対応しました。<br />\n";
//$htmldatas .= "※アップグレードするには、上記の「詳細を見る」をタッチしてください。<br />\n";
//$htmldatas .= "御不憫をおかけ致しました皆様には、お詫び致します。<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "\n";




$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../mekurikko/images/mekuri.jpg\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>Mekurikko <br />(めくりっこ！)</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_mekurikko\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "携帯ならではの手軽さを重視しました。ふつうのリバーシに加え、パズル感覚リバーシ登場！\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "\n";

$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../reversip/images/rivp_100.jpg\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>RiversiPlus!<br />(リバーシプラス！)</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_reversiplus\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "美しいグラフィック！新世代リバーシの登場です。灰色の駒は、意外な反転で驚き！\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "\n";


$htmldatas .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
$htmldatas .= " <tr>\n";
$htmldatas .= "  <td width=\"10%\">\n";
$htmldatas .= "   <img src=\"../../missionshot/images/missionshot_vol1_512512.jpg\" border=\"0\" width=\"100\">\n";
$htmldatas .= "  </td>\n";
$htmldatas .= "  <td width=\"90%\" >\n";
$htmldatas .= "<font size=\"4\"><b>MissionShot!Vol.1<br />(ミッションショット！)</b></font><br />\n";
$htmldatas .= "Android 携帯対応<br />\n";
$htmldatas .= "<a href=\"https://www.anetm.com/android/docomo/docomo_m_d.php?SC=dsp_appdtl_missionshot\" ><image src=\"images/appdtl_download3.png\"  border=\"0\" /></a><br />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "次々と襲い掛かる怪鳥群、異星人らを迎撃せよ！タッチした場所に弾を発射！シンプルな操作感。世界中の方とハイスコアでランキング健闘を祈ります！\n";




$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";


$htmldatas .= "<br />\n";
$htmldatas .= "<b>カテゴリサイトへＧｏ！</b><br />\n";
$htmldatas .= "<a href=\"../docomo-game/\">ゲーム</a><br />\n";
$htmldatas .= "<a href=\"../docomo-gps/\">ＧＰＳナビ</a><br />\n";
//$htmldatas .= "<a href=\"../docomo-em/\">エンターテイメント</a><br />\n";
$htmldatas .= "<a href=\"../docomo/\">エンターテイメント</a><br />\n";
$htmldatas .= "<br />\n";


$htmldatas .= "\n";
$htmldatas .= "\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<center><a href=\"rireki.php\">ご購入履歴を見る</a></center><br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<center><a href=\"spmode/kiyaku.html\">利用規約(spモード決済）</a></center><br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "$Trkymd $Trktim<br />\n";
$htmldatas .= "<b>Blog site</b><br />\n";
$htmldatas .= "<a href=\"http://ameblo.jp/anetmcom/\">Android プロジェクト</a><br />\n";
$htmldatas .= "Comments or opinions is accepted because of the contribution to the blog site.<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<hr />\n";
$htmldatas .= "<a href=\"http://www.anetm.com/android/docomo/\"><image src=\"images/anetms.png\" border=\"0\" /> (c)2011 Ainetmakoto.</a>\n";
$htmldatas .= "\n";
$htmldatas .= "<br /><br /><center><a href=\"mailto:ainetmakoto@gmail.com\">お問い合わせ</a></center><br /><br />\n";
$htmldatas .= "  </td>\n";
$htmldatas .= " </tr>\n";
$htmldatas .= "</table>\n";
$htmldatas .= "\n";
$htmldatas .= "</body>\n";
$htmldatas .= "</html>\n";

echo $htmldatas;




/**
 * ディレクトリの一覧を取得する
 *
 * @param $trgDir 一覧取得開始ディレクトリ
 *
 * @return ディレクトリ一覧の配列
 */
function getDirList($trgDir){
  $a = array();
  if ($dir = opendir($trgDir)) {
    while (($file = readdir($dir)) !== false) {
      if ($file != "." && $file != "..") {
//        if(is_dir($trgDir.'/'.$file)){
        if(is_file($trgDir.'/'.$file)){
          array_push($a, $file);
        }
      }
    }
  closedir($dir);
  return $a;
  }
}




?>