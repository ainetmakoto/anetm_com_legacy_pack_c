<?PHP
require_once "centerlogin.php";

//require_once(LB_SQLPATH."/".LB_RDB_Database."/phsql/SQLSPS1011.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS2011.php");

$PistrLOGIN_ID=$auth->getUsername();
//SQL_CHK_SPS1011_LOGIN_IDPASS($PiobjRDB_Database);
$PistrKENSAK = "loginid='$PistrLOGIN_ID'";
$PistrKENSAK .= " and sts='10'";
SQL_CHK_SPS2011_ALLKENSAK($PiobjRDB_Database);
if ($intRet == 0){
}else{
	$ref = mysql_fetch_array($sth);
       	$OPNAMESEI = $ref['opnamesei'];
       	$OPNAMEMEI = $ref['opnamemei'];
       	$CENTEROP_KHN_ID = $ref['centerop_khn_id'];
       	$CENTER_KHN_ID = $ref['center_khn_id'];
       	$XNkyymd = $ref['nkyymd'];
       	$XNkytim = $ref['nkytim'];

	$_SESSION['CENTER_KHN_ID'] = $CENTER_KHN_ID;
	$_SESSION['CENTEROP_KHN_ID'] = $CENTEROP_KHN_ID;

	$admin_name = $OPNAMESEI." ".$OPNAMEMEI;

	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	$Centerop_khn_ID = $_SESSION['CENTEROP_KHN_ID'];

}


if ($_SESSION['CENTERLOGINFLG'] == 0){
//未ログイン
	//ログインした直後
	$_SESSION['CENTERLOGINFLG']=1;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログインカウンタや、ログイン日時を記録する
	//他、ログイン直後の１回だけの処理をここで行う


	//ログインを更新します。
	
	$PistrCENTEROP_KHN_ID=$CENTEROP_KHN_ID;
	$PistrCENTER_KHN_ID=$CENTER_KHN_ID;
	SQL_UPD_SPS2011_LOGIN($PiobjRDB_Database);

	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	$Centerop_khn_ID = $_SESSION['CENTEROP_KHN_ID'];

}else if ($_SESSION['CENTERLOGINFLG'] == 1){
//ログイン済み
	//ログイン継続中に変更する
	$_SESSION['CENTERLOGINFLG']=2;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログイン継続している場合に、継続している部分の処理を行います。

	$Center_khn_ID = $_SESSION['CENTER_KHN_ID'];
	$Centerop_khn_ID = $_SESSION['CENTEROP_KHN_ID'];

}
?>