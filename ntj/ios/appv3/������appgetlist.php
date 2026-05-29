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
	$PistrKENSAK .= " TANID = '$devicenum'";
//	$PistrKENSAK .= " and GRPID = '$grpid'";
	SQL_CHK_TSS6011_ALLKENSAK($PiobjT2SDB_Database);
	if ($intRet ==0){
		$htmlbody .= "<data>";
		$htmlbody .= "<ret>ng</ret>";
		$htmlbody .= "</data>";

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


								$htmlbodylist .= "<content>";


								$htmlbodylist .= "<number>$Appid</number>";

								$htmlbodylist .= "<osversion>$Appver</osversion>";

								$htmlbodylist .= "<importance>$Appupdflg</importance>";



								if ($Apppkgname == 'com.t2app1.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app4.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app5.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app6.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app7.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app8.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app9.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app10.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app11.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}else if ($Apppkgname == 'com.t2app12.www.mainapp'){
									$htmlbodylist .= "<autoupdate>0</autoupdate>";
									$htmlbodylist .= "<compatible>0</compatible>";
									$htmlbodylist .= "<importance>0</importance>";
								}


//								if ($Apppkgname == 'com.t2app1.www.mainapp'){
//									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app1.html</pkgnamedtlurl>";
//								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
//									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app2.html</pkgnamedtlurl>";
//								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
//									$htmlbodylist .= "<pkgnamedtlurl>https://www.anetm.com/ntj/t2sxml/setumei/app3.html</pkgnamedtlurl>";
//								}


								$htmlbodylist .= "<price>0</price>";
								$htmlbodylist .= "<filename>".$Apppkgname.".apk</filename>";
								if ($Apppkgname == 'com.t2app1.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo1_100.png</icon>";
									$htmlbodylist .= "<manual>app1.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo2_100.png</icon>";
									$htmlbodylist .= "<manual>app2.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo3_100.png</icon>";
									$htmlbodylist .= "<manual>app3.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app4.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo4_100.png</icon>";
									$htmlbodylist .= "<manual>app4.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app5.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo5_100.png</icon>";
									$htmlbodylist .= "<manual>app5.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app6.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo6_100.png</icon>";
									$htmlbodylist .= "<manual>app6.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app7.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo7_100.png</icon>";
									$htmlbodylist .= "<manual>app7.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app8.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo8_100.png</icon>";
									$htmlbodylist .= "<manual>app8.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app9.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo9_100.png</icon>";
									$htmlbodylist .= "<manual>app9.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app10.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo10_100.png</icon>";
									$htmlbodylist .= "<manual>app10.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app11.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo11_100.png</icon>";
									$htmlbodylist .= "<manual>app11.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app12.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml2/images/demo12_100.png</icon>";
									$htmlbodylist .= "<manual>app12.pdf</manual>";
									$htmlbodylist .= "<category>app</category>";

//電話
/*
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
									$htmlbodylist .= "<manual>app3.txt</manual>";
									$htmlbodylist .= "<category>app</category>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
									$htmlbodylist .= "<manual>app3.txt</manual>";
									$htmlbodylist .= "<category>app</category>";
*/
								}

								$htmlbodylist .= "<name>$Appname</name>";

								$htmlbodylist .= "<pkgname>";
								$htmlbodylist .= "<packagename>$Apppkgname</packagename>";

								if ($Apppkgname == 'com.t2app1.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app2.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app3.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app4.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app5.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app6.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app7.www.mainapp'){
									$htmlbodylist .= "<versioncode>3</versioncode>";
									$htmlbodylist .= "<versionname>3.0</versionname>";
								}else if ($Apppkgname == 'com.t2app8.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app9.www.mainapp'){
									$htmlbodylist .= "<versioncode>3</versioncode>";
									$htmlbodylist .= "<versionname>3.0</versionname>";
								}else if ($Apppkgname == 'com.t2app10.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}else if ($Apppkgname == 'com.t2app11.www.mainapp'){
									$htmlbodylist .= "<versioncode>3</versioncode>";
									$htmlbodylist .= "<versionname>3.0</versionname>";
								}else if ($Apppkgname == 'com.t2app12.www.mainapp'){
									$htmlbodylist .= "<versioncode>1</versioncode>";
									$htmlbodylist .= "<versionname>1.0</versionname>";
								}


								$htmlbodylist .= "</pkgname>";

								$htmlbodylist .= "</content>";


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
