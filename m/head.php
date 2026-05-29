<?php
//定義ファイル
//定数はPCから始まり大文字で記述する。

#CGIの名称
$PCCGINAME_00='m.cgi';
$PCPHPNAME_00='m.php';


//SUB
require_once("./phsub/sub.php");

//データベースパスワード、接続モジュールのロード
require("$PCSQLPATH/$PC_RDB_Databasedirname/mysqlhead.php");
require("$PCSQLPATH/$PC_ALLDB_Databasedirname/mysqlhead.php");
require_once("$PCSQLPATH/dbcon.php");

//SQL 各DSPでインクルードする形式
//require_once("./phsql/sql6010.php");
//require_once("./phsql/SQLWEZ6060.php");
//require_once("./phsql/SQLWEZ6070.php");



//データフラグ
//$PCDATAFLG_00 = '0'; //
$PCDATAFLG_10 = '10'; //有効
$PCDATAFLG_30 = '30'; //無効（削除）

//ステータス
//$PCMEMBSTS_00 = '00'; //
$PCMEMBSTS_10 = '10'; //正常
//$PCMEMBSTS_20 = '20'; //停止
$PCMEMBSTS_30 = '30'; //解除（退会）

///////////////////////////////オプション

//最大検索件数
$PCMAX_RECORD = '50'; //最大検索件数

//マガジンＩＤ
$PCMGZID_01 = '1';	//会報誌
$PCMGZID_02 = '2';	//予\告通知

$PCMGZID_03 = '3';	//まだみかん

$PCMGZID_04 = '4';	//会報誌i-mode（必須）

$PCMGZID_05 = '5';	#予告

#ウェブテスト
$PCWEB_SAN = 2000000;	#参加;
$PCWEB_SEI = 8000000;	#正解;

////ドロップダウン入力項目
$PCASBTYPE_100 = '100';		//未設定

////性別入力項目
$PCSEXID_110 = '110';		//男性
$PCSEXID_120 = '120';		//女性



//紹介ＩＤ
$PCSYID_10 = '10';	//あそびユーザー;
$PCSYID_20 = '20';	//;
$PCSYID_99 = '99';	//紹介者なし;


//媒体ＩＤ
$PCNETID_01 = '1';	//サイト
$PCNETID_02 = '2';	//めるまが


//ＤＭ許諾ＩＤ
$PCDMNOTID_00 = '0';	//しない
$PCDMNOTID_01 = '1';	//する

//登録区分ID
$PCREGKBNID_00 = '0';	//デフォルト
$PCREGKBNID_01 = '1';	//メールアドレスのみ
$PCREGKBNID_02 = '2';	//有料

////Bodyカラー
$Formbgcolor=' bgcolor="#009900" ';


//環境(IMODE)
$PCKANKYO_00 = '0';	//ＰＣ環境(HTML)
$PCKANKYO_10 = '10';	//i-mode(HTML)
$PCKANKYO_20 = '20';	//J-skyweb(MML)
$PCKANKYO_40 = '40';	//Ezweb→au,kddi,(HDML)

$PCKANKYONAM_00 = 'ＰＣ';	//ＰＣ環境(HTML)
$PCKANKYONAM_10 = 'i-mode';	//i-mode(HTML)
$PCKANKYONAM_20 = 'J-sky';	//J-skyweb(MML)
$PCKANKYONAM_40 = 'Ezweb';	//Ezweb→au,kddi,(HDML)

//ランキングソートＩＤ  
$PCRANKID_00 = '0';	//ＴＯＰ（トップ）
$PCRANKID_01 = '1';	//ＷＲＳ（ワースト）


//ｽﾃｰﾀｽ系
$PCMEMBSTS_10 = '10';	//有効
$PCMEMBSTS_30 = '30';	//解約
$PCMEMBSTS_40 = '40';	//停止

//ｽﾃｰﾀｽ系
$PCUSERSTS_10 = '10';	//有効
$PCUSERSTS_30 = '30';	//解約
$PCUSERSTS_40 = '40';	//停止


