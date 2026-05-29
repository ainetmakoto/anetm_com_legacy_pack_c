<?php
//sc=dsp_membtrkupd
//登録情報変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6050.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3510.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3520.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3530.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3540.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3560.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3562.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3570.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3572.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLPGM3574.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");

///////////////////////////////////////////////////



	$THname=COV_TAGSTR($Hname);

	if($Regkbn == $PCREGKBNID_01){

		if ($Fidkitaigp > 1){
			##1000 GP固定
			$Fidkitaigp=100000;
		}
	}

	if (strlen($PgmID) == 0){

		#現在行われているビンゴのＩＤを取得します。
		SQL_CHK_PGM3510_PGMIDDESC1($PiobjRDB_Database);
		if ($intRet == 0){
		#ビンゴは、行われていない

			$InputErrMsg1 = "めくりっこは、行われていません。<br>";
			DSP_INPUTERRMSG();

		}else{
		#ビンゴが行われていた。

			#レース結果の作成を行います。
			$ref = mysql_fetch_array($sth);
			#最大シーケンス番号を取得します。
		       	$PgmID = $ref['PGMID'];
		       	$Maxhcnt = $ref['MAXHCNT'];
		       	$StageID = $ref['STAGEID'];
		       	$QuizID = $ref['QUIZID'];

		}


	}




	$PistrPGMID = $PgmID;
	$PistrMEMBID = $MembID;
	SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない
	}else{
	#レースが行われていた。
		$ref = mysql_fetch_array($sth);

	       	$Winkoma = $ref['WINKOMA'];
	       	$Quizcnt = $ref['QUIZCNT'];

		if ($Winkoma >0){
			$InputErrMsg1 = "本日のチャレンジは終了いたしました。次回までお待ちください。";
			DSP_INPUTERRMSG();

		}

	}


		if($Regkbn == $PCREGKBNID_01){

			if ($Fidkitaigp > 1){
				##1000 GP固定
				$Fidkitaigp=100000;
			}
		}

/*
		#かけたＧＰの合計を計算する
		if ( $Fidkitaigp =~ /[^0-9]/ ) {
		#}else{
			$InputErrMsg1 = "あなたのかけるＧＰを半角数字で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}
*/

		if ( $Fidkitaigp > 1000000 ) {
			$InputErrMsg1 = "あなたのかけるＧＰを 1000000 以下で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}


		if ( $Fidkitaigp > $Gp ) {
			$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $Gp を超えています。<br>";
			$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
			DSP_INPUTERRMSG();
		}



#		if ($STRNkyymd == $Trkymd){
#		}else{
#
#			$InputErrMsg1 = "残念ながら時間切れとなりました。再度ゲームを続行する場合は、やり直す必要があります。";
#			DSP_INPUTERRMSG();
#		}

		if ($Trktim >= '23:59:00' || $Trktim <= '00:05:00'){

			$InputErrMsg1 = "次のめくりっこのステージを準備しています。しばらくお待ちください。";
			DSP_INPUTERRMSG();
		}



		#一旦自分がかけたＧＰを初期化します。
		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_DEL_PGM3530_PGMIDMEMBID($PiobjRDB_Database);


		$Hcnt=$sec.$min.$hour.$mday;

//		SQL_INS_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
		SQL_INS_PGM3530_UNIQKEY($PiobjRDB_Database);
		



		$Getgp=$Fidkitaigp*-1;

		##基本情報を更新します
		$Addgp=$Getgp;

		$PistrMEMBID = $MembID;
		SQL_UPD_ANM6010_MEMBADDGP($PiobjRDB_Database);



		##ＧＰログに追加します。
		$Getgpf=0+$Getgp;

##ＧＰログの日付は、前回の最終日付である

#		       	$TAIHIGplogTrkymd = $Trkymd;
#		       	$TAIHIGplogTrktim = $Trktim;
#
#
#		       	$Trkymd = $GplogTrkymd;
#		       	$Trktim = $GplogTrktim;


$Gpkbn=$PCGPKBNID_04;
		##SQL_INS_6050_GETGP();
		SQL_INS_ANM6050_GETGPGPKBN($PiobjRDB_Database);






###$PgmID=0;
$Syokikaflg=0;
$javatext='';



##盤面の記憶は行わない
#	if ($CmdID == 1){
#
#		$PistrPGMID=$PgmID;
#		$PistrMEMBID=$MembID;
#		SQL_DEL_3540_PGMID();
#
#
#	}


#	if ($CmdID == 2){
#	#チャレンジゲーム
#	#問題の回答なので、別画面へ
#
#
#		require "$PCMOJPATH/DSP/DSP_PGMQUIZOK.CGI";
#		DSP_PGMQUIZOK();
#	
#
#		exit;
#	}


##Flash版を表示します

	#require "$PCMOJPATH/DSP/DSP_PGMQUIZOK.CGI";
	#DSP_PGMQUIZOK();


	##認証キーを更新します。
	##認証キーは、６桁の数字です
	$rr=999999;

	#乱数
//	$RndoderID= int(rand $rr)+1000000;
	$RndoderID= mt_rand(1, $sthkeisairr)+1000000;


	$Randval=$RndoderID;
	$PistrPGMID = $PgmID;
	$PistrMEMBID = $MembID;
	SQL_UPD_PGM3530_MEMBIDRANDVAL($PiobjRDB_Database);




##毎回クイズを変えますここから

	#クイズ
	#配列全体を空のリストにする
	#@QUIZOderrnd = (); 
//	splice (@QUIZOderrnd,0);

	$QUIZsthkeisairr=0;

	SQL_CHK_PGM3570_ALL($PiobjRDB_Database);
	$sthkeisai = $sth;


	while($ref = mysql_fetch_array($sthkeisai)) {

	       	$VQuizID = $ref['QUIZID'];
		
		$QUIZsthkeisairr++;
//		splice (@QUIZOderrnd ,$QUIZsthkeisairr,1,$VQuizID);

		$QUIZOderrnd[$QUIZsthkeisairr]=$VQuizID;


	}

	#乱数
//	$RndoderID= int(rand $QUIZsthkeisairr);
	$RndoderID= mt_rand(1, $QUIZsthkeisairr);
	$QuizID=$QUIZOderrnd[$RndoderID];

	$Kaiquiz=$QuizID;

	$PistrPGMID=$PgmID;
	$PistrMEMBID=$MembID;
	SQL_UPD_PGM3530_PGMIDKAIQUIZ($PiobjRDB_Database);

##毎回クイズを変えますここまで



$Mcmcput='';
//アプリがデータを参照できるようにクッキーに保存します
	$Mcmcput .= "<form name=appform1>\n";
	$Mcmcput .= "<input type=hidden name=opngl value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=pgmid value=\"\">\n";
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


	$Mcmcput .= "   objName = \"pgmid\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$PgmID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"opngl\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('1') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

$htmlbody .= $Mcmcput."\n";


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

exit;


///////////////////////////////////////


///////////////////////////////////////


$GpMax=1000000;

	if($Regkbn == $PCREGKBNID_01){

		$GpMax=100000;
	}


	if ($Trktim >= '23:59:00' || $Trktim <= '00:05:00'){

		$InputErrMsg1 = "次のめくりっこ２のステージを準備しています。しばらくお待ちください。";
		DSP_INPUTERRMSG();
	}

	if (strlen($PgmID) == 0){

		#現在行われているビンゴのＩＤを取得します。
		SQL_CHK_PGM3510_PGMIDDESC1($PiobjRDB_Database);
		if ($intRet == 0){
		#ビンゴは、行われていない

			$InputErrMsg1 = "めくりっこ２は、行われていません。<br>";
			DSP_INPUTERRMSG();

		}else{
		#ビンゴが行われていた。

			#レース結果の作成を行います。
			$ref = mysql_fetch_array($sth);
			#最大シーケンス番号を取得します。
		       	$PgmID = $ref['PGMID'];
		       	$Maxhcnt = $ref['MAXHCNT'];
		       	$StageID = $ref['STAGEID'];
		       	$QuizID = $ref['QUIZID'];

		}


	}




	$PistrPGMID=$PgmID;
	SQL_CHK_PGM3510_PGMID($PiobjRDB_Database);
	if ($intRet == 0){
	}else{
		$ref = mysql_fetch_array($sth);

	       	$PgmID = $ref['PGMID'];
	       	$Pgmnam = $ref['PGMNAM'];
	       	$StageID = $ref['STAGEID'];
	       	$QuizID = $ref['QUIZID'];

	}


	$PistrSTAGEID=$StageID;
	SQL_CHK_PGM3560_STAGEID($PiobjRDB_Database);
	if ($intRet == 0){
	}else{
		$ref = mysql_fetch_array($sth);

	       	$StageID = $ref['STAGEID'];
	       	$Stagenam = $ref['STAGENAM'];

	}

	$PistrTAGSTR = $Stagenam;
	COV_TAGSTR();
	$TStagenam=$PistrTAGSTR;



///////////////////////////////////////////////////

		#検索を実行して値を取得します
		$PistrMEMBID=$MembID;
		SQL_CHK_ANM6010_MEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		#メンバー該当なし

		       	$MembID = '';
		       	$Email = '';
		       	$UHname = '';
		       	$Login = '';
		       	$Membsts = '';
		       	$Ybnno = '';
		       	$Gp = '';

		       	$Hemail = '';

		}else{
		#検索ＯＫ

			$ref = mysql_fetch_array($sth);

		       	$MembID = $ref['MEMBID'];
		       	$Email = $ref['EMAIL'];
		       	$UHname = $ref['HNAME'];
		       	$Login = $ref['LOGIN'];
		       	$Membsts = $ref['MEMBSTS'];
		       	$Ybnno = $ref['YBNNO'];
		       	$Gp = $ref['GP'];

		       	$Hemail = $ref['HEMAIL'];


		}




##それぞれの件数を取り出しセットする


		$PistrPGMID=$PgmID;
		SQL_CHK_PGM3510_PGMID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$PgmID = $ref['PGMID'];
		       	$Pgmnam = $ref['PGMNAM'];
		       	$StageID = $ref['STAGEID'];
		       	$QuizID = $ref['QUIZID'];

		}


		$PistrSTAGEID=$StageID;
		SQL_CHK_PGM3560_STAGEID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$StageID = $ref['STAGEID'];
		       	$Stagenam = $ref['STAGENAM'];

		}

		$PistrTAGSTR = $Stagenam;
		COV_TAGSTR();
		$TStagenam=$PistrTAGSTR;




		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		#レースは、行われていない
			$Fidkitaigp = 0;

		       	$Kurosu = 0;
		       	$Sirosu = 0;
		       	$Haisu = 0;
		       	$T3su = 0;
		       	$Allsu = 0;
		       	$Winkoma = 0;
		       	$Quizcnt = 0;

		       	$Randval = '';

		       	$Login = '';
		       	$Dataflg = '';
		       	$Trkymd = '';
		       	$Trktim = '';

			$Kaiquiz=0;

		}else{
		#レースが行われていた。
			$ref = mysql_fetch_array($sth);

		       	$Fidkitaigp = $ref['FIDKITAIGP'];
		
		       	$Kurosu = $ref['KUROSU'];
		       	$Sirosu = $ref['SIROSU'];
		       	$Haisu = $ref['HAISU'];
		       	$T3su = $ref['T3SU'];
		       	$Allsu = $ref['ALLSU'];
		       	$Winkoma = $ref['WINKOMA'];
		       	$Quizcnt = $ref['QUIZCNT'];

		       	$Randval = $ref['RANDVAL'];

		       	$Login = $ref['LOGIN'];
		       	$Dataflg = $ref['DATAFLG'];
		       	$Trkymd = $ref['TRKYMD'];
		       	$Trktim = $ref['TRKTIM'];

		       	$Kaiquiz = $ref['KAIQUIZ'];

		}

		$QuizID=$Kaiquiz;

##コインのボーナス情報

###さらに、ツクル君のコインを持っていると、発動します！
###さらに、ツクル君のコインを持っていると、発動します！
		$Ccoin1=0;
		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3000;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}

		if ($Getcoinzannow > 0){
			$Ccoin1=2;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3002;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=5;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3003;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=10;
		}

		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3004;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow = $ref['GETCOINZANNOW'];
		}
		if ($Getcoinzannow > 0){
			$Ccoin1=50;
		}


###さらに、ツクル君のコインを持っていると、発動します！
		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$PCCOINID_3001;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow2=0;
		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow2 = $ref['GETCOINZANNOW'];
		}

		if ($Getcoinzannow2 > 0){
			###$Ksanmsg = "コイン発動<br>\n";
			$Ccoin2=1;
		}else{
			$Ccoin2=0;
		}


#$Tamago=0;
#$Tamagokaisu=0;

		if ($Hname == ''){
			$Hname ='？';
		}


		$Vallist ='';
		$Vallist .= "PGMID=$PgmID";
		$Vallist .= "&SEQID=$SeqID";
		$Vallist .= "&MEMBID=$MembID";
		$Vallist .= "&HNAME=$Hname";
		$Vallist .= "&QUIZID=$QuizID";
		$Vallist .= "&STAGEID=$StageID";
		$Vallist .= "&STAGENAM=$Stagenam";
		$Vallist .= "&KUROSU=$Kurosu";
		$Vallist .= "&SIROSU=$Sirosu";
		$Vallist .= "&HAISU=$Haisu";
		$Vallist .= "&T3SU=$T3su";
		$Vallist .= "&ALLSU=$Allsu";
		$Vallist .= "&WINKOMA=$Winkoma";
		$Vallist .= "&QUIZCNT=$Quizcnt";
		$Vallist .= "&HCNT=$Hcnt";
		$Vallist .= "&FIDKITAIGP=$Fidkitaigp";
		$Vallist .= "&MAXHCNT=$Maxhcnt";
		$Vallist .= "&RANDVAL=$Randval";
		$Vallist .= "&DATAFLG=$Dataflg";
		$Vallist .= "&TRKYMD=$Trkymd";
		$Vallist .= "&TRKTIM=$Trktim";

		$Vallist .= "&CCOIN1=$Ccoin1";	##ボーナス２倍
		$Vallist .= "&CCOIN2=$Ccoin2";	##パーフェクトチャンス


		$Vallist .= "&GP=$Gp";
		$Vallist .= "&UHNAME=$UHname";

		##日付の末尾が奇数のときは、配列を入れ替えます
		$mdayflg=substr($mday,1,1);
		if ($mdayflg >5){
			$Stagetypekbn=0;
		}else{
			$Stagetypekbn=1;
		}

		##ステージ

		$r=0;
		$PistrSTAGEID = $StageID;
		SQL_CHK_PGM3562_STAGEIDALL($PiobjRDB_Database);
		while($ref = mysql_fetch_array($sth)) {

		       	$VFid = $ref['FID'];
		       	$VFidn = $ref['FIDN'];
		       	$VFidh = $ref['FIDH'];

			##配列を入れ替えるパターン
			if ($Stagetypekbn == 1){
				if ($VFidn == 1){
					$VFidn=2;
				}else if ($VFidn == 2){
					$VFidn=1;
				}
			}

			$r++;
			$Vallist .= "&FID$VFid=$VFidn";

		}


		#メッセージの総数
		$Vallist .= "&MSGNAMR=64";


		$r=0;
		$PistrQUIZID = $QuizID;
		SQL_CHK_PGM3572_QUIZIDALL($PiobjRDB_Database);
		while($ref = mysql_fetch_array($sth)) {

		       	$VFid = $ref['FID'];
		       	$VFidn = $ref['FIDN'];
		       	$VFidh = $ref['FIDH'];


			$r++;
			$Vallist .= "&FIDQ$VFid=$VFid";

		}


		#メッセージの総数
		####$Vallist .= "&MSGNAMR=$r";


//		print "$Vallist";


///////////////////////////////////////////////////////////////////////////

echo $Vallist;

///////////////////////////////////////




/////////////

/*

$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
//require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserhead.php");

require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
//$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;

*/


?>
