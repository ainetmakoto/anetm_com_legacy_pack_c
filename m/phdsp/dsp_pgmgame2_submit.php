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

//require_once("./phdsp/chk_secure.php");

///////////////////////////////////////////////////

//VCON 20140715
$UserSelID=$UserselID;
//VCON 20140715


	$THname=COV_TAGSTR($Hname);

		$PistrPGMID = $PgmID;
		$PistrMEMBID = $MembID;
		SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		#メンバー該当なし
		       	$MASTRandval = '';
		       	$GplogTrkymd = $Trkymd;
		       	$GplogTrktim = $Trktim;
		}else{
		#検索ＯＫ
			$ref = mysql_fetch_array($sth);
		       	$MASTRandval = $ref['RANDVAL'];
		       	$GplogTrkymd = $ref['TRKYMD'];
		       	$GplogTrktim = $ref['TRKTIM'];
		}

		##バージョンチェック
		if ($AC == 'MakotoTsurumaruGame_58698855213a'){
		}else if ($AC == 'MakotoTsurumaruGame_58698855213'){
		}else{
		       	$MASTRandval = '';
		}


		if ($Allsu >64){
		##64枚を超える遊戯は行えません
		       	$MASTRandval = '';
		}


		#認証キーが一致するかどうかを確認します。
		if ($Randval == $MASTRandval && $MASTRandval != ''){
		#一致する場合は、保存して終了します




##コインのボーナス情報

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
				$SIYOUGetcoinID=$PistrGETCOINID;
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
				$SIYOUGetcoinID=$PistrGETCOINID;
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
				$SIYOUGetcoinID=$PistrGETCOINID;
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
				$SIYOUGetcoinID=$PistrGETCOINID;
			}


			##コインの残を減らします。
			if ($Ccoin1 > 0){
				$PistrMEMBID=$MembID;
				$PistrGETCOINID=$SIYOUGetcoinID;
				SQL_UPD_ANM6052_GETCOINIDMEMBIDGETCOINZANNOW($PiobjRDB_Database);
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


			##コインを使った場合
			if ($Riyoccoin2 == 1){

				if ($Getcoinzannow2 > 0){
					###$Ksanmsg = "コイン発動<br>\n";
					$Ccoin2=1;
				}else{
					$Ccoin2=0;
				}

				##コインの残を減らします。
				if ($Ccoin2 > 0){
					$PistrMEMBID=$MembID;
					$PistrGETCOINID=$PCCOINID_3001;
					SQL_UPD_ANM6052_GETCOINIDMEMBIDGETCOINZANNOW($PiobjRDB_Database);
				}

			}


			$Getgp=$Getgp+$Fidkitaigp;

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

			#ＧＰログ
$Gpkbn=$PCGPKBNID_04;
			##SQL_INS_6050_GETGP();
			SQL_INS_ANM6050_GETGPGPKBN($PiobjRDB_Database);

##ＧＰログの日付を当月に変更しました。締めが変わった後の問題。アクセス回数による強制保存で逃げることになったから


#		       	$Trkymd = $TAIHIGplogTrkymd;
#		       	$Trktim = $TAIHIGplogTrktim;




			$UserSelID=$SelID;



			#検索を実行して値を取得します
			$PistrMEMBID=$MembID;
			SQL_CHK_ANM6010_MEMBID($PiobjRDB_Database);
			if ($intRet == 0){
			#メンバー該当なし

			       	$MembID = '';
			       	$Email = '';
			       	$Hname = '';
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
			       	$Hname = $ref['HNAME'];
			       	$Login = $ref['LOGIN'];
			       	$Membsts = $ref['MEMBSTS'];
			       	$Ybnno = $ref['YBNNO'];
			       	$Gp = $ref['GP'];

			       	$Hemail = $ref['HEMAIL'];


			}


			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;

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



			$PistrPGMID = $PgmID;
			$PistrMEMBID = $MembID;
			SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
			if ($intRet == 0){
				$Kaiquiz=0;
			}else{
				$ref = mysql_fetch_array($sth);
			       	$Kaiquiz = $ref['KAIQUIZ'];
			}
			$QuizID=$Kaiquiz;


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


			$PistrQUIZID=$QuizID;
			SQL_CHK_PGM3570_QUIZID($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);

			       	$QuizID = $ref['QUIZID'];
			       	$Quiznam = $ref['QUIZNAM'];
			       	$SelID = $ref['SELID'];

			}


			$PistrQUIZID=$QuizID;
			$PistrSELID=$SelID;
			SQL_CHK_PGM3574_QUIZIDSELID($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);

			       	$QuizID = $ref['QUIZID'];
			       	$SelID = $ref['SELID'];
			       	$Selnam = $ref['SELNAM'];

			}

			$PistrQUIZID=$QuizID;
			$PistrSELID=$UserSelID;
			SQL_CHK_PGM3574_QUIZIDSELID($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);

			       	$UserQuizID = $ref['QUIZID'];
			       	$UserSelID = $ref['SELID'];
			       	$UserSelnam = $ref['SELNAM'];

			}



			##保存しましたメッセージを表示して、終了します。


			$htmlbody .= "<html>\n";
			$htmlbody .= "<head>\n";
			$htmlbody .= "<title>ツクル君のめくりっこ２！の終了</title>\n";
			$htmlbody .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
			$htmlbody .= "<SCRIPT language=JavaScript>\n";
			$htmlbody .= "<!--\n";
			$htmlbody .= "function doIt(stcall,act)\n";
			$htmlbody .= "{\n";
			$htmlbody .= "	document.Form.AC.value = act;\n";
			$htmlbody .= "	document.Form.SC.value = stcall;\n";
			$htmlbody .= "	document.Form.submit();\n";
			$htmlbody .= "}\n";
			$htmlbody .= "//-->\n";
			$htmlbody .= "</SCRIPT>\n";
			$htmlbody .= "</head>\n";
			$htmlbody .= "<body>\n";
			#$htmlbody .= "<center>\n";




			#チャレンジゲームは、勝利してできる
			if ($Kurosu > $Sirosu){


				#解答は、一度だけ可能です。
				$PistrPGMID = $PgmID;
				$PistrMEMBID = $MembID;
				SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
				if ($intRet == 0){
					$Quizcnt=99;
					$newgame1=99;
				}else{

					$ref = mysql_fetch_array($sth);
				       	$PgmID = $ref['PGMID'];
				       	$Maxhcnt = $ref['MAXHCNT'];
				       	$StageID = $ref['STAGEID'];
				       	$Quizcnt = $ref['QUIZCNT'];



					$newgame1=$Quizcnt;

				}

				if ($Quizcnt >0){
				}else{
					#$Quizcnt=$SelID;
					$Quizcnt=$UserSelID;
					$PistrPGMID = $PgmID;
					$PistrMEMBID = $MembID;
					SQL_UPD_PGM3530_PGMIDQUIZCNT($PiobjRDB_Database);
				}

				$Getgp = 0;


				#枚数かけるかけたＧＰを獲得！
				$Getgp = $Fidkitaigp * $Kurosu * 3;
				if ($Ccoin1 > 0){
					$Getgp = $Getgp * $Ccoin1;
				}

				$ChanceGP = $Getgp;


				$htmlbody .= "今回のチャレンジで 正解して獲得ができるGPは、 $ChanceGP GPです。<br><br>\n";


				if ($newgame1 >0){

					$htmlbody .= "<font size=\"3\"><b>$THname 様は、すでに解答済みですので、解答することはできません。</b></font><br><br>\n";
				}else{

					//require "$PCMOJPATH/MAIL/MAIL_PGMQUIZOK.CGI";
					//MAIL_PGMQUIZOK();

					$ISN_EMMAILOGEmsubject='';
					$ISN_EMMAILOGMailbody='';


					$to=$Email;
					$hname=$Hname;
					$url='';
					$id=$MembID;
					$email=$Email;
					require_once("./phmail/mail_pgmquizok.php");
					//mail_pgmquizok($Email,$Hname,'',$MembID,$Email);


					##メールの記録
					$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
					$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
					$ISN_EMMAILOGEmmelmagseq=0;
					$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
					ISN_EMMAILOG($ISN_EMMAILOGOderID,$ISN_EMMAILOGEmsubject,$ISN_EMMAILOGEmmelmagseq,$ISN_EMMAILOGEmmelmagx);
					//$OderID,$Emsubject,$Emmelmagseq,$Emmelmagx

		#			$Quizcnt=$SelID;
		#			$PistrPGMID = $PgmID;
		#			$PistrMEMBID = $MembID;
		#			SQL_UPD_3530_PGMIDQUIZCNT();

					$htmlbody .= "<font size=\"3\"><b>それでは、解答結果をお楽しみに・・・しばらくお待ちください。</b></font><br><br>\n";
					$htmlbody .= "<font size=\"3\"><b>解答は、$THname 様の <br> $Email のアドレスへ送信されました。</b></font><br>\n";

				}

				#$htmlbody .= "<font size=\"3\"><b>$THname 様は $Kurosu ＞ $Sirosu </b> $Quizcnt $Getgp = $Fidkitaigp * $Kurosu * 1  ( $UserSelID / $SelID )</font><br><br>\n";

			}else{
				#$htmlbody .= "<font size=\"3\"><b>$THname 様は $Kurosu ＞ $Sirosu </b> $Quizcnt ( $UserSelID / $SelID )</font><br><br>\n";
			}


			$PistrPGMID = $PgmID;
			$PistrMEMBID = $MembID;
			SQL_UPD_PGM3530_PGMIDPGMSU($PiobjRDB_Database);






			##認証キーを更新します。
			##認証キーは、６桁の数字です
			$rr=999999;

			#乱数
			$RndoderID= mt_rand(1,  $rr)+1000000;

			$Randval=$RndoderID;

			$PistrPGMID = $PgmID;
			$PistrMEMBID = $MembID;
			SQL_UPD_PGM3530_MEMBIDRANDVAL($PiobjRDB_Database);



			$htmlbody .= "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_01\" METHOD=\"POST\" NAME=Form>\n";
			$htmlbody .= "<INPUT TYPE=hidden NAME=AC >\n";
			$htmlbody .= "<INPUT TYPE=hidden NAME=SC >\n";
			$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";

			$rr=3;

			#乱数
			$RndoderID= mt_rand(1,  $rr);


			if ($Commandkaisu > $Commandkaisumax){
			##認められるコマンド回数の上限に達したため、強制保存が行われました。
				$htmlbody .= "<font color=#FF0000>認められるコマンド回数の上限に達したため、システムで強制保存が行われ、今回の</font><br>\n";

			}

			$htmlbody .= "ゲームを保存して終わりました。<br>\n";
			#$htmlbody .= "次回ログインからもつづきができるよ！！。<br>\n";
			$htmlbody .= "<hr>\n";
			$htmlbody .= "次回をたのしみにまっててねっ！<br>\n";

			if ($RndoderID == 0){
				$htmlbody .= "ほんとにほんとだよーっ！<br>\n";
			}

			$htmlbody .= "おたのしみです！($RndoderID)<br>\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "<font color=#FF0000><b>このブラウザは、必ず閉じてください。</b></font><br>\n";
			$htmlbody .= "===============<br>\n";
			#$htmlbody .= "パソ\コン等からは、<br>\n";
			#$htmlbody .= "ホームに戻れます。<br>\n";
			#$htmlbody .= "◆iモードからは戻れません。<br>\n";
			#$htmlbody .= "<input type=\"submit\" name=\"Submit2\" value=\"戻る\"   onClick=doIt('IS','') >\n";
			$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\"\n";
			$htmlbody .= "　　　　 onClick=javascript:window.close(); >\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "</FORM>\n";
			#$htmlbody .= "</center>\n";
			$htmlbody .= "</body>\n";
			$htmlbody .= "</html>\n";

		}else{
		#一致しない場合は、不正アクセスとみなして、処理を終了します。


			$htmlbody .= "<html>\n";
			$htmlbody .= "<head>\n";
			$htmlbody .= "<title>ツクル君のめくりっこ２！の終了</title>\n";
			$htmlbody .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
			$htmlbody .= "<SCRIPT language=JavaScript>\n";
			$htmlbody .= "<!--\n";
			$htmlbody .= "function doIt(stcall,act)\n";
			$htmlbody .= "{\n";
			$htmlbody .= "	document.Form.AC.value = act;\n";
			$htmlbody .= "	document.Form.SC.value = stcall;\n";
			$htmlbody .= "	document.Form.submit();\n";
			$htmlbody .= "}\n";
			$htmlbody .= "//-->\n";
			$htmlbody .= "</SCRIPT>\n";
			$htmlbody .= "</head>\n";
			$htmlbody .= "<body>\n";
			#$htmlbody .= "<center>\n";

			$htmlbody .= "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_01\" METHOD=\"POST\" NAME=Form>\n";
			$htmlbody .= "<INPUT TYPE=hidden NAME=AC >\n";
			$htmlbody .= "<INPUT TYPE=hidden NAME=SC >\n";
			$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";

			$rr=3;

			#乱数
			$RndoderID= mt_rand(1,  $rr);

			$htmlbody .= "ゲームを終わりました。<br>\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "認められないアクセスのため、。<br>\n";
			$htmlbody .= "このアクセスは無効な状態で処理を終えました。<br>\n";
			$htmlbody .= "原因は、予\想外のオペレーションが実施されたことにあります。<br>\n";
			$htmlbody .= "<br>\n";
			#$htmlbody .= "$Randval == $MASTRandval <br>\n";
			$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\"\n";
			$htmlbody .= "　　　　 onClick=javascript:window.close(); >\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "<font color=#FF0000><b>このブラウザは、必ず閉じてください。</b></font><br>\n";
			$htmlbody .= "</FORM>\n";
			#$htmlbody .= "</center>\n";
			$htmlbody .= "</body>\n";
			$htmlbody .= "</html>\n";

		}






/////////////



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




?>