//オーダーステータス
$PCODERSTS_10 = '10';	//問い合わせ
$PCODERSTS_31 = '31';	//入金確認待ち
$PCODERSTS_32 = '32';	//入金確認完了
$PCODERSTS_50 = '50';	//掲載準備中
$PCODERSTS_52 = '52';	//限定掲載準備中
$PCODERSTS_60 = '60';	//掲載中
$PCODERSTS_62 = '62';	//限定掲載中
$PCODERSTS_80 = '80';	//完了
$PCODERSTS_91 = '91';	//キャンセル

//Ｅメール形式区分ＩＤ
$PCEMAILTYPEID_110 = '110';	//テキスト形式
$PCEMAILTYPEID_120 = '120';	//ＨＴＭＬ形式

////実績テーブル専用（MOSTS)・・・テーブルは CMS_CLK_MST , MCL_ODER_KHN
//請求フラグ
$PCMOFLG_01 = '1';	//未払い分、未払い金額
$PCMOFLG_02 = '2';	//請求中
//////////////////////$PCMOFLG_03 = '3';	//請求手続き
$PCMOFLG_04 = '4';	//支払い済み
$PCMOFLG_05 = '5';	//キャンセル


//管理者ユーザーＩＤ
$PCSYSTEMUSER_10 = '0000000S';  //サンプル
//$PCSYSTEMUSER_20 = '0000000J';  //ジーン
//$PCSYSTEMUSER_30 = '0000000L';  //メールログ
$PCSYSTEMUSER_99 = 'ZZZZZZZZZZ';  //新規登録（ゲスト）


//乗せ変えＵＲＬ
$PCNOSEKAEURL = 'http://anetm.com/a/a.cgi/SC=R&U=URL&M=MLM';
$PCNOSEKAEURL2 = 'http://anetm.com/a/a.cgi/SC=K&u=URL&n=l&m=MLM';

//載せ変え宝くじID
$PCNOSEKAEURL3 = 'RSMK-MKMS-K-SKS-MSMSS';







#ツクル君のコインＩＤ
$PCCOINID_1000 = '1000';	#01ビンゴ抽選番号４こまでチャンス
$PCCOINID_1001 = '1001';	#02ビンゴ抽選番号５こまでチャンス
$PCCOINID_1002 = '1002';	#03ビンゴ抽選番号６こまでチャンス
$PCCOINID_1003 = '1003';	#04ビンゴ抽選番号７こまでチャンス
$PCCOINID_1004 = '1004';	#05ビンゴ配当２倍チャンス
$PCCOINID_1005 = '1005';	#05ビンゴ配当５倍チャンス
$PCCOINID_1006 = '1006';	#05ビンゴ配当１０倍チャンス
$PCCOINID_1007 = '1007';	#05ビンゴ配当５０倍チャンス
$PCCOINID_1008 = '1008';	#04ビンゴ抽選番号１２こまでチャンス（激レア）
$PCCOINID_1009 = '1009';	#04ビンゴ抽選番号１５こまでチャンス（激レア）
$PCCOINID_2000 = '2000';	#06かけっこ配当２倍チャンス
$PCCOINID_2001 = '2001';	#07かけっこ２着でもボーナスチャンス
$PCCOINID_2002 = '2002';	#08かけっこビリでもボーナスチャンス
$PCCOINID_2003 = '2003';	#06かけっこ配当２倍チャンス
$PCCOINID_2004 = '2004';	#06かけっこ配当５倍チャンス
$PCCOINID_2005 = '2005';	#06かけっこ配当１０倍チャンス
$PCCOINID_2006 = '2006';	#06かけっこ配当５０倍チャンス
$PCCOINID_3000 = '3000';	#09めくりっこ２！配当２倍チャンス（すぅぱぁも含む）
$PCCOINID_3001 = '3001';	#10めくりっこ２！パーフェクトチャンス！（すぅぱぁも含む）（勝利後、盤面がすべて黒こまになります）
$PCCOINID_3002 = '3002';	#09めくりっこ２！配当５倍チャンス（すぅぱぁも含む）
$PCCOINID_3003 = '3003';	#09めくりっこ２！配当１０倍チャンス（すぅぱぁも含む）
$PCCOINID_3004 = '3004';	#09めくりっこ２！配当５０倍チャンス（すぅぱぁも含む）
$PCCOINID_4000 = '4000';	#11クイズ配当２倍チャンス
$PCCOINID_4001 = '4001';	#11クイズ配当５倍チャンス
$PCCOINID_4002 = '4002';	#11クイズ配当１０倍チャンス
$PCCOINID_4003 = '4003';	#11クイズ配当５０倍チャンス
$PCCOINID_5000 = '5000';	#12パネラー配当２倍チャンス
$PCCOINID_5001 = '5001';	#12パネラー配当５倍チャンス
$PCCOINID_5002 = '5002';	#12パネラー配当１０倍チャンス
$PCCOINID_5003 = '5003';	#12パネラー配当５０倍チャンス
$PCCOINID_6000 = '6000';	#13世直し旅配当２倍チャンス
$PCCOINID_6001 = '6001';	#13世直し旅配当５倍チャンス
$PCCOINID_6002 = '6002';	#13世直し旅配当１０倍チャンス
$PCCOINID_6003 = '6003';	#13世直し旅配当５０倍チャンス
$PCCOINID_7000 = '7000';	#13ビンゴバトラー配当２倍チャンス
$PCCOINID_7001 = '7001';	#13ビンゴバトラー配当５倍チャンス
$PCCOINID_7002 = '7002';	#13ビンゴバトラー配当１０倍チャンス
$PCCOINID_7003 = '7003';	#13ビンゴバトラー配当５０倍チャンス
$PCCOINID_8000 = '8000';	#13ピース名鑑配当２倍チャンス
$PCCOINID_8001 = '8001';	#13ピース名鑑配当５倍チャンス
$PCCOINID_8002 = '8002';	#13ピース名鑑配当１０倍チャンス
$PCCOINID_8003 = '8003';	#13ピース名鑑配当５０倍チャンス
$PCCOINID_9000 = '9000';	#13有効期限を３日プラスチャンス（無条件にすべて）育てゲームで天使になると必ず獲得できる
$PCCOINID_9001 = '9001';	#13有効期限を１５日プラスチャンス（無条件にすべて）育てゲームで天使になると獲得できる可能性あり（レア）

$PCCOINID_91001 = '91001';	#14育てゲームＧＰ獲得２倍チャンス（アプリ内有料、複合）購入から３日間
$PCCOINID_91002 = '91002';	#15めくりっこＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91003 = '91003';	#16めくりっこすーぱーＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91004 = '91004';	#17クイズＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91005 = '91005';	#18パネラーＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91006 = '91006';	#19かけこＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91007 = '91007';	#20世直し旅ＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回
$PCCOINID_91008 = '91008';	#21ビンゴＧＰ獲得１０倍チャンス（アプリ内有料、複合）３回


#GP区分ID
$PCGPKBNID_00 = '0';	#デフォルト
$PCGPKBNID_01 = '1';	#ツクル君の育てゲーム４
$PCGPKBNID_02 = '2';	#メールでビンゴ
$PCGPKBNID_03 = '3';	#かけっこ
$PCGPKBNID_04 = '4';	#めくりっこ２
$PCGPKBNID_05 = '5';	#めくりっこ２すぅぱぁ
$PCGPKBNID_06 = '6';	#クイズ
$PCGPKBNID_07 = '7';	#パネラー
$PCGPKBNID_08 = '8';	#世直し旅
$PCGPKBNID_09 = '9';	#スピードくじ
$PCGPKBNID_10 = '10';	#めくビンゴ！
$PCGPKBNID_11 = '11';	#ビンゴバトラー！
$PCGPKBNID_12 = '12';	#ピース名鑑！
$PCGPKBNID_13 = '13';	#七福神メールでビンゴ
$PCGPKBNID_14 = '14';	#七福神ビンゴバトラー！




//////////////////////暗号化と複合化////////////////////////////
////ここでは、数字を暗号化します。
$PC_ANGO_00='~';
$PC_ANGO_00='3';
$PC_ANGO_01='/';
$PC_ANGO_02='O';
$PC_ANGO_03='l';
$PC_ANGO_04='7';
$PC_ANGO_05='e';
$PC_ANGO_06='m';
$PC_ANGO_07='u';
$PC_ANGO_08='V';
$PC_ANGO_09='w';

