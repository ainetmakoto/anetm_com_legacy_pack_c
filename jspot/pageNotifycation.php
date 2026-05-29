<?PHP

//20171130
/*
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS9010.php");
*/

$NOTIFI_C1_HATARAKERU = '0';
$NOTIFI_C1_HATARAKENAI = '0';
$NOTIFI_C1_MIKAI = '0';
$_SESSION['NOTIFI_C1_HATARAKERU'] = '0';
$_SESSION['NOTIFI_C1_HATARAKENAI'] = '0';
$_SESSION['NOTIFI_C1_MIKAI'] = '0';


//20171130
/*
$PistrKENSAK = " ORDER_KHN_ID in (select ORDER_KHN_ID from SPS_ORDER_KHN where STS ='20')";
SQL_CHK_SPS9010_IN9011_ALL($PiobjRDB_Database);
*/
//20171130
$PistrKENSAK = "";
if ($intRet == 0){
}else{
	$sthroop=$sth;
	while($ref = mysql_fetch_array($sthroop)) {

	       	$NOTIFI_HELPREPFLG = $ref['HELPREPFLG'];
	       	$NOTIFI_C1 = $ref['C1'];

		if ($NOTIFI_HELPREPFLG == "1"){
		//“­‚¯‚é‰ñ“š
			$NOTIFI_C1_HATARAKERU = $NOTIFI_C1;
			$_SESSION['NOTIFI_C1_HATARAKERU'] = $NOTIFI_C1;
		}
		if ($NOTIFI_HELPREPFLG == "2"){
		//“­‚¯‚È‚¢‰ñ“š
			$NOTIFI_C1_HATARAKENAI = $NOTIFI_C1;
			$_SESSION['NOTIFI_C1_HATARAKENAI'] = $NOTIFI_C1;
		}
		if ($NOTIFI_HELPREPFLG == "0"){
		//“­‚¯‚È‚¢‰ñ“š
			$NOTIFI_C1_MIKAI = $NOTIFI_C1;
			$_SESSION['NOTIFI_C1_MIKAI'] = $NOTIFI_C1;
		}


	}

}


?>