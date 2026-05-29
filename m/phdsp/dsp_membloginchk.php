<?php
//sc=dsp_newmembtrkok
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7030.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7031.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7032.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7033.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7034.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7035.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7036.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7037.php");

$htmldatas = '';


/////////////


//アプリごとに読み込む初期データが違います
if (strlen($_SESSION['APPLINO'])>0){
	$Applino = $_SESSION['APPLINO'];
}



	$Email=COV_TRIMSTR($Email);

	$Pass=COV_TRIMSTR($Pass);

	if(strlen($Email) == 0){
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if(strlen($Pass) == 0){
		$InputErrMsg1 = "あなたのパスワードを入力してください。";
		DSP_INPUTERRMSG();
	}


	$Email=COV_SINGQSTR($Email);
	$Pass=COV_SINGQSTR($Pass);


	//引数に値をセット
	$PistrEMAIL = $Email;		  
	$PistrPASS = $Pass;		  
	//メールアドレスでも検索する
	SQL_CHK_ANM6010_EMAILPASSALLSTS($PiobjRDB_Database);


	if ($intRet == 0){
	//メンバー該当なし



		//ユーザーＩＤのみで検索をします
		$PistrEMAIL=$Email;
		SQL_CHK_ANM6010_EMAIL($PiobjRDB_Database);
		if ($intRet == 0){
		//メンバー該当なし


			$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスまたはパスワード登録されていません。";
			DSP_INPUTERRMSG();

		}else{

			$ref = mysql_fetch_array($sth);
		       	$MembID = $ref['MEMBID'];
		       	$Pass = $ref['PASS'];
		       	$Email = $ref['EMAIL'];
			$Hname = $ref['HNAME'];
		       	$XNkyymd = $ref['NKYYMD'];
		       	$XNkytim = $ref['NKYTIM'];


			//同時に、このユーザー宛てにパスワードメールを配信する
			//require "$PCMOJPATH/MAIL/MAIL_MGMGPASS.CGI";
			//MAIL_MGMGPASS();


			$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスまたはパスワード登録されていません。";
			DSP_INPUTERRMSG();

		}

	}else{
	//検索ＯＫ

		//$ref = $sth->fetchrow_hashref();

		//脱会後、同じメールアドレスと同じパスワードでやった場合を考慮していなかった。
		
		while($ref = mysql_fetch_array($sth)) {

		       	$MembID = $ref['MEMBID'];
		       	$Email = $ref['EMAIL'];
		       	$Hname = $ref['HNAME'];
		       	$Login = $ref['LOGIN'];
		       	$Membsts = $ref['MEMBSTS'];
		       	$Ybnno = $ref['YBNNO'];
		       	$XNkyymd = $ref['NKYYMD'];
		       	$XNkytim = $ref['NKYTIM'];
//echo "ref['HNAME']=".$Hname."<br>\n";
//echo "ref['MEMBSTS']=".$Membsts."<br>\n";
//echo "ref['NKYYMD']=".$XNkyymd."<br>\n";
//echo "ref['NKYTIM']=".$XNkytim."<br>\n";

			if ($Membsts == $PCMEMBSTS_10){

				//名前を記憶します。
				$_SESSION['HNAME'] = $Hname;
				$_SESSION['MEMBID'] = $MembID;
				$_SESSION['XNYMD'] = $XNkyymd;
				$_SESSION['XNTIM'] = $XNkytim;
	

//echo "break<br>\n";

				break;
			}

		}



	}






	if ($Membsts == $PCMEMBSTS_30){
	//解約されています


		//メンバーｽﾃｰﾀｽチェック
		//$PistrMEMBSTS = $Membsts;
		//CHK_DUPMEMBSTSCHK();
		//開発中。本来なら、解約状態から復帰できるようにする


		$InputErrMsg1 = "メンバーＩＤまたはパスワード登録されていません。";
		//$InputErrMsg2 = "不正なオペレーションが実行されています。";
		//$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();

	}else{


	}

	//ログインカウンタの更新
	$Login = $Login + 1;

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;


	//ログインを更新します。
	
	$PistrMEMBID=$MembID;
	SQL_UPD_ANM6010_MEMBLOGIN($PiobjRDB_Database);

$Remote_addr = $_SERVER['REMOTE_ADDR'];
$Http_referer = $_SERVER['HTTP_REFERER'];
$Http_user_agent = $_SERVER['HTTP_USER_AGENT'];

	$PistrMEMBID=$MembID;
	SQL_CHK_ANM6012_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
		SQL_INS_ANM6012_UNIQKEY($PiobjRDB_Database);
	}else{
		SQL_UPD_ANM6012_UNIQKEY($PiobjRDB_Database);
	}

	//メインメニューを表示する
	//require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
	//DSP_ANMMAINMENU();


	//セッションで取得したデバイストークンに更新します。
	if (strlen($_SESSION['DVTKN'])>16
	&& strlen($_SESSION['DVTKNTYPE'])>0 ){

		//VCONでは、特別意味がない

		$Dvtkn = $_SESSION['DVTKN'];
		$Dvtkntype = $_SESSION['DVTKNTYPE'];
		//
		$PistrMEMBID=$MembID;
		SQL_UPD_ANM6010_MEMBIDDVTKN($PiobjRDB_Database);

		//VCONでは、基本情報に登録されているデバイストークンは、あくまで最後にアクセスされたトークンである
		//実際は、アプリごとにデバイストークンを持つ
		//特に、Android は、アプリごとに、デバイストークンが異なるのだ

		//アプリごとに読み込む初期データが違います
		if ($Applino == "1"){
			//育てゲーム

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7030_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7030_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7030_MEMBIDDVTKN($PiobjRDB_Database);
			}
		}
		if ($Applino == "2"){
			//めくりっこ！

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7031_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7031_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7031_MEMBIDDVTKN($PiobjRDB_Database);
			}
		}
		if ($Applino == "3"){
			//めくりっこ！すーぱー！

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7032_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7032_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7032_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}
		if ($Applino == "4"){
			//クイズ

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7033_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7033_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7033_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}
		if ($Applino == "5"){
			//パネラー

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7034_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7034_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7034_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}
		if ($Applino == "6"){
			//かけっこ！

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7035_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7035_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7035_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}
		if ($Applino == "7"){
			//世直し旅

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7036_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7036_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7036_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}
		if ($Applino == "8"){
			//ビンゴ

			//アプリごとにデバイストークンとオプションを保存します。
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM7037_UNIQKEY($PiobjRDB_Database);
			if ($intRet == 0){
				SQL_INS_ANM7037_UNIQKEY($PiobjRDB_Database);
			}else{
				SQL_UPD_ANM7037_MEMBIDDVTKN($PiobjRDB_Database);
			}

		}

	}



//消費型のアイテム購入はログインが必須
//ログイン済みでなければ購入できないようにしておく必要がある（２重購入の防止、また複数デバイスでの対応の解決のため）
/*

	//５ナンバーのオプション Optional2
	//セッションで取得したサービスフラグに更新します。
	if (strlen($_SESSION['SV2'])>=1 ){

		//VCONでは、基本データの内部課金状態は、意味がない
		//あくまで、何かしらの課金を行っているユーザーであるかどうかの参考にしかならない
		//ここは注意しておく

		if ($_SESSION['SV2']>=1 ){
			//$Sv2 = 1;
			//$PistrMEMBID=$MembID;
			//SQL_UPD_ANM6010_MEMBIDSV2($PiobjRDB_Database);

			$Sv2 = $_SESSION['SV2'];
			$Sv2date = $_SESSION['SV2DATE'];

			//VCONでは、以下のアプリ単位で、内部課金状態を保持する

			//VCONでは、消費型の内部課金なので、レシート情報を保持する必要がある


			//アプリごとに読み込む初期データが違います
			if ($Applino == "1"){
				//育てゲーム

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7030_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7030_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7030_MEMBIDSV2($PiobjRDB_Database);
				}
			}
			if ($Applino == "2"){
				//めくりっこ！

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7031_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7031_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7031_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "3"){
				//めくりっこ！すーぱー！

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7032_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7032_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7032_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "4"){
				//クイズ

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7033_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7033_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7033_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "5"){
				//パネラー

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7034_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7034_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7034_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "6"){
				//かけっこ！

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7035_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7035_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7035_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "7"){
				//世直し旅

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7036_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7036_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7036_MEMBIDSV2($PiobjRDB_Database);
				}

			}
			if ($Applino == "8"){
				//ビンゴ

				//アプリごとにデバイストークンとオプションを保存します。
				$PistrMEMBID=$MembID;
				SQL_CHK_ANM7037_UNIQKEY($PiobjRDB_Database);
				if ($intRet == 0){
					SQL_INS_ANM7037_UNIQKEY($PiobjRDB_Database);
				}else{
					SQL_UPD_ANM7037_MEMBIDSV2($PiobjRDB_Database);
				}

			}



		}




	}

*/




require_once("./phdsp/dsp_anmmainmenu.php");



/////////////



///////////////////////////////////////////////////////////////////////////



?>