////////////////////////////////////////////////////////////////////////////////////



//日付と時刻の取得
$Hizuke = date ("H:i:s Y/m/d w");

$year = substr($Hizuke,9,4);
$mon = substr($Hizuke,14,2);
$mday = substr($Hizuke,17,2);
$hour = substr($Hizuke,0,2);
$min = substr($Hizuke,3,2);
$sec = substr($Hizuke,6,2);
$wday = substr($Hizuke,20,1);
$Trkymd = $year.$mon.$mday;
$Trkdate = $year.'-'.$mon.'-'.$mday;
$Trktim = $hour.':'.$min.':'.$sec;

$Nkyymd = $Trkymd;
$Nkytim = $Trktim;
$Dataflg = $PCDATAFLG_10;

$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";

$localhensu='y'.$wday;
$week=$$localhensu;
$now = "$year/$mon/$mday($week)$hour:$min";







//デバッグモード時に出力されるライン数の初期化

$Sqlloglinecnt=0;
$array_formdata_loop_seq=-1;





// POSTで送信されたか判別する（または送信があったか）

if ($_SERVER["REQUEST_METHOD"]  == "POST") {

//POST処理



	//POSTデータを全て受け取りエスケープして変数に入れる 

	foreach($_POST as $varname => $varnamevalue) { 
		$array_formdata_loop_seq++;

		if(get_magic_quotes_gpc()) { 

			$varnamevalue=stripslashes($varnamevalue); 

		} 

		//$varnamevalue=htmlspecialchars($varnamevalue);   //"などが&quat; に変換されるのでコメントにした

		$array_formdata[$varname]=$varnamevalue; 



		//小文字の変数
		$HASDbcolnamval=GET_VALNAM($varname);
		$$HASDbcolnamval=$varnamevalue;
		//小文字の変数



		//エラー表示用に変数のセットを別途配列で保持します
		$array_dspformdata[$array_formdata_loop_seq] = array(
			 'varname' => $varname
			, 'varnamevalue' => $varnamevalue
		); 
		 


	}
	if(is_array($array_formdata)){
		extract($array_formdata);
	}

}else{

//GET処理




	//GETデータを全て受け取りエスケープして変数に入れる 

	foreach($_GET as $varname => $varnamevalue) { 

		$array_formdata_loop_seq++;

		if(get_magic_quotes_gpc()) { 

			$varnamevalue=stripslashes($varnamevalue); 

		} 

		//$varnamevalue=htmlspecialchars($varnamevalue);    //"などが&quat; に変換されるのでコメントにした

		$array_formdata[$varname]=$varnamevalue; 



		//小文字の変数
		$HASDbcolnamval=GET_VALNAM($varname);
		$$HASDbcolnamval=$varnamevalue;
		//小文字の変数


		//エラー表示用に変数のセットを別途配列で保持します
		$array_dspformdata[$array_formdata_loop_seq] = array(
			 'varname' => $varname
			, 'varnamevalue' => $varnamevalue
		); 


	} 


	if(is_array($array_formdata)){
		extract($array_formdata);

	}

}



//SUID
$SUID = $_SESSION['SUID'];
$GUID = $_SESSION['GUID'];
$RETURN_MAINURL = $_SESSION['RETURN_MAINURL'];
$HNAME = $_SESSION['HNAME'];
$ACSUSERID = $_SESSION['USERID'];
$ACSMEMBID = $_SESSION['MEMBID'];
$ACSNKYYMD = $_SESSION['NYMD'];
$ACSNKYTIM = $_SESSION['NTIM'];
$ACSz = $_SESSION['z'];



//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  

//アプリごとに読み込む初期データが違います
if (strlen($Applino)>0){
	$_SESSION['APPLINO'] = $Applino;
}


//PCで試験するためコメント 20131119
/*
if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
}else{

    header("Location:/android/docomo/err.php");  

    exit();  

}  

*/


?>