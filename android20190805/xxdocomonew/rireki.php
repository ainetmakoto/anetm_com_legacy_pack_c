<?php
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

//データベースへの接続
$PiobjDCMDB_Database=dbcon($PC_strDCMDB_Database,$PC_strDCMDB_hostname,$PC_strDCMDB_User,$PC_strDCMDB_Password);

//共通データベースへの接続
$PiobjALLDB_Database=dbcon($PC_strALLDB_Database,$PC_strALLDB_hostname,$PC_strALLDB_User,$PC_strALLDB_Password);


//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

//新ＳＰモード対応 2011.10.20
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6013.php");

//クッキーを確認して、購入済みのクッキーファイル一式の購入期限をすべて更新します。
//クッキーの読み込み

$rirekihtml='';

$rirekihtmlcnt=0;

// ディレクトリの一覧を取得
$dir_list = getDirList("$PCMOJPATH/phdsp/");

//$rirekihtml .= "path : $PCMOJPATH/phdsp <br />";
foreach( $dir_list as $dir ){

	//$rirekihtml .= "dir : $dir <br />";
	
	//dsp_appdtl_voicemusic.php
	if (preg_match("/dsp_appdtl_/", $dir)) {
		$appname = substr($dir,11,strlen($dir)-4-11);

		//$rirekihtml .= "appname : $appname <br />";

		require("$PCMOJPATH/spmode/phdsp/chk_appdata_$appname.php");
		

		//SUID で検索して、該当の商品のクッキーをすべて作成します。
		//追加した後、検索して１件だけヒットすればＯＫ
		$PistrSUID=$SUID;
		$PistrCOKNAME=$appname."sspnm";
		SQL_CHK_DCM6013_UNIQKEY($PiobjDCMDB_Database);
		if ($intRet>0  ){
			$ref = mysql_fetch_array($sth);
			$sspnm = $ref['SSPNM'];
		}else{
			$sspnm="";
		}

		if (isset($_COOKIE[$appname."sspnm"])  || $intRet>0  ){
			if ($sspnm == ""){
				$sspnm = $_COOKIE[$appname."sspnm"];  //注文番号
			}

			$nextpagrfile = $appname;

		//	$rirekihtml .= "sspnm : $sspnm <br />";

			//期間を延長します

			//クッキーの書き込み
			$cok_ret=0;
			$cok_name = $nextpagrfile."sspnm";

			$VSspnm = $sspnm; //注文番号

			//time()+60*60*24*30 はクッキーの有効期限を 30 日後にセットします。
			$cok_rimit=time()+60*60*24*365;  //360日（一年間有効となります）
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

			//追加した後、検索して１件だけヒットすればＯＫ
			$PistrSSPNM=$sspnm;
			SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);

			if ($intRet ==1 ){

				$ref = mysql_fetch_array($sth);

				$VSdate = $ref['SDATE'];
				$VSpric = $ref['SPRIC'];

				$rirekihtml .= "<table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"2\" bordercolor=\"#666666\" >\n";
				$rirekihtml .= " <tr>\n";
				$rirekihtml .= "  <td width=\"10%\">\n";
				$rirekihtml .= "   <img src=\"../$apptitkeimg\" border=\"0\" width=\"100\">\n";
				$rirekihtml .= "  </td>\n";
				$rirekihtml .= "  <td width=\"90%\">\n";
				$rirekihtml .= "<font size=\"4\"><b>$apptitlehtml</b></font><br />\n";
				$rirekihtml .= "ご購入日付: <br />$VSdate<br />\n";
				$rirekihtml .= "再ダウンロード期間期限: <br />".(date("Y-m-d H:i:s", $cok_rimit))."<br />まで出来ます<br />\n";
				$rirekihtml .= "  </td>\n";
				$rirekihtml .= " </tr>\n";
				$rirekihtml .= "</table>\n";

				$rirekihtmlcnt++;

			}
		}



	}
}


//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_main.png';


$htmldatas .= "<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Strict//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd\">\n";
$htmldatas .= "<html>\n";
$htmldatas .= "<head>\n";
$htmldatas .= "<meta http-equiv=\"content-type\" content=\"text/html; charset=UTF-8\"/>\n";
$htmldatas .= "<meta name=\"description\" content=\"\">\n";
$htmldatas .= "<meta name=\"keywords\" content=\"Android,\">\n";
$htmldatas .= "<meta name=\"google-site-verification\" content=\"yXRI_iChtusiq65CnV4NlFCPXFwfwXKSzf63Vly1gX8\" />\n";
$htmldatas .= "<meta name=\"viewport\" content=\"width=320, initial-scale=1.0, user-scalable=yes, maximum-scale=2.0, minimum-scale=1.0, \"> \n";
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
$htmldatas .= "ainetmakoto android アプリケーション！\n";
$htmldatas .= "<br />\n";
$htmldatas .= "\n";

if ($rirekihtmlcnt == 0){
	$htmldatas .= "お客様は、アプリケーションをご購入頂いておりません。<br />\n";
}else{

	$htmldatas .= "お客様は、以下のアプリケーションをご購入頂いております。<br />\n";

	//購入済みのアプリケーション
	$htmldatas .= $rirekihtml;
}

$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<center><A HREF=\"javascript:history.back()\">前のページに戻る</A></center>\n";

$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "\n";
$htmldatas .= "$Trkymd $Trktim<br />\n";
$htmldatas .= "<b>Blog site</b><br />\n";
$htmldatas .= "<a href=\"http://ameblo.jp/anetmcom/\">Android プロジェクト</a><br />\n";
$htmldatas .= "Comments or opinions is accepted because of the contribution to the blog site.<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<br />\n";
$htmldatas .= "<hr />\n";
$htmldatas .= "<a href=\"http://www.anetm.com/android/docomonew/top.php\"><image src=\"images/anetms.png\" border=\"0\" /> (c)2011 Ainetmakoto.</a>\n";
$htmldatas .= "\n";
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



//$dirName="$PCMOJPATH/phdsp/";
//$dirName="./";
//if ($dh = opendir($dirName)) {
//	while ($entry = readdir($dh)) {
//		if (is_file($entry) && $entry != "." && $entry != ".." ) {
//		if (is_dir($entry) && $entry != "." && $entry != ".." ) {
//			echo $entry."<br />\n";
//		}
//	}
//	closedir($dh);
//}

//データベース接続を切断
dbdiscon(&$PiobjDCMDB_Database);
dbdiscon(&$PiobjALLDB_Database);

?>