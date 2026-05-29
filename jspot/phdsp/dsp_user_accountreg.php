<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//メールアドレスがあるか調べます

	//ここで、メールアドレスの重複をチェックする
	$PistrUSEREMAIL=$Useremail;
	SQL_CHK_HTL1050_USEREMAIL($PiobjRDB_Database);
	$sthu = $sth;
	if ($intRet == 0){
	//新規追加する


		//メールアドレスがない場合は、新規に追加します

		$Login = 1;
		$Sts = $PCMEMBSTS_10;

		$Nkyymd = $Trkymd;
		$Nkytim = $Trktim;

		$Userepass = '1234'.$hour.$min.$sec;
		$Userrank = 999;
		$Userlastymd = $Trkymd;

		SQL_INS_HTL1050_UNIQKEY($PiobjRDB_Database);


		//再度メールアドレスを調べます
		$PistrUSEREMAIL=$Useremail;
		SQL_CHK_HTL1050_USEREMAIL($PiobjRDB_Database);
		$sthu = $sth;

	}

	$User_khn_ID = '';
	$Useremail = '';
	$Usersts = '';

	if ($intRet == 0){
	//DBのエラーが発生している
		$InputErrMsg1 = "システムエラーが発生しています。";
		$InputErrMsg2 = " 続行できません。";
		DSP_INPUTERRMSG();
		exit;

	}else{
	//メールアドレスがすでにある
		$ref = mysql_fetch_array($sthu);
        	$Useremail = $ref['USEREMAIL'];
        	$Userpass = $ref['USERPASS'];
        	$User_khn_ID = $ref['USER_KHN_ID'];
        	$Userrank = $ref['USERRANK'];
        	$Usersts = $ref['STS'];
        	$Usernkyymd = $ref['NKYYMD'];
        	$Usernkytim = $ref['NKYTIM'];

	}

//ユーザーIDを記憶取得します
//セッションに記憶します

	$_SESSION['USER_KHN_ID'] = $User_khn_ID;
	$_SESSION['USEREMAIL'] = $Useremail;
	$_SESSION['USERSTS'] = $Usersts;


?>