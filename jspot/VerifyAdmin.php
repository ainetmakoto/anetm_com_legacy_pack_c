<?PHP
require_once "adminlogin.php";

//require_once(LB_SQLPATH."/".LB_RDB_Database."/phsql/SQLSPS1011.php");
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLSPS1011.php");

$PistrLOGIN_ID=$auth->getUsername();
//SQL_CHK_SPS1011_LOGIN_IDPASS($PiobjRDB_Database);
$PistrKENSAK = "LOGINID='$PistrLOGIN_ID'";
$PistrKENSAK .= " and STS='10'";
SQL_CHK_SPS1011_ALLKENSAK($PiobjRDB_Database);
if ($intRet == 0){
}else{
	$ref = mysql_fetch_array($sth);
       	$ADMINNAME = $ref['ADMINNAME'];
       	$ADMIN_KHN_ID = $ref['ADMIN_KHN_ID'];
       	$XNkyymd = $ref['NKYYMD'];
       	$XNkytim = $ref['NKYTIM'];

	$_SESSION['ADMIN_KHN_ID'] = $ADMIN_KHN_ID;

	$admin_name = $ADMINNAME;
}


if ($_SESSION['ADMINLOGINFLG'] == 0){
//未ログイン
	//ログインした直後
	$_SESSION['ADMINLOGINFLG']=1;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログインカウンタや、ログイン日時を記録する
	//他、ログイン直後の１回だけの処理をここで行う


	//ログインを更新します。
	
	$PistrADMIN_KHN_ID=$ADMIN_KHN_ID;
	SQL_UPD_SPS1011_LOGIN($PiobjRDB_Database);

}else if ($_SESSION['ADMINLOGINFLG'] == 1){
//ログイン済み
	//ログイン継続中に変更する
	$_SESSION['ADMINLOGINFLG']=2;  //0:未ログイン 1:ログインした 2:ログイン継続

	//ログイン継続している場合に、継続している部分の処理を行います。

}
?>