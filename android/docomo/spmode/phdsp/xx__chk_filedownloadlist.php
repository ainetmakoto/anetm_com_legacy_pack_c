<?php
//SQL ロード
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6010.php");
require_once("$PCSQLPATH/$PC_strDCMDB_Database/phsql/SQLDCM6012.php");

//ランキングプログラム

$htmlbody = '';
$htmllist ="";


//送られてきた、端末ＩＤとプラットフォームが登録されているかをまず、調べます。
$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;




//echo "Tancd=$Tancd Pratfrom=$Pratfrom Filename=$Filename Filetype=$Filetype\n<br/>";

$PistrKENSAK = " MAXSCRKEYHIT <= 10 ";
$PistrGROUPBY = "";
$PistrORDERBY = "TRKYMD desc,TRKTIM desc";
$PistrLIMIT = "300";
SQL_CHK_DCM6012_ALLKENSAK($PiobjDCMDB_Database);
$PistrKENSAK = "";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
if ($intRet ==0){

	$htmllist = "nodata";

}else{

//一覧を取得して表示します。

	$mainsth = $sth;

	while($ref = mysql_fetch_array($mainsth)) {

		//取得します。
		$VTancd = $ref['TANCD'];
		$VPratfrom = $ref['PRATFROM'];
		$VListdtl = $ref['LISTDTL'];
		$VFilename = $ref['FILENAME'];
		$VDtlfilename = $ref['DTLFILENAME'];
		$VSubdir = $ref['SUBDIR'];
		$VFiletype = $ref['FILETYPE'];
		$VDownloadcnt = $ref['DOWNLOADCNT'];
		$VLastdownloadymd = $ref['LASTDOWNLOADYMD'];
		$VLangueg = $ref['LANGUEG'];


		$PistrTANCD = $VTancd;
		$PistrPRATFROM = $VPratfrom;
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
		}else{

			$ref = mysql_fetch_array($sth);
			$VHname = $ref['HNAME'];

			if ($VFiletype == '1'){
				$Downurl = "http://www.anetm.com/vim/usrtmp/scr/".$VPratfrom.'_'.$VTancd.'/'.$VFilename;
				$DownDtlurl = "http://www.anetm.com/vim/usrtmp/scr/".$VPratfrom.'_'.$VTancd.'/'.$VDtlfilename;
				//セパレータの文字列 kanma6_1mako,mako1_6kanma
				$htmllist .= "$VTancd"."kanma6_1mako,mako1_6kanma"."$VPratfrom"."kanma6_1mako,mako1_6kanma"."$VFilename"."kanma6_1mako,mako1_6kanma"."$Downurl"."kanma6_1mako,mako1_6kanma"."$DownDtlurl"."kanma6_1mako,mako1_6kanma"."$VListdtl ($VHname)"."kanma6_kaigyo_6kanma";
			}else if  ($VFiletype == '2'){
				$Downurl = "http://www.anetm.com/vim/usrtmp/scr/".$VPratfrom.'_'.$VTancd.'/'.$VFilename;
				$DownDtlurl = "http://www.anetm.com/vim/usrtmp/scr/".$VPratfrom.'_'.$VTancd.'/'.$VDtlfilename;
				//セパレータの文字列 kanma6_1mako,mako1_6kanma
				$htmllist .= "$VTancd"."kanma6_1mako,mako1_6kanma"."$VPratfrom"."kanma6_1mako,mako1_6kanma"."$VFilename"."kanma6_1mako,mako1_6kanma"."$Downurl"."kanma6_1mako,mako1_6kanma"."$DownDtlurl"."kanma6_1mako,mako1_6kanma"."$VListdtl ($VHname)"."kanma6_kaigyo_6kanma";
			}

		}



	}

}


$PistrTANCD = $Tancd;
$PistrPRATFROM = $Pratfrom;


//if ($ChkAcval == $Acval){
	$htmldatas = "OK\n$htmllist";
//	$htmldatas = "OK\n00";

//	$PistrACVAL = $hour.$sec.$year.$mon.$mday.$min;
//	SQL_UPD_DCM6010_MEMBACVAL($PiobjDCMDB_Database);
//
//}else{
//	$htmldatas = "NG\n$ChkAcval == $Acval";
//}
echo $htmldatas;



//ユーザーのファイルをサーバーに書き込みます。
function get_usrfile($Tancd,$Pratfrom,$Filetype) {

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

	$file = basename($_FILES['userfile_dtl']['name']);
	$uploadfile = $uploaddir . $file;

}


?>
