<?PHP
require_once "login.php";

//20171130
//require_once(LB_SQLPATH."/".LB_RDB_Database."/phsql/SQLSPS1011.php");
//require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS4012.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php");
//20171130
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php");

$PistrLOGIN_ID=$auth->getUsername();
//SQL_CHK_SPS1011_LOGIN_IDPASS($PiobjRDB_Database);
$PistrKENSAK = "loginid='$PistrLOGIN_ID'";
$PistrKENSAK .= " and sts='10'";
//SQL_CHK_SPS4012_ALLKENSAK($PiobjRDB_Database);
SQL_CHK_HTL1012_ALLKENSAK($PiobjRDB_Database);
if ($intRet == 0){
}else{
	$ref = mysql_fetch_array($sth);
       	$OPNAMESEI = $ref['opnamesei'];
       	$OPNAMEMEI = $ref['opnamemei'];
       	//$OP_KHN_ID = $ref['OP_KHN_ID'];
       	$HOTELOP_KHN_ID = $ref['jspotop_khn_id'];
       	$CENTER_KHN_ID = $ref['center_khn_id'];
       	//$OFFICE_KHN_ID = $ref['OFFICE_KHN_ID'];
       	$HOTEL_KHN_ID = $ref['jspot_khn_id'];
       	$XNkyymd = $ref['nkyymd'];
       	$XNkytim = $ref['nkytim'];

	$_SESSION['HOTEL_KHN_ID'] = $HOTEL_KHN_ID;
	//$_SESSION['OFFICE_KHN_ID'] = $OFFICE_KHN_ID;
	$_SESSION['CENTER_KHN_ID'] = $CENTER_KHN_ID;
	//$_SESSION['OP_KHN_ID'] = $OP_KHN_ID;
	$_SESSION['HOTELOP_KHN_ID'] = $HOTELOP_KHN_ID;

	$admin_name = $OPNAMESEI." ".$OPNAMEMEI;


	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	//$Office_khn_ID = $_SESSION['OFFICE_KHN_ID'];
	$jspot_khn_id = $_SESSION['HOTEL_KHN_ID'];
	//$Op_khn_ID = $_SESSION['OP_KHN_ID'];
	$jspotop_khn_id = $_SESSION['HOTELOP_KHN_ID'];
	$Centerop_khn_ID = $_SESSION['CENTEROP_KHN_ID'];


	//20180220 add
	//親のホテル画像と名前も取得印字する
	//ここで、ホテル  のサービス IDをチェックする
	$PistrORDERBY  = "";
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$jspot_khn_id."'";
	SQL_CHK_HTL1010_ALLKENSAK($PiobjRDB_Database);
	$PistrORDERBY  = "";
	$PistrKENSAK = "";
	$sthtype = $sth;
	if ($intRet == 0){
	//
		$login_jspotname= "該当なし";
		$login_jspotadr="";
		$login_jspottelno="";
		$login_jspotemail="";
		$login_jspotpict ="";
		$login_jspotimg01 ="";
		$login_jspotimg02 ="";
		$login_jspotimg03 ="";
		$login_jspotimg04 ="";
		$login_jspotimg05 ="";
	}else{
	//
		$row = mysql_fetch_array($sthtype);
		$login_jspotname=$row['jspotname'] .'[' . $row[jspotarea] . ']';
		$login_jspotadr='〒' . $row[jspotzip] . ' ' . $row[jspotadr1]  ;
		$login_jspottelno='TEL : ' . $row[jspotjtelno] ;
		$login_jspotemail= trim($row[jspotemail]) ;
		$login_jspotpict = $row[jspotpict];
		$login_jspotimg01 = $row[jspotimg01];
		$login_jspotimg02 = $row[jspotimg02];
		$login_jspotimg03 = $row[jspotimg03];
		$login_jspotimg04 = $row[jspotimg04];
		$login_jspotimg05 = $row[jspotimg05];

        }


	$_SESSION['LOGIN_HOTELNAME'] = $login_jspotname;
	$_SESSION['LOGIN_HOTELADR'] = $login_jspotadr;
	$_SESSION['LOGIN_HOTELTELNO'] = $login_jspottelno;
	$_SESSION['LOGIN_HOTELEMAIL'] = $login_jspotemail;
	$_SESSION['LOGIN_HOTELPICT'] = $login_jspotpict;
	$_SESSION['LOGIN_HOTELIMG01'] = $login_jspotimg01;
	$_SESSION['LOGIN_HOTELIMG02'] = $login_jspotimg02;
	$_SESSION['LOGIN_HOTELIMG03'] = $login_jspotimg03;
	$_SESSION['LOGIN_HOTELIMG04'] = $login_jspotimg04;
	$_SESSION['LOGIN_HOTELIMG05'] = $login_jspotimg05;
	if ($login_jspotemail == "") $login_jspotemail = "設定なし";
	//20180220 add


}


if ($_SESSION['LOGINFLG'] == 0){
//未ログイン
	//ログインした直後
	$_SESSION['LOGINFLG']=1;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログインカウンタや、ログイン日時を記録する
	//他、ログイン直後の１回だけの処理をここで行う


	//ログインを更新します。
	
	//$PistrOP_KHN_ID=$OP_KHN_ID;
	//$PistrCENTER_KHN_ID=$CENTER_KHN_ID;
	//$PistrOFFICE_KHN_ID=$OFFICE_KHN_ID;
	$PistrCENTER_KHN_ID=$CENTER_KHN_ID;
	$PistrHOTELOP_KHN_ID=$HOTELOP_KHN_ID;
	$PistrHOTEL_KHN_ID=$HOTEL_KHN_ID;
	//SQL_UPD_SPS4012_LOGIN($PiobjRDB_Database);
	SQL_UPD_HTL1012_LOGIN($PiobjRDB_Database);

	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	//$Office_khn_ID = $_SESSION['OFFICE_KHN_ID'];
	$jspot_khn_id = $_SESSION['HOTEL_KHN_ID'];
	//$Op_khn_ID = $_SESSION['OP_KHN_ID'];
	$jspotop_khn_id = $_SESSION['HOTELOP_KHN_ID'];



	//20180220 add
	$login_jspotname = $_SESSION['LOGIN_HOTELNAME'];
	$login_jspotadr = $_SESSION['LOGIN_HOTELADR'];
	$login_jspottelno = $_SESSION['LOGIN_HOTELTELNO'];
	$login_jspotemail = $_SESSION['LOGIN_HOTELEMAIL'];
	$login_jspotpict = $_SESSION['LOGIN_HOTELPICT'];
	$login_jspotimg01 = $_SESSION['LOGIN_HOTELIMG01'];
	$login_jspotimg02 = $_SESSION['LOGIN_HOTELIMG02'];
	$login_jspotimg03 = $_SESSION['LOGIN_HOTELIMG03'];
	$login_jspotimg04 = $_SESSION['LOGIN_HOTELIMG04'];
	$login_jspotimg05 = $_SESSION['LOGIN_HOTELIMG05'];
	if ($login_jspotemail == "") $login_jspotemail = "設定なし";
	//20180220 add


}else if ($_SESSION['LOGINFLG'] == 1){
//ログイン済み
	//ログイン継続中に変更する
	$_SESSION['LOGINFLG']=2;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログイン継続している場合に、継続している部分の処理を行います。

	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	//$Office_khn_ID = $_SESSION['OFFICE_KHN_ID'];
	//$Op_khn_ID = $_SESSION['OP_KHN_ID'];
	$jspot_khn_id = $_SESSION['HOTEL_KHN_ID'];
	$jspotop_khn_id = $_SESSION['HOTELOP_KHN_ID'];


	//20180220 add
	$login_jspotname = $_SESSION['LOGIN_HOTELNAME'];
	$login_jspotadr = $_SESSION['LOGIN_HOTELADR'];
	$login_jspottelno = $_SESSION['LOGIN_HOTELTELNO'];
	$login_jspotemail = $_SESSION['LOGIN_HOTELEMAIL'];
	$login_jspotpict = $_SESSION['LOGIN_HOTELPICT'];
	$login_jspotimg01 = $_SESSION['LOGIN_HOTELIMG01'];
	$login_jspotimg02 = $_SESSION['LOGIN_HOTELIMG02'];
	$login_jspotimg03 = $_SESSION['LOGIN_HOTELIMG03'];
	$login_jspotimg04 = $_SESSION['LOGIN_HOTELIMG04'];
	$login_jspotimg05 = $_SESSION['LOGIN_HOTELIMG05'];
	if ($login_jspotemail == "") $login_jspotemail = "設定なし";
	//20180220 add

}
?>