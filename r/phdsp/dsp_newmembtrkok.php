<?php
//sc=dsp_newmembtrkok
//新規登録完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6013.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6017.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6037.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLADP6010.php");


$htmldatas = '';


/////////////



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

	$YKOKUMGZChk=$YKOKUMGZ;
	if ($YKOKUMGZChk == 'on' || $YKOKUMGZChk == 1){
	//予告マガジンを購読します

		$MgzID=$PCMGZID_02;
//		SQL_INS_6017_MEMBID();
		SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);
	}

	//フリー版の購読をすべてユーザー版に切り替えます
	$PistrEMAIL=$Email;
//	SQL_CHK_6037_EMAIL();
	SQL_CHK_RGM6037_EMAIL($PiobjRDB_Database);
	$sthm = $sth;
	if ($intRet == 0){

	}else{

		while($ref = mysql_fetch_array($sthm)) {


        		$Email = $ref['EMAIL'];
        		$MgzID = $ref['MGZID'];
			$PistrEMAIL=$Email;
//			SQL_CHK_6010_EMAIL();
			SQL_CHK_RGM6010_EMAIL($PiobjRDB_Database);
			if ($intRet == 0){

			}else{

				$ref = mysql_fetch_array($sth);
	        		$MembID = $ref['MEMBID'];
//				SQL_INS_6017_MEMBID();
				SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);
//				SQL_DEL_6037_MGZIDEMAIL();
				SQL_DEL_RGM6037_MGZIDEMAIL($PiobjRDB_Database);
			}
		}
	}

//スピードプロモーションはしない 20140208 add
/*

///スピードプロモーションからの誘導の場合は、スピードプロモーションオーナーをつけます
///スピードプロモーションオーナーの場合は、自分で設定した広告の掲載が可能となります

	
//アフィリエイトで取得した親メンバーID
$AdpmembID=$adspd;


	if ( strlen($AdpmembID) == 0 ) {
	//スピードプロモーションへ登録しているオーナーであるときは、スピードプロモーションでのオーナー認識もつけます

		if ( strlen($OyamembID) == 0 || $OyamembID == $PCSYSTEMUSER_99  || $OyaEmail == '') {
		}else{
		//親がいるとき
		//キーワードをメールアドレスにして検索します
			//検索の実行
			$PistrEMAIL = $OyaEmail;
			SQL_CHK_ADP6010_EMAIL($PiobjRDB_Database);
			if ($intRet == 0){
			//ユーザー該当なし

			}else{
			//ユーザー該当あり

				$ref = mysql_fetch_array($sth);
				$AdpmembID = $ref['MEMBID'];

			}
		}
	}


//	if ( $AdpmembID =~ /[^0-9]/ ) {
	if ( strlen($AdpmembID) == 10 ) {
	}else{
		//半角英数字でないとき

		if (strlen($AdpmembID) == 0){
		}else{


			//$PistrANGOTONUM=$AdpmembID;
			//COV_ANGOTONUM();
			//$AAdpmembID=$PistrANGOTONUM;

			$AAdpmembID=COV_ANGOTONUM($AdpmembID);

			//さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
			$AdpmembID=$AAdpmembID;
			$AdpmembID = substr($AdpmembID + 10000000000,1,10);

		}

	}

//	$PistrTRIMSTR = $AdpmembID;
//	COV_TRIMSTR();
//	$AdpmembID=$PistrTRIMSTR;

	$AdpmembID=COV_TRIMSTR($AdpmembID);

	if (strlen($AdpmembID) == 0){

	}else{


	//本登録のみ検索

		#検索の実行
		$PistrMEMBID = $AdpmembID;
		SQL_CHK_ADP6010_MEMBID($PiobjRDB_Database);

		if ($intRet == 0){
		#ユーザー該当なし

			$AdpmembID=$PCSYSTEMUSER_99;

		}else{
		#ユーザー該当あり
			##追加、または更新します
			$PistrADPMEMBID=$AdpmembID;
			$PistrMEMBID=$MembID;
			SQL_CHK_RGM6013_ADPMEMBIDMEMBID($PiobjRDB_Database);
			if ($intRet == 0){
			#ユーザー該当なし
				SQL_INS_RGM6013_UNIQKEY($PiobjRDB_Database);
			}else{
			#ユーザー該当あり
				SQL_UPD_RGM6013_MEMBID($PiobjRDB_Database);

			}
		}

	}


*/
//スピードプロモーションはしない 20140208 add



//	$PistrTAGSTR = $Hname;
//	COV_TAGSTR();
//	$THname=$PistrTAGSTR;

	$THname=COV_TAGSTR($Hname);

//	print "Content-type: text/html\n\n";


//	#ヘッダ表示
//	DSP_HEAD();

	$htmlbody .= "        <div align=\"center\"><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご登録ありがとうございました。</font></b></font><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        <p><font color=\"#FF66CC\">確認メールを（".$Email."）宛てに送信いたしました。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	$htmlbody .= "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	$htmlbody .= "      <br>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "携帯など、メールアドレスの受信設定で制限されている方は、「 @anetm.com 」からのメールを許可してください。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "          <br>\n";





if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Android')>0)) {  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"market://search?q=pname:com.anetm.www.sevenbingo\" target=\"_blank\">Adroid アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPhone')>0)) {  
//    header("Location:iphone.php");  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPod')>0)) {  
//    header("Location:iphone.php");  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iPad')>0)) {  
//    header("Location:iphone.php");  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'iOS')>0)) {  
//    header("Location:iphone.php");  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";

}else if((strpos($ua,'DoCoMo')>0)||(strpos($ua,'Tizen')>0)) {  
//    header("Location:tizen.php");  
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"https://market.android.com/details?id=com.anetm.www.sevenbingo&feature=search_result\" target=\"_blank\">Adroid アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";

}else{

	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"http://itunes.apple.com/jp/app/sevenbingo/id781319600?mt=8\" target=\"_blank\">iPhone/iPad アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<b>★無料アプリをダウンロードして当選情報など確認できます</b><br>\n";
	$htmlbody .= "<h1>\n";
	$htmlbody .= "<a href=\"https://market.android.com/details?id=com.anetm.www.sevenbingo&feature=search_result\" target=\"_blank\">Adroid アプリ版のダウンロード</a><br>\n";
	$htmlbody .= "</h1>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";

}  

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
