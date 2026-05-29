<?php
//sc=chk_kmbmembdatains
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6050.php");



///////////////////////////////////////////




	//ここで一旦、ログインできるか確認する
	//引数に値をセット
	$PistrMEMBID = $MembID;		  
	//メンバーＩＤのチェック
	SQL_CHK_ANM6000_MEMBIDALLSTS($PiobjRDB_Database);
	$sthm=$sth;


    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet == 0){
	//無視

		//すでに登録している場合は、メールを配信しません。
		$SudeTrkFlg=1;

	}else{
	//新規追加する


		$ref = mysql_fetch_array($sthm);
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
        	$SyID = $ref['SYID'];


		$MYbnno=$Ybnno;
		$MBirthdaynen=$Birthdaynen;
		$MHname=$Hname;
		$MEmail=$Email;
		$MPass=$Pass;


		$Ybnno=COV_SINGQSTR($Ybnno);
		$AdrkenID=COV_SINGQSTR($AdrkenID);
		$SyokuID=COV_SINGQSTR($SyokuID);
		$Birthdaynen=COV_SINGQSTR($Birthdaynen);
		$MonthID=COV_SINGQSTR($MonthID);
		$DayID=COV_SINGQSTR($DayID);
		$SexID=COV_SINGQSTR($SexID);
		$Hname=COV_SINGQSTR($Hname);
		$Email=COV_SINGQSTR($Email);
		$Pass=COV_SINGQSTR($Pass);




		//ここで、メールアドレスの重複をチェックする
		$PistrEMAIL=$Email;
		SQL_CHK_ANM6010_EMAIL($PiobjRDB_Database);
		if ($intRet == 0){
		//新規追加する
	
			$Login = 1;
			$Membsts = $PCMEMBSTS_10;

		    	$Nkyymd = $Loginymd;
	    		$Nkytim = $Logintim;

			//SQL_DEL_6010_MEMBID();









			//オプションの入力状況に応じて変化
			//最低１０００ＧＰアップします。
			$Gp=0;
			$Getgp=0;



			//デフォルト値の設定を変更
			$Gp=$Gp+$Getgp;
			SQL_UPD_ANM6010_MEMBGP($PiobjRDB_Database);

			$Getgpf=0+$Getgp;

			//ＧＰログ
			//SQL_INS_ANM6050_GETGP($PiobjRDB_Database);
			SQL_INS_ANM6050_UNIQKEY($PiobjRDB_Database);




			//SQL_INS_ANM6010_MEMBID($PiobjRDB_Database);
			SQL_INS_ANM6010_UNIQKEY($PiobjRDB_Database);

		}else{
		//メールアドレスがすでにある

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();

		}
	

		//仮登録完了のメールを発信する
		//require "$PCMOJPATH/MAIL/MAIL_KMEMBTRK.CGI";
		//MAIL_KMEMBTRK();




		$Ybnno=$MYbnno;
		$Birthdaynen=$MBirthdaynen;
		$Hname=$MHname;
		$Email=$MEmail;
		$Pass=$MPass;


		if ($SyID == $PCSYID_10){


			//ここで一旦、ログインできるか確認する
			//引数に値をセット
			$PistrMEMBID = $OyamembID;		  
			//メンバーＩＤのチェック
			SQL_CHK_ANM6010_MEMBIDALLSTS($PiobjRDB_Database);
			$sthm=$sth;

			if ($intRet == 0){
			//無視

			}else{
			//新規追加する

				$ref = mysql_fetch_array($sthm);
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


				//紹介者に連絡します。
				//本登録メールを配信します。
				//require "$PCMOJPATH/MAIL/MAIL_OYAMEMBTRK.CGI";
				//MAIL_OYAMEMBTRK();


				////紹介した親にボーナスを配当します
				$MembIDNOW=$MembID;

				$MembID=$OyamembID;
				
				$Getgp=1000000;
				//デフォルト値の設定を変更
				$Addgp=$Getgp;
				$PistrMEMBID=$MembID;
				SQL_UPD_ANM6010_MEMBADDGP($PiobjRDB_Database);

				$Getgpf=0+$Getgp;

				//ＧＰログ
				//SQL_INS_ANM6050_GETGP($PiobjRDB_Database);
				SQL_INS_ANM6050_UNIQKEY($PiobjRDB_Database);


				$MembID=$MembIDNOW;
			}

		}


	}

	$PistrMEMBID = $MembID;		  
	SQL_DEL_ANM6000_MEMBID($PiobjRDB_Database);






/////////////////////////////////////////////


?>
