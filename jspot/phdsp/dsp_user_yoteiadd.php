<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_USER_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN


// 予定があるか調べます
	//ここで、ホテル IDをチェックする
	$PistrHOTEL_KHN_ID=$Hotel_khn_ID;
	SQL_CHK_HTL1010_HOTEL_KHN_ID($PiobjRDB_Database);
	$sthu = $sth;
	if ($intRet == 0){
	//新規追加する
	}else{
	//取得します
		$ref = mysql_fetch_array($sthu);
        	$Hotelname = $ref['HOTELNAME'];
        	$Hotelsts = $ref['STS'];
        	$Hotelnkyymd = $ref['NKYYMD'];
        	$Hotelnkytim = $ref['NKYTIM'];
	}

	//ここで、ホテル  のサービス IDをチェックする
	$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$sthu = $sth;
	if ($intRet == 0){
	//新規追加する
	}else{
	//取得します
		$ref = mysql_fetch_array($sthu);
        	$Svstimename = $ref['SVSTIMENAME'];
        	$Svstimeprice = $ref['SVSTIMEPRICE'];
        	$Svstimesel = $ref['SVSTIMESEL'];
        	$Svstimemin = $ref['SVSTIMEMIN'];
        	$Svstimeendtime = $ref['SVSTIMEENDTIME'];
        	$Svstimests = $ref['STS'];
        	$Svstimenkyymd = $ref['NKYYMD'];
        	$Svstimenkytim = $ref['NKYTIM'];
	}

	//ここで、ホテル  のサービス IDをチェックする
	$PistrSVSTYPE_KHN_ID=$Svstype_khn_ID;
	SQL_CHK_HTL1040_SVSTYPE_KHN_ID($PiobjRDB_Database);
	$sthu = $sth;
	if ($intRet == 0){
	//新規追加する
	}else{
	//取得します
		$ref = mysql_fetch_array($sthu);
        	$Svstypename = $ref['SVSTYPENAME'];
        	$Svstypesuryo = $ref['SVSTYPESURYO'];
        	$Svstype_Hotel_khn_ID = $ref['HOTEL_KHN_ID'];
        	$Svstypests = $ref['STS'];
        	$Svstypenkyymd = $ref['NKYYMD'];
        	$Svstypenkytim = $ref['NKYTIM'];
	}


	//ここでこの条件にマッチする予定をこのお客様がすでにとられているかを確認する
	$PistrALLKENSAK  = '';
	$PistrALLKENSAK .= "USER_KHN_ID";


	//ここでこの条件にマッチする予定にあきがあるかを確認する 

	//まだ空きがあれば、予定に追加します 

	//予定に空きがなければ、ユーザーもその旨を伝えます 


/*
	//ここで、ホテル  のサービス IDをチェックする
	$PistrRESERV_KHN_ID=$Reserv_khn_ID;
	SQL_CHK_HTL1020_RESERV_KHN_ID($PiobjRDB_Database);
	$sthu = $sth;
	if ($intRet == 0){
	//新規追加する
	}else{
	//取得します
		$ref = mysql_fetch_array($sthu);
        	$Reservorder = $ref['RESERVORDER'];
        	$Reservcmnt = $ref['RESERVCMNT'];
        	$Reserv_User_khn_ID = $ref['USER_KHN_ID'];
        	$Reserv_Svstime_khn_ID = $ref['SVSTIME_KHN_ID'];
        	$Reserv_Svstype_khn_ID = $ref['SVSTYPE_KHN_ID'];
        	$Reservsts = $ref['STS'];
        	$Reservlat = $ref['RESERVLAT'];
        	$Reservlon = $ref['RESERVLON'];
        	$Reservacc = $ref['RESERVACC'];
        	$Reservstrymd = $ref['STRYMD'];
        	$Reservstrtim = $ref['STRTIM'];
        	$Reservendymd = $ref['ENDYMD'];
        	$Reservendtim = $ref['ENDTIM'];
	}
*/

//メールアドレスがない場合は、新規に追加へ誘導します 


//ユーザーIDを記憶取得します
//セッションに記憶します



?>