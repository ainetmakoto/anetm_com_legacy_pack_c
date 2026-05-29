<?php
//sc=dsp_rgmmainmenu
//ユーザールーム画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");


$htmldatas = '';

$ZENKAIFidkitaigp='';
$KONKAIFidkitaigp='';


/////////////

require_once("./phdsp/chk_secure.php");

require_once("./phdsp/chk_logindata.php");


//アプリごとに読み込む初期データが違います
if (strlen($_SESSION['APPLINO'])>0){
	$Applino = $_SESSION['APPLINO'];
}

//アプリごとに読み込む初期データが違います
if ($Applino == "1"){
	//育てゲーム
	require_once("./phdsp/chk_sodatedata.php");
}
if ($Applino == "2"){
	//めくりっこ！
	require_once("./phdsp/chk_mekurikkodata.php");
}
if ($Applino == "3"){
	//めくりっこ！すーぱー！
	require_once("./phdsp/chk_mekurikkosuperdata.php");
}
if ($Applino == "4"){
	//クイズ
	require_once("./phdsp/chk_quizdata.php");
}
if ($Applino == "5"){
	//パネラー
	require_once("./phdsp/chk_paneldata.php");
}
if ($Applino == "6"){
	//かけっこ！
	require_once("./phdsp/chk_kakekkodata.php");
}
if ($Applino == "7"){
	//世直し旅
	require_once("./phdsp/chk_yonaosidata.php");
}
if ($Applino == "8"){
	//ビンゴ
	require_once("./phdsp/chk_bingodata.php");
}


$THname=COV_TAGSTR($Hname);

//$htmlbody .= $Hname."様<br />\n";


//$htmlbody .= "宛名不明 ";
//$htmlbody .= $FMEICnt;
//$htmlbody .= " 回";
//$htmlbody .= "<br>\n";

	$htmlbody .= "       <table border=1 width=\"320\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00FF00 align=\"center\" height=\"10\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "         <td> \n";


	$htmlbody .= "<center> \n";

	$htmlbody .= "<img src=\"images/userroom2.gif\" ><br>\n";
	$htmlbody .= "      <script language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "myLine = 9;                               // 乱数の数\n";
	$htmlbody .= "myMes = new Array(                        // 画像の設定\n";
	$htmlbody .= "  \"<img src=./images/yoseia2.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/yoseiwaraua2.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/yoseisyocka2.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/yoseinerua2.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/seityoa1.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/seityoa2.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/seityoa3.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/seityoa4.gif border=0 >\",\n";
	$htmlbody .= "  \"<img src=./images/saiseinerua2.gif border=0 >\"\n";
	$htmlbody .= ");\n";
	$htmlbody .= "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	$htmlbody .= "document.write(myMes[myRnd]);             // タグを侮ｦする\n";
	$htmlbody .= "function openWin(url,winName,features) { \n";
	$htmlbody .= "	     popWin = window.open(url,winName,features);\n";
	$htmlbody .= "	     if(popWin.focus) popWin.focus();\n";
	$htmlbody .= "	}\n";
	$htmlbody .= "//-->\n";
	$htmlbody .= "</script>\n";

	//$htmlbody .= "「ゴリ 様 こんちは！」\n";

//時刻別に、メッセージを表示する
//また、お正月、誕生日、お盆、のメッセージをご用意

	if ($hour >= '06' &&  $hour <= '10'){

		$htmlbody .= "「$THname 様 おはよう！」\n";

	}else if ($hour >= '11' &&  $hour <= '17'){

		$htmlbody .= "「$THname 様 こんちは！」\n";
	}else{

		$htmlbody .= "「$THname 様 こんばんわ！」\n";
	}




	$htmlbody .= "      </font>\n";
	$htmlbody .= "<br clear=all>\n";


	$htmlbody .= "</center> \n";

//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<br>\n";

///////////////////////////////



//アプリごとに読み込む初期データが違います
if ($Applino == "1"){
	//育てゲーム
	//育てゲームの最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。
}
if ($Applino == "2"){
	//めくりっこ！
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。
}
if ($Applino == "3"){
	//めくりっこ！すーぱー！
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。
}
if ($Applino == "4"){
	//クイズ
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。

	$htmlbody .= $QUIZCON."<br>\n";

}
if ($Applino == "5"){
	//パネラー
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。
}
if ($Applino == "6"){
	//かけっこ！
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。

	$htmlbody .= $ZENKAKEKKO."<br>\n";

}
if ($Applino == "7"){
	//世直し旅
	//開催回と済マークの表示と最終遊戯タイムを表示
	//「アプリ左下の「開始」ボタンでスタート」をここで促します。
}
if ($Applino == "8"){
	//ビンゴ
	$htmlbody .= $ZENTable."<br>\n";
	$htmlbody .= "<font size=\"2\" color=\"#0000FF\"><b>× $ZENKAIFidkitaigp GP</b></font><br><br>\n";
	$htmlbody .= $KONTable."<br>\n";
	$htmlbody .= "<font size=\"2\" color=\"#0000FF\"><b>× $KONKAIFidkitaigp GP</b></font><br><br>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_bingoroom&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";
//	$htmlbody .= "<img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_bingoentry_1.png\" alt=\"メールでビンゴ！\" width=\"320\"  border=\"0\">\n";
	$htmlbody .= "</a>\n";

}





///////////////////////////////
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";



//////////////////////////////



	//$htmlbody .= $htmlheaddatas;


//////////////////////////////

//チャンスコインの表示


//////////////////////////////


	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";

	$htmlbody .= "<a href=\"smfgprankvwold.htm\" target=\"_blank\"><font size=\"2\"><b>前月</b>の懸賞対象GPランキングTOP300</font></a>\n";
//	$htmlbody .= "/\n";
//	$htmlbody .= "<a href=\"$PCCGINAME_00?SC=DSP_GPTOPRANK2&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\"><font size=1>GP<font color=#FF0000>累積</font>ランキングTOP1000</font></a>\n";
//	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?SC=dsp_rgmhappyou\" target=\"_blank\"><font size=\"4\">前回のＧＰランキング当選者の発表\</font></a><br>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membsyohin&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "ご当選されました方は、こちらより送付先を明記の上「申\請」ボタンを押してください。\n";
	$htmlbody .= "</a>\n";





//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_bingoroom&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\" >\n";
//	$htmlbody .= "<img src=\"images/bingopk.gif\" alt=\"メールでビンゴ！\" width=\"80\" height=\"80\" border=\"0\">\n";
//	$htmlbody .= "</a>\n";

//	$htmlbody .= "$Gamemsg\n";

//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_useremail&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" target=\"_blank\">当サービスからの過去２日間のメールが確認できます。</a>\n";
	$htmlbody .= "<table border=0 cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#00FF00 align=\"right\" height=\"10\" >\n";

	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_useremail&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" >\n";
	$htmlbody .= "<img src=\"smfimage/btn_mailbox_1.png\" alt=\"メール\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "当サービスからの過去２日間のメールが確認できます。\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";

	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_handlenameupd_1.png\" alt=\"メール\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "ニックネーム、メールアドレスのご変更\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";

	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_syohinadrupd_1.png\" alt=\"賞品発送先情報の変更\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "賞品発送先情報の変更\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";

//アプリごとに読み込む初期データが違います
if ($Applino == "1"){
	//育てゲーム
}
if ($Applino == "2"){
	//めくりっこ！
}
if ($Applino == "3"){
	//めくりっこ！すーぱー！
}
if ($Applino == "4"){
	//クイズ
}
if ($Applino == "5"){
	//パネラー
}
if ($Applino == "6"){
	//かけっこ！
}
if ($Applino == "7"){
	//世直し旅
}
if ($Applino == "8"){
	//ビンゴ

	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_bingodm&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_yokokumgz_1.png\" alt=\"ツクル君のメールでビンゴ抽選番号予\告\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "ツクル君のメールでビンゴ抽選番号予\告\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";
}

	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membsyohin&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_syohinrequest_1.png\" alt=\"賞品当選情報\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "賞品当選情報\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";



	$htmlbody .= " <tr> \n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membkaiyaku&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">\n";
	$htmlbody .= "<img src=\"smfimage/btn_kaiyaku_1.png\" alt=\"退会\" width=\"80\" height=\"80\" border=\"0\">\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td>\n";
	$htmlbody .= "退会\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr> \n";

	$htmlbody .= "</table>\n";



//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">メールアドレスのご変更</a><br />\n";
//	$htmlbody .= "<br>\n";

//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">賞品発送先情報の変更</a><br />\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">その他の変更</a><br />\n";
//	$htmlbody .= "<br>\n";

//	$htmlbody .= "          <br />\n";
//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_bingodm&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">七福神のメールでビンゴ抽選番号予\告</a><br />\n";
//	$htmlbody .= "<br>\n";

//	$htmlbody .= "          <br />\n";
//	$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membkaiyaku&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">退会</a><br />\n";
//	$htmlbody .= "<br>\n";



	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";


	$htmlbody .= "          あなた様は <font color=#3333FF><b>".$Oyacnt."</b></font>人のオーナーになっています。（当選権利に関係ない人も含まれます。）\n";
	$htmlbody .= "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大50名の中で</font>累積GPの多い方」に当たります。（同順の場合は抽選です。）\n";
	$htmlbody .= "          今回の締め切り $year/12/31 発表\は ".($year+1)."/01/02 です。<br>\n";
	$htmlbody .= "<br>\n";
//	$htmlbody .= "          <a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=DSP_SYMEMBROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";
	$htmlbody .= "          <a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_symembroom&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">こちらから応募参加ができます。</a><br>\n";




/*
	$htmlbody .= $ZENLiBin."<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= $ZENLiLc."<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= $KONLiBin."<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= $KONLiLc."<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";


*/


	$htmlbody .= "         </td> \n";
	$htmlbody .= "        </tr> \n";
	$htmlbody .= "       </table>\n";

/////////////



$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";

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
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$MembID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata1\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkyymd') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"appdumydata2\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$XNkytim') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";




	$Mcmcput .= "   objName = \"appdumydata3\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$Email') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";


if ( strpos("data".$Email,"freeuser@anetm.com") >0){
//パスワードを保持する
//echo "\n";

//	$testtag="1\n<br>";

	$Mcmcput .= "   objName = \"appdumydata4\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$Pass') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
//}else{
//パスワードは保持しない
//	$Mcmcput .= "   objName = \"appdumydata4\";\n";
//	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
}else{
//	$testtag="0:\n<br>";
}



	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";


//	$htmlbody .= "      <SCRIPT language=JavaScript>\n";
//	$htmlbody .= "<!--\n";

//$htmlbody .= "alert(\"SIniy!:\"+ieflg +\":\" +nsflg +\":\"+foxflg);\n";

//$htmlbody .= "alert(\"SEEEEE\");\n";

//	$htmlbody .= " Init();\n";

//$htmlbody .= "alert(\"Iniy!:\"+ieflg +\":\" +nsflg +\":\"+foxflg);\n";

//$htmlbody .= "alert(\"EEEEEE\");\n";
//	$htmlbody .= "//-->\n";
//	$htmlbody .= "</SCRIPT>\n";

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
