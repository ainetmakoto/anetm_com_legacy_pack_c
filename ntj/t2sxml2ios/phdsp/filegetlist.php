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


if ($usernum === '0001' ){



$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>009</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>doc/file09.pdf</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>doc</category>";
$htmlbodylist .= "<name>ファイル９</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";





$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>007</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo2_100.png</icon>";
$htmlbodylist .= "<filename>doc/file07.txt</filename>";
$htmlbodylist .= "<manual>file07.txt</manual>";
$htmlbodylist .= "<category>doc</category>";
$htmlbodylist .= "<name>ファイル７</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";
$htmlbodylist .= "</content>";


$htmlbodylist .= "<content>";

$htmlbodylist .= "<number>001</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo1_100.png</icon>";
$htmlbodylist .= "<filename>image/file01.JPG</filename>";
$htmlbodylist .= "<manual>app1.txt</manual>";
$htmlbodylist .= "<category>image</category>";
$htmlbodylist .= "<name>ファイル１</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";
$htmlbodylist .= "</content>";

$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>003</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>image/file03.JPG</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>image</category>";
$htmlbodylist .= "<name>ファイル３</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";




$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>005</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>image/file05.JPG</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>image</category>";
$htmlbodylist .= "<name>ファイル５</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";

}else if ($usernum === '0002'){


$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>002</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo2_100.png</icon>";
$htmlbodylist .= "<filename>new/file02.JPG</filename>";
$htmlbodylist .= "<manual>app2.txt</manual>";
$htmlbodylist .= "<category>new</category>";
$htmlbodylist .= "<name>ファイル２</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";
$htmlbodylist .= "</content>";

$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>004</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>new/file04.JPG</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>new</category>";
$htmlbodylist .= "<name>ファイル４</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";


$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>008</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>doc/file08.txt</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>doc</category>";
$htmlbodylist .= "<name>ファイル８</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";


$htmlbodylist .= "<content>";
$htmlbodylist .= "<number>010</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo3_100.png</icon>";
$htmlbodylist .= "<filename>doc/file10.pdf</filename>";
$htmlbodylist .= "<manual>app3.txt</manual>";
$htmlbodylist .= "<category>doc</category>";
$htmlbodylist .= "<name>ファイル１０</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";

$htmlbodylist .= "</content>";



$htmlbodylist .= "<content>";

$htmlbodylist .= "<number>006</number>";
$htmlbodylist .= "<osversion></osversion>";
$htmlbodylist .= "<importance>0</importance>";
$htmlbodylist .= "<autoupdate>0</autoupdate>";
$htmlbodylist .= "<compatible>0</compatible>";
$htmlbodylist .= "<price>0</price>";
$htmlbodylist .= "<icon>https://www.anetm.com/ntj/t2sxml/images/demo1_100.png</icon>";
$htmlbodylist .= "<filename>image/file06.JPG</filename>";
$htmlbodylist .= "<manual>app1.txt</manual>";
$htmlbodylist .= "<category>image</category>";
$htmlbodylist .= "<name>ファイル６</name>";
$htmlbodylist .= "<pkgname>";
$htmlbodylist .= "<packagename></packagename>";
$htmlbodylist .= "<versioncode></versioncode>";
$htmlbodylist .= "<versionname></versionname>";
$htmlbodylist .= "</pkgname>";
$htmlbodylist .= "</content>";



}








$htmldatas = '';


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

			$htmlbody .= "<data>";
			$htmlbody .= "<ret>ok</ret>";
			$htmlbody .= $htmlbodylist;
			$htmlbody .= "</data>";


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;


?>
