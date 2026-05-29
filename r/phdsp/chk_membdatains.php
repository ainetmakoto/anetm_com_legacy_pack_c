<?php
//sc=chk_membdatains
//登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6020.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6050.php");




///////////////////////////////////////////




	//まず、ユーザーＩＤを確定します。
	if ($MembID == $PCSYSTEMUSER_99 ) {
	//ユーザーＩＤを採番します。


		//採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
		$PistrKENSAK='';
		$PistrGROUPBY='';
		$PistrORDERBY='';
		$PistrLIMIT='';
		SQL_CHK_RGM6020_ALL($PiobjRDB_Database);


		if ($intRet == 0){

			$MembID = '000000001'.substr($Trktim,0,1);
			//すばやく更新
			SQL_INS_RGM6020_UNIQKEY($PiobjRDB_Database);

		}
		else {


			$ref = mysql_fetch_array($sth);
			//最大シーケンス番号を取得します。
		       	$MaxmembID = $ref['MEMBID'];
			$MaxmembID = substr($MaxmembID,0,9) + 1;
			$MaxmembID = substr($MaxmembID + 1000000000,1,9);
			$MaxmembID = $MaxmembID.substr($sec,0,1);

			$MembID = $MaxmembID;
			//すばやく更新
			SQL_UPD_6020_MEMBID($PiobjRDB_Database);

		}	

	}else{
	//既存のユーザーＩＤを使用します。


	}


	//ここで一旦、ログインできるか確認する
	//引数に値をセット
	$PistrMEMBID = $MembID;		  
	//メンバーＩＤのチェック
	SQL_CHK_RGM6010_MEMBIDALLSTS($PiobjRDB_Database);

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet == 0){
	//新規追加する


		//SQL_INS_6010_MEMBID();

	}else{
	//すでに登録済みの場合は、無視


		$ref = mysql_fetch_array($sth);

        	$OldEmail = $ref['EMAIL'];
        	$OldHname = $ref['HNAME'];
        	$OldPass = $ref['PASS'];
        	$OldYbnno = $ref['YBNNO'];
        	$OldAdrkenID = $ref['ADRKENID'];
        	$OldGp = $ref['GP'];
        	$OldVp = $ref['VP'];
        	$OldBirthdaynen = $ref['BIRTHDAYNEN'];
        	$OldMonthID = $ref['MONTHID'];
        	$OldDayID = $ref['DAYID'];
        	$OldSexID = $ref['SEXID'];
        	$OldSyokuID = $ref['SYOKUID'];
        	$OldJyusyoID = $ref['JYUSYOID'];
        	$OldSyID = $ref['SYID'];
        	$OldImode = $ref['IMODE'];
        	$OldOyamembID = $ref['OYAMEMBID'];

	       	$OldLogin = $ref['LOGIN'];
	       	$OldNkyymd = $ref['NKYYMD'];
	       	$OldNkytim = $ref['NKYTIM'];

		SQL_UPD_RGM6010_MEMBID($PiobjRDB_Database);

		//オプションの入力状況に応じて変化
		//ただし、未設定からの入力に限ります。
		//最低０ＧＰアップします。
		$Gp=$OldGp;
		$Getgp=0;




		//デフォルト値の設定を変更
		$Gp=$Gp+$Getgp;
		SQL_UPD_RGM6010_MEMBGP($PiobjRDB_Database);

		$Getgpf=0+$Getgp;

		//ＧＰログ
//		SQL_INS_RGM6050_GETGP($PiobjRDB_Database);
		SQL_INS_RGM6050_UNIQKEY($PiobjRDB_Database);

		if ($Getgp == 0){
			$Gpmsg='メンテナンスありがとうございます。';
		}else{
			$Gpmsg="オプション設定ありがとうございます。$Getgp GP獲得。";
		}

	}





/////////////////////////////////////////////


?>
