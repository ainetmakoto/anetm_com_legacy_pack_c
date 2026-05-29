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

	SQL_UPD_DCM6010_UNIQKEY($PiobjDCMDB_Database);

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



	//サブディレクトリを決定します。
	$Subdir = '00';
	//$Filetype = 1;

	//ファイルを保存します
	$Dtlfilename = mak_usrfile($Tancd,$Pratfrom,$Filetype);

	SQL_INS_DCM6012_UNIQKEY($PiobjDCMDB_Database);


}else{


	if ($ChkAcval == $Acval){

		//SQL_UPD_DCM6012_UNIQKEY($PiobjDCMDB_Database);

		//ファイルを保存します
		$Dtlfilename = mak_usrfile($Tancd,$Pratfrom,$Filetype);

		SQL_UPD_DCM6012_UNIQKEY($PiobjDCMDB_Database);

		//アップロードカウンタをプラス１
		SQL_UPD_DCM6010_MEMBSCRUPLOADCNTADD($PiobjDCMDB_Database);


	}



}



//実際のスコアにある１秒あたりの最大の鍵盤を押す回数を調べます。
$Downpath = "./usrtmp/scr/".$Pratfrom.'_'.$Tancd.'/'.$Filename;
$DownDtlpath = "./usrtmp/scr/".$Pratfrom.'_'.$Tancd.'/'.$Dtlfilename;

//fgetcsvの場合 
//fgetcsv(handle,length,delimiter,enclosure,escape) 
$file = fopen($Downpath,"r"); 

$w_maxscrkeyhit=0;
$Maxscrkeyhit=0;
$byousu=0;
$old_byousu=0;

while(!feof($file)){ 

    $str = fgetcsv($file); 

    //print "$str[0]"; 
    //print "$str[1]<BR>"; 

	$byousu=floor($str[0]);

	if ($byousu == $old_byousu){
		//同じ秒数である
		$w_maxscrkeyhit++;
		if ($w_maxscrkeyhit > $Maxscrkeyhit){

			$Maxscrkeyhit = $w_maxscrkeyhit;
		}
	}else {
		$w_maxscrkeyhit=0;
		$old_byousu = $byousu;
	}

} 


fclose($file); 

SQL_UPD_DCM6012_MEMBMAXSCRKEYHIT($PiobjDCMDB_Database);

//////////////////////////////////////////////////////////////////////////

if ($ChkAcval == $Acval){
	$htmldatas = "OK\nDTL=$Dtlfilename";

	$PistrACVAL = $hour.$sec.$year.$mon.$mday.$min;
	SQL_UPD_DCM6010_MEMBACVAL($PiobjDCMDB_Database);

}else{
	$htmldatas = "NG\n";
}
echo $htmldatas;




//ユーザーのファイルをサーバーに書き込みます。
function mak_usrfile($Tancd,$Pratfrom,$Filetype) {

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

	//アップロードされたファイルを受け取ります。
	$file = basename($_FILES['userfile_file']['name']);
	$uploadfile = $uploaddir . $file;
	if (move_uploaded_file($_FILES['userfile_file']['tmp_name'], $uploadfile)) {
	}else{
		$htmldatas = "NG\nfile1 0 $file  _FILES".($_FILES['userfile_file']['tmp_name']);
		echo $htmldatas;
		exit;
	}

	//アップロードされたファイルを受け取ります。
	$file = basename($_FILES['userfile_dtl']['name']);
	$uploadfile = $uploaddir . $file;
	if (move_uploaded_file($_FILES['userfile_dtl']['tmp_name'], $uploadfile)) {
	}else{
		$htmldatas = "NG\nfile2 0";
		echo $htmldatas;
		exit;
	}

	//ディテールファイルの名前は、マルチバイトの中のファイル名から取得します。
	$Dtlfilename = $file;

	//名前が文字化けしてしまっているので、ファイルから読み取ります
	//$Listdtl = readfile ($uploadfile) ;


	return $Dtlfilename;

}

?>
