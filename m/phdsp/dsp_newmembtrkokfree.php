<?php
//sc=dsp_newmembtrkok
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6013.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6017.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6037.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLADP6010.php");


$htmldatas = '';


/////////////

//フリー登録で、登録不要にする
//
	$RndoderID= mt_rand(0, 65536);
	$RndoderID=$RndoderID+100000;

$Email='guest'.$Trkymd.$hour.$min.$sec.$RndoderID.'_freeuser@anetm.com';
//MAIL_BATMAIL.CGI では、 freeuser@anetm.com を含むメールアドレス向けには配送しません。
//mail_batmail.php では、 freeuser@anetm.com を含むメールアドレス向けには配送しません。
//登録情報の変更では、freeuser@anetm.com を含むメールアドレスはテキストボックスに初期セットしません。

$Regkbn= $PCREGKBNID_01;


	$RndoderID= mt_rand(0, 65536);
	$RndoderID=$RndoderID+100000;
//８文字マックスだった $Pass=$Trkymd.$hour.$min.$sec.$RndoderID.'fp';
$Pass=$RndoderID;

$Hname='guest'.$Trkymd.$hour.$min.$sec.$RndoderID.'_freeuser';


	$SyID=$PCSYID_99;

	$MembID=$PCSYSTEMUSER_99;

$OyamembID=$age;

	if ( strlen($OyamembID) == 10 ) {
	}else{
		//半角英数字でないとき

		if (strlen($OyamembID) == 0){
		}else{


			$AOyamembID=COV_ANGOTONUM($OyamembID);

			//さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
			$OyamembID=$AOyamembID;
			$OyamembID = substr($OyamembID + 10000000000,1,10);

		}

	}

	$OyaEmail='';

	$OyamembID=COV_TRIMSTR($OyamembID);

	if (strlen($OyamembID) == 0){

		$OyamembID=$PCSYSTEMUSER_99;
	}else{


	//本登録のみ検索

		//検索の実行
		$PistrMEMBID = $OyamembID;
		SQL_CHK_RGM6010_MEMBID($PiobjRDB_Database);

		$sthu = $sth;
		if ($intRet == 0){
		//ユーザー該当なし

			$OyamembID=$PCSYSTEMUSER_99;
		}else{
		//ユーザー該当あり

			$SyID=$PCSYID_10;


			$ref = mysql_fetch_array($sthu);
			$OyaEmail = $ref['EMAIL'];


		}

	}






	//ＰＣ環境(HTML)利用のスイッチをＯＮ
	$Imode=$PCKANKYO_00;



	//ＤＢ更新
	//メンバー基本情報
//	require "$PCMOJPATH/DSP/CHK_KMEMBDATAINS.CGI";
//	CHK_KMEMBDATAINS();
require_once("./phdsp/chk_kmembdatains.php");


/////////////本登録をします。

//iPhone
//$url="sevenbingo://?newlogin";
$url= $PCSSL_10."/".$PCPHPNAME_00."?SC=dsp_appstart";


//	require "$PCMOJPATH/DSP/NEWMB.CGI";
//	NEWMB();
require_once("./phdsp/newmb.php");

/////////////本登録をします。

//VCON NEWSのメールマガジンは必須。


	$MgzID=$PCMGZID_01;
//	SQL_INS_6017_MEMBID();
	SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);

/*
	//予告マガジンを購読します

		$MgzID=$PCMGZID_02;
//		SQL_INS_6017_MEMBID();
		SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);
*/


//	$PistrTAGSTR = $Hname;
//	COV_TAGSTR();
//	$THname=$PistrTAGSTR;

	$THname=COV_TAGSTR($Hname);

//	print "Content-type: text/html\n\n";


//	#ヘッダ表示
//	DSP_HEAD();

	$htmlbody .= "        <div align=\"center\"><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ゲストで遊戯開始です！</font></b></font><br>\n";
	$htmlbody .= "          <br>\n";
//	$htmlbody .= "        <p><font color=\"#FF66CC\">アプリ上の「ゲストログイン」ボタンからゲストログインしてね。</font><br>\n";
//	$htmlbody .= "        </p>\n";

	$htmlbody .= "      <br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "※ハンドル名（ニックネーム）の変更をお勧めします。<br />\n";
	$htmlbody .= "※あなたのメールアドレスを登録すると、毎回獲得できる獲得ＧＰが１０倍にアップします。<br />\n";
	$htmlbody .= "ＧＰは、賞品獲得のための大切なポイントです。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "※ゲスト参加は、本アプリのみの限定モードです。アプリを削除するとポイントを含めたデータが失われます。<br />\n";
	$htmlbody .= "          <br>\n";

	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "ハンドル名（ニックネーム）など、もっと、よりよくかっこよく利用されたい場合は、こちらへ。<br>\n";
	$htmlbody .= "<img src=\"smfimage/btn_handlenameupd_1.png\" alt=\"メール\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";


	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";

	$htmlbody .= "<a href=\"m.php?SC=dsp_login\" >\n";
	$htmlbody .= "ゲストモードではなく、以前からすでに登録済みの方の再ログインは、こちら<br>\n";
	$htmlbody .= "<img src=\"smfimage/smflogin_1.png\" width=\"150\" border=\"0\">\n";
	$htmlbody .= "</a>\n";

	$htmlbody .= "          <br>\n";










$Mcmcput='';
//アプリがデータを参照できるようにクッキーに保存します
	$Mcmcput .= "<form name=appform1>\n";
	$Mcmcput .= "<input type=hidden name=appdumydata value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata1 value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata2 value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata3 value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=appdumydata4 value=\"\">\n";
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
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$MembID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata1\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkyymd') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata2\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkytim') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata3\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$Email') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata4\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$Pass') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

//$Guest=1;
//	$Mcmcput .= "   objName = \"appdumydata5\";\n";
//	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$Guest') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";


	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";


//market://search?q=pname:tj.main

	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <a href=\"index.php\">戻る</a><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        </div>\n";


//	#フッタ表示
//	DSP_FUTTA();

















/////////////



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


?>
