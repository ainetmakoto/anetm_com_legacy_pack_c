<?php
//sc=chk_kmembdatains
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6020.php");




///////////////////////////////////////////



	//まず、ユーザーＩＤを確定します。
	if ($MembID == $PCSYSTEMUSER_99 ) {
	//ユーザーＩＤを採番します。


		//採番方法は、９桁シーケンス番号と時刻の秒１の位です。（合計１０桁）
		$PistrKENSAK='';
		$PistrGROUPBY='';
		$PistrORDERBY='';
		$PistrLIMIT='';
		SQL_CHK_ANM6020_ALL($PiobjRDB_Database);


		if ($intRet == 0){

			$MembID = '000000001'.substr($Trktim,0,1);
			//すばやく更新
			SQL_INS_ANM6020_UNIQKEY($PiobjRDB_Database);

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
			SQL_UPD_ANM6020_MEMBID($PiobjRDB_Database);

		}	

	}else{
	//既存のユーザーＩＤを使用します。


	}


	//ここで一旦、ログインできるか確認する
	//引数に値をセット
	$PistrMEMBID = $MembID;		  
	//メンバーＩＤのチェック
	SQL_CHK_ANM6000_MEMBIDALLSTS($PiobjRDB_Database);


    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet == 0){
	//新規追加する


		//ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_ANM6000_EMAIL($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加する
	
		}else{
		//メールアドレスがすでにある

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

		}


		//ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_ANM6010_EMAIL($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加する
	
		}else{
		//メールアドレスがすでにある

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

		}

		$Login = 1;
		$Membsts = $PCMEMBSTS_10;

	    	$Nkyymd = $Loginymd;
    		$Nkytim = $Logintim;

		//////$Vp=0;

		$Gp=0;
		$Vp=0;


		//SQL_INS_ANM6000_MEMBID($PiobjRDB_Database);
		SQL_INS_ANM6000_UNIQKEY($PiobjRDB_Database);


		//検索の実行
		$PistrMEMBID = $MembID;
		SQL_CHK_ANM6000_MEMBID($PiobjRDB_Database);

		$sthu = $sth;
		if ($intRet == 0){
		//ユーザー該当なし

	        	$Email = '';
	        	$Hname = '';
	        	$Pass = '';
	        	$Ybnno = '';
	        	$AdrkenID = '0';
	        	$Gp = '';
	        	$Vp = '';
	        	$Birthdaynen = '';
	        	$MonthID = '0';
	        	$DayID = '0';
	        	$SexID = '0';
	        	$SyokuID = '0';
	        	$JyusyoID = '0';
	        	$Imode = '';
	        	$OyamembID = $PCSYSTEMUSER_99;



		}else{
		//ユーザー該当あり


			$ref = mysql_fetch_array($sthu);
	        	$Email = $ref['EMAIL'];
	        	$Hname = $ref['HNAME'];
	        	$Pass = $ref['PASS'];
	        	$Ybnno = $ref['YBNNO'];
	        	$AdrkenID = $ref['ADRKENID'];
	        	$Gp = $ref['GP'];
	        	$Vp = $ref['VP'];
	        	$Birthdaynen = $ref['BIRTHDAYNEN'];
	        	$MonthID = $ref['MONTHID'];
	        	$DayID = $ref['DAYID'];
	        	$SexID = $ref['SEXID'];
	        	$SyokuID = $ref['SYOKUID'];
	        	$JyusyoID = $ref['JYUSYOID'];
	        	$Imode = $ref['IMODE'];
	        	$OyamembID = $ref['OYAMEMBID'];


		       	$Login = $ref['LOGIN'];
		       	$Nkyymd = $ref['NKYYMD'];
		       	$Nkytim = $ref['NKYTIM'];



		}


		//仮登録完了のメールを発信する
		//require "$PCMOJPATH/MAIL/MAIL_KMEMBTRK.CGI";
		//MAIL_KMEMBTRK();

	}else{
	//すでに登録済みの場合は、無視


	}










/////////////////////////////////////////////


?>
