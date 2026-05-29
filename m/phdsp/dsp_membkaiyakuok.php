<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6017.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";




	$PistrMEMBID = $MembID;		  
	SQL_CHK_ANM6010_MEMBID($PiobjRDB_Database);
	if ($intRet == 0){
	//メンバー該当なし

	}else{
	//検索ＯＫ

		$ref = mysql_fetch_array($sth);

	       	$MembID = $ref['MEMBID'];
	       	$Email = $ref['EMAIL'];
	       	$Hname = $ref['HNAME'];
	       	$Login = $ref['LOGIN'];
	       	$Membsts = $ref['MEMBSTS'];
	       	$Ybnno = $ref['YBNNO'];
	       	$Gp = $ref['GP'];

	       	$Hemail = $ref['HEMAIL'];

		//オプションの入力項目チェック
        	$GyosyuID = $ref['GYOSYUID'];
        	$NensyuID = $ref['NENSYUID'];
        	$JyukyoID = $ref['JYUKYOID'];
        	$AdrkenID = $ref['ADRKENID'];

	}



if ( strpos("data".$Email,"freeuser@anetm.com") >0){

	//$Hname='';
	$Email='未設定';
	$Pass='';

}

	$THname=COV_TAGSTR($Hname);


	SQL_UPD_ANM6010_MEMBSTS($PiobjRDB_Database);


	//さらに、メールマガジンを削除
	//SQL_DEL_ANM6017_MEMBID($PiobjRDB_Database);
	$PistrMEMBID = $MembID;		  
	$PistrMGZID = $MgzID;		  
	SQL_DEL_ANM6017_UNIQKEYDEL($PiobjRDB_Database);


	//SQL_DEL_6025_MEMBID($PiobjRDB_Database);




	//ここで、ＧＰを０にします。（初期化）

	$Getgp=$Gp;

	$Gp=$Gp-$Getgp;
	SQL_UPD_ANM6010_MEMBGP($PiobjRDB_Database);

//	$Getgpf=0-$Getgp;
//	
//	//ＧＰログ
//	SQL_INS_6050_GETGP();

	//宛名不明テーブルから削除します。
	//SQL_DEL_6066_MEMBID($PiobjRDB_Database);



	$htmlbody .= "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=Action >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=MEMBID value=$MembID >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	$htmlbody .= "<font size=\"3\" color=#FF6600><b>正常に退会処理が完了しました。<br>\n";

	$htmlbody .= "<br>\n";
	$htmlbody .= "これまで、ご利用ありがとうございました。<br>\n";
	$htmlbody .= "<br>\n";

	$htmlbody .= "</b></font><br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "       <table border=1 width=\"500\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#009900 align=\"center\" height=\"10\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"25%\" height=\"5\" bgcolor=#009900> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	$htmlbody .= "          <td width=\"25%\" height=\"5\" > <font size=\"2\">$THname </font></td>\n";
	$htmlbody .= "        </tr>\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"25%\" height=\"5\" bgcolor=#009900> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
	$htmlbody .= "          <td width=\"25%\" height=\"5\"> <font size=\"2\">$Email </font></td>\n";
	$htmlbody .= "        </tr>\n";
	$htmlbody .= "      </table>\n";



	$htmlbody .= "<br>\n";
	$htmlbody .= "<a href=\"./\">トップへ戻る</a><br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";








$Mcmcput='';
//アプリがデータを参照できるようにクッキーに保存します
	$Mcmcput .= "<form name=appform1>\n";
	$Mcmcput .= "<input type=hidden name=appdumydata value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata1 value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata2 value=\"\">\n";
	$Mcmcput .= "</form>\n";

	$Mcmcput .= "<SCRIPT language=JavaScript>\n";
	$Mcmcput .= "<!--\n";
	$Mcmcput .= "   objDay = 30;\n";

//	$Mcmcput .= "   objPATHName = \"/m/\";\n";
	$Mcmcput .= "   objPATHName = \"/\";\n";
//	$Mcmcput .= "   objDOMAINName = \"anetm.com\";\n";
	$Mcmcput .= "   objDOMAINName = \"www.anetm.com\";\n";

	$Mcmcput .= "   \n";
	$Mcmcput .= "   setDay = new Date();\n";
	$Mcmcput .= "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	$Mcmcput .= "   strDay = setDay.toGMTString();\n";
	#$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$MembID');\n";

	$Mcmcput .= "   objName = \"appdumydata\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata1\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata2\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata3\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata4\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";



	$htmlbody .= "</FORM>\n";


$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;


//名前を記憶します。
$_SESSION['HNAME'] = "";
$_SESSION['MEMBID'] = "";
$_SESSION['XNYMD'] = "";
$_SESSION['XNTIM'] = "";

?>
