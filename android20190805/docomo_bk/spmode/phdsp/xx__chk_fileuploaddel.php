<?php
//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

//ランキングプログラム

$htmlbody = '';


//送られてきた、端末ＩＤとプラットフォームが登録されているかをまず、調べます。
$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;

//ソなどの化け対策
//$Listdtl =  str_replace("\\","\\\\",$Listdtl);
//$Listdtl =  str_replace("\\","\\\\",$Listdtl);
//$Listdtl =  str_replace("\\","",$Listdtl);
//$Listdtl =  str_replace("makobakebousi_bousimako","\\",$Listdtl);

$PistrKENSAK = "";
$PistrGROUPBY = "";
$PistrORDERBY = "";
$PistrLIMIT = "";
SQL_CHK_DCM6010_UNIQKEY($PiobjDCMDB_Database);
$PistrKENSAK = "";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
if ($intRet ==0){

	$htmldatas = "NG\nNodadta $Tancd $Pratfrom";

}else{


	$ref = mysql_fetch_array($sth);
	$ChkAcval = $ref['ACVAL'];


}


$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;
$PistrFILENAME = $Filename;

//echo "Tancd=$Tancd Pratfrom=$Pratfrom Filename=$Filename Filetype=$Filetype\n<br/>";

$PistrKENSAK = "";
$PistrGROUPBY = "";
$PistrORDERBY = "";
$PistrLIMIT = "";
SQL_CHK_DCM6012_UNIQKEY($PiobjDCMDB_Database);
$PistrKENSAK = "";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
if ($intRet ==0){





}else{


	if ($ChkAcval == $Acval){


		//ファイルを削除します。
		SQL_DEL_DCM6012_UNIQKEYDEL($PiobjDCMDB_Database);

		//ファイルを削除します
		del_usrfile($Tancd,$Pratfrom,$Filetype,$Filename,$Filedtlname);


		//アップロードカウンタをプラス１
		SQL_UPD_DCM6010_MEMBSCRUPLOADCNTADD($PiobjDCMDB_Database);


	}



}




if ($ChkAcval == $Acval){
	$htmldatas = "OK\nDTL=$Dtlfilename";

	$PistrACVAL = $hour.$sec.$year.$mon.$mday.$min;
	SQL_UPD_DCM6010_MEMBACVAL($PiobjDCMDB_Database);

}else{
	$htmldatas = "NG\n$ChkAcval == $Acval";
}
echo $htmldatas;



//ユーザーのファイルをサーバーから削除します。
function del_usrfile($Tancd,$Pratfrom,$Filetype,$Filename,$Filedtlname) {

	$uploaddir = './usrtmp';

	//アップロードディレクトリ
	if ($Filetype == '1'){
		$uploaddir .= '/scr';
	}else if ($Filetype == '2'){
		$uploaddir .= '/vim';
	}else{
		$htmldatas = "NG\nFiletype $Filetype";
		echo $htmldatas;
		exit;
	}

	$uploaddir=$uploaddir.'/'.$Pratfrom.'_'.$Tancd.'/';

	//echo $uploaddir;

	//さらに、ユーザーの端末ＩＤでディレクトリを作成します。
	//mkdir ($uploaddir,0777,true);
	mkdir ($uploaddir,0777,true);
	chmod($uploaddir, 0777);

	$filenamepath = $uploaddir.$Filename;
	if ( file_exists($filenamepath) ) {
		unlink($filenamepath) ;
	}

	$filenamedtlpath = $uploaddir.$Filedtlname;
	if ( file_exists($filenamedtlpath) ) {
		unlink($filenamedtlpath) ;
	}


}

?>
