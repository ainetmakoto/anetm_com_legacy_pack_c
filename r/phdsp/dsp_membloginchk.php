<?php
//sc=dsp_newmembtrkok
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");


$htmldatas = '';


/////////////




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
	SQL_CHK_RGM6010_EMAILPASSALLSTS($PiobjRDB_Database);


	if ($intRet == 0){
	//メンバー該当なし



		//ユーザーＩＤのみで検索をします
		$PistrEMAIL=$Email;
		SQL_CHK_RGM6010_EMAIL($PiobjRDB_Database);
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
	SQL_UPD_RGM6010_MEMBLOGIN($PiobjRDB_Database);

$Remote_addr = $_SERVER['REMOTE_ADDR'];
$Http_referer = $_SERVER['HTTP_REFERER'];
$Http_user_agent = $_SERVER['HTTP_USER_AGENT'];

	$PistrMEMBID=$MembID;
	SQL_CHK_RGM6012_UNIQKEY($PiobjRDB_Database);
	if ($intRet == 0){
		SQL_INS_RGM6012_UNIQKEY($PiobjRDB_Database);
	}else{
		SQL_UPD_RGM6012_UNIQKEY($PiobjRDB_Database);
	}

	//メインメニューを表示する
	//require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
	//DSP_RGMMAINMENU();


	//セッションで取得したデバイストークンに更新します。
	if (strlen($_SESSION['DVTKN'])>16
	&& strlen($_SESSION['DVTKNTYPE'])>0 ){

		$Dvtkn = $_SESSION['DVTKN'];
		$Dvtkntype = $_SESSION['DVTKNTYPE'];


		//
		$PistrMEMBID=$MembID;
		SQL_UPD_RGM6010_MEMBIDDVTKN($PiobjRDB_Database);

	}


	//５ナンバーのオプション Optional2
	//セッションで取得したサービスフラグに更新します。
	if (strlen($_SESSION['SV2'])==1 ){

		if ($_SESSION['SV2']==1 ){
			$Sv2 = 1;
			$PistrMEMBID=$MembID;
			SQL_UPD_RGM6010_MEMBIDSV2($PiobjRDB_Database);
		}


	}


require_once("./phdsp/dsp_rgmmainmenu.php");



/////////////



///////////////////////////////////////////////////////////////////////////



?>
