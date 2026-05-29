<?php

//データベース名（データベースホスト）
$PC_DCMDB_Databasedirname='docomodb';

//データベース名（共通データベースホスト）
$PC_ALLDB_Databasedirname='alldb';


//環境設定
$PCMOJPATH="/home/homepage/public_html/android/docomo";

//SQLファイルパス
$PCSQLPATH="/home/homepage/hdb";

//メールアドレス設定
require "/home/homepage/rb/rb.php";

//ヘッダ画像（携帯版）
$PC_MBUSERHEADIMAGE = 'images/android_games.png';
//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  

	if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_games.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_games.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_games.png';
	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/ios_games.png';

	}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
		$PC_MBUSERHEADIMAGE = 'images/tizen_games.png';

	}else{
	}  

//環境変数
//$CALDOMAIN=$ENV{"HTTP_HOST"};

//ここだけ
$CALDOMAIN='www.anetm.com';
$SSLCALDOMAIN='www.anetm.com';

//本番環境ＣＧＩルート
$PCSSL_10 = "https://$SSLCALDOMAIN/android/docomo";	//ＳＳＬ
$PCSSL_20 = "http://$CALDOMAIN/android/docomo";	//通常

//ホーム本番環境
$PCHOME_10 = "https://$CALDOMAIN/android/docomo-game";

////イメージファイルの格納場所
//$PCIMAGFILE = "http://$CALDOMAIN/android/docomo/images";
$PCIMAGFILE = './images';

//MySQLパス(docin.php に記述)
//MySQL テンポラリパス（アプリ独自）
$bakuppath = "$PCMOJPATH/CT/";


//メール設定
//$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';

//トランザクションの有無
//$PC_db_traflg=0;	//トランザクション機能なし
$PC_db_traflg=1;	//トランザクション機能あり	

//Smatyの有無
$PC_SmatyOnflg=0;	//Smaty機能なし
//$PC_SmatyOnflg=1;	//Smaty機能あり	


//サービスネーム
$PC_SERVICE_NAME='RNK';

//サービス公開アドレス
$PC_SERVICE_OPENEMAIL='reg@anetm.com';

//サービス非公開アドレス（返信を受け付けないアドレス）
$PC_SERVICE_CLOSEEMAIL='reg@anetm.com';

//サービス非公開アドレス（エラー処理アドレス）
$PC_SERVICE_ERREMAIL='emailerr@anetm.com';


//どうも、5.1.0からデフォルトタイムゾーンを設定しないといけないみたい
//設定は、date_default_timezone_set関数で定義するか、php.iniで設定するかです。
//注意: PHP 5.1.0 以降（日付/時刻 関数が書き直されてから）、
//タイムゾーンを 正しく設定せずに日付/時刻関数をコールすると E_NOTICE が発生し、
//またシステムの設定や TZ 環境変数を 使用すると E_STRICT が発生するようになりました。
date_default_timezone_set('Asia/Tokyo');

//デバッグ時は、Onにします
//ini_set('display_errors', 'On');
//デバッグしないときは、上記 ini_set('display_errors', 'On') をコメントにする事！

?>