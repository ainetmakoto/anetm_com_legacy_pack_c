<?php
//sc=dsp_usernameupd
//アプリ処理api

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS8010.php");

require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS6011.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7010.php");
require_once("$PCSQLPATH/$PC_strT2SDB_Database/phsql/SQLTSS7011.php");

$htmlbody='';
$htmlbodylist='';

//デモなのでグループは固定
$grpid='01';

//if (strlen($SUID)>=29){

	$PistrKENSAK="";
	$PistrKENSAK .= " TANID = '$tanid'";
//	$PistrKENSAK .= " and GRPID = '$grpid'";
	SQL_CHK_TSS6011_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){
		$htmlbody .="ret=ng\n";

	}else{

		//あれば、
		//$htmlbody .= "ret=ok\n";



			$PistrKENSAK="";
			$PistrKENSAK .= " GRPID = '$grpid'";
			SQL_CHK_TSS7010_ALLKENSAK($PiobjT2SDB_Database);
			if ($intRet ==0){
			}else{


				$sthTSS7010 = $sth;


				while($refTSS7010 = mysql_fetch_array($sthTSS7010)) {

					$Grpid = $refTSS7010['GRPID'];


					$PistrKENSAK="";
					$PistrKENSAK .= " GRPID = '$Grpid'";
					SQL_CHK_TSS7011_ALLKENSAK($PiobjT2SDB_Database);
					if ($intRet ==0){
					}else{


						$sthTSS7011 = $sth;

	
						while($refTSS7011 = mysql_fetch_array($sthTSS7011)) {

							$Appid = $refTSS7011['APPID'];


							$PistrKENSAK="";
							$PistrKENSAK .= " APPID = '$Appid'";
							SQL_CHK_TSS8010_ALLKENSAK($PiobjT2SDB_Database);
							if ($intRet ==0){

							}else{

								$sthTSS8010 = $sth;

								$refTSS8010 = mysql_fetch_array($sthTSS8010);

								$Apppkgname = $refTSS8010['APPPKGNAME'];
								$Appver = $refTSS8010['APPVER'];
								$Appupdflg = $refTSS8010['APPUPDFLG'];
								$Appname = $refTSS8010['APPNAME'];
								//$Appicon = $refTSS8010['APPICON'];

//pkgname	（pkgname の括り）繰り返します
//pkgnamepkg	パッケージ名
//pkgnamever	パッケージのバージョン
//pkgnamepflg	パッケージの必須フラグ
//pkgnameuflg	パッケージの更新フラグ
//pkgnamejflg	パッケージの準拠アプリフラグ
//pkgnamedtlurl	パッケージの説明ページURLリンク
//pkgnamep	パッケージの決済の有無
//pkgnamesdkver	パッケージが動作するＯＳ最低バージョン
//pkgnameicon	アプリケーションアイコン
//pkgnameappname	アプリケーション名称



								$htmlbodylist .= "<pkgname>";
								$htmlbodylist .= "<pkgnamepkg>$Apppkgname</pkgnamepkg>";
								$htmlbodylist .= "<pkgnamever>$Appver</pkgnamever>";
								$htmlbodylist .= "<pkgnamepflg>$Appupdflg</pkgnamepflg>";
								$htmlbodylist .= "<pkgnameuflg>$Appupdflg</pkgnameuflg>";
								$htmlbodylist .= "<pkgnamejflg>$Appupdflg</pkgnamejflg>";


								if ($Apppkgname == 'com.t2app1.www.mainapp'){
									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app1.html</pkgnamedtlurl>";
								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app2.html</pkgnamedtlurl>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app3.html</pkgnamedtlurl>";
								}


								$htmlbodylist .= "<pkgnamep>$Appupdflg</pkgnamep>";
								$htmlbodylist .= "<pkgnamesdkver>$Appupdflg</pkgnamesdkver>";
								if ($Apppkgname == 'com.t2app1.www.mainapp'){
									$htmlbodylist .= "<pkgnameicon>https://www.anetm.com/ntj/t2sxml/images/demo1_100.png</pkgnameicon>";
								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
									$htmlbodylist .= "<pkgnameicon>https://www.anetm.com/ntj/t2sxml/images/demo2_100.png</pkgnameicon>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<pkgnameicon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</pkgnameicon>";
								}
								$htmlbodylist .= "<pkgnameappname>$Appname</pkgnameappname>";
								$htmlbodylist .= "</pkgname>";

								//$htmlbodylist .= "$Apppkgname=$Appver=$Appupdflg\n";


							}

						}
					}

				}



			}



		//あれば、
		if (strlen($htmlbodylist)>0){
			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ok</ret>";
			$htmlbody .= $htmlbodylist;
			$htmlbody .= "</data>";


		}else{

			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ng</ret>";
			$htmlbody .= "</data>";


		}						


	}

//}else{

	//エラー
//	exit;

//}


$htmldatas = '';


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
