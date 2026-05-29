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

/*
	$PistrTAGSTR = $Stagenam;
	COV_TAGSTR();
	$TStagenam=$PistrTAGSTR;
*/
	$TStagenam=COV_TAGSTR($Stagenam);




	#先行してチェックしておく

		$HtmlDataPrint='';

		$SetComaFlg=0;


		$Coma_Mikata=1;
		$Coma_Teki=2;
		$Coma_Hai=3;
		$Coma_T3=4;

		$Fx=0;
		$Fy=0;
		$FxyIndex=0;
		while(1){
			$Fy++;
			if ($Fy>8){
				$Fy=1;
				break;
			}
			$HtmlDataPrint .= " <tr>\n";
			while(1){
				$Fx++;
				if ($Fx>8){
					$Fx=0;
					break;
				}
				$HtmlDataPrint .= "  <td width=36 heigth=32><center>\n";

				$FxyIndex=8*($Fy-1)+$Fx-1;
				#ここでSELECTし、値の判定を行う

				$PistrSTAGEID = $StageID;
				$PistrFID = $FxyIndex;
				SQL_CHK_PGM3562_STAGEIDFID($PiobjRDB_Database);
	#$htmlbody .= "ここまで$ls_sql1<br>\n";
	#$htmlbody .= "ここまで$intRet<br>\n";

				$Objnam="coma".$FxyIndex;

				if ($intRet == 0){
				#なにもない

					$TAIHIMAINFxyIndex=$FxyIndex;
					$FID=$TAIHIMAINFxyIndex;


					$HtmlDataPrint .= "<img src=images/coma_kara.gif border=0 name=$Objnam  >\n";

				}else{

					$ref = mysql_fetch_array($sth);
					#最大シーケンス番号を取得します。
				       	$Fidn = $ref['FIDN'];
				       	$Fidh = $ref['FIDH'];

					if ($Fidn == 1){
					#黒
						$HtmlDataPrint .= "   <img src=images/coma_t3.gif name=$Objnam border=0 >\n";
						$javatext .= "SetComaHantenT3($FxyIndex,\"h\");\n";
						$javatext .= "SetComaHantenKuro($FxyIndex,\"t\");\n";

					}else if ($Fidn == 2){
					#白
						$HtmlDataPrint .= "   <img src=images/coma_t3.gif name=$Objnam border=0 >\n";
						$javatext .= "SetComaHantenT3($FxyIndex,\"h\");\n";
						$javatext .= "SetComaHantenSiro($FxyIndex,\"t\");\n";

					}else if ($Fidn == 3){
					#灰色
						$HtmlDataPrint .= "   <img src=images/coma_t3.gif name=$Objnam border=0  >\n";
						$javatext .= "SetComaHantenT3($FxyIndex,\"h\");\n";
						$javatext .= "SetComaHantenHai($FxyIndex,\"t\");\n";

					}else if ($Fidn == 4){
					#ツクル君（プレミアム）
						$HtmlDataPrint .= "   <img src=images/coma_t3.gif name=$Objnam border=0  >\n";
						$javatext .= "SetComaHantenT3($FxyIndex,\"h\");\n";
						$javatext .= "SetComaHantenT3($FxyIndex,\"t\");\n";

					}else{
						$HtmlDataPrint .= "   <img src=images/coma_kara.gif  name=$Objnam border=0 >\n";
					}

				}

				$HtmlDataPrint .= "  </center></td>\n";


			}


			$HtmlDataPrint .= " </tr>\n";
		}








//	$htmlbody .= "Content-type: text/html\n\n";

##ヘッダ２を表示

//	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
//	DSP_HEADF();

//require("$PCMOJPATH/phdsp/mbuserhead2.php");


	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "function doIt(stcall,act)\n";
	$htmlbody .= "{\n";
	#$htmlbody .= "	document.Form1.AC.value = act;\n";
	#$htmlbody .= "	document.Form1.SC.value = stcall;\n";
	$htmlbody .= "	document.Form1.FIDKITAIGP.value = 0;\n";
	$htmlbody .= "	document.Form1.submit();\n";
	$htmlbody .= "}\n";
	$htmlbody .= "function SetComa(fid,fidn)\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	document.Form1.FID.value = fid;\n";
	$htmlbody .= "	document.Form1.FIDN.value = 1;\n";
	$htmlbody .= "	document.Form1.submit();\n";
	$htmlbody .= "}\n";
	$htmlbody .= "function SetCmd2(cmd)\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	document.Form1.CMDID.value = cmd;\n";
	$htmlbody .= "	document.Form1.SC.value = 'DSP_PGMMAINMENU';\n";
	$htmlbody .= "	document.Form1.submit();\n";
	$htmlbody .= "}\n";



	$htmlbody .= "//-->\n";
	$htmlbody .= "</SCRIPT>\n";


	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "var subCheckFlg = false;\n";
	$htmlbody .= "function subCheck()\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	if (subCheckFlg){\n";
	$htmlbody .= "		return false;\n";
	$htmlbody .= "	}else{\n";
	$htmlbody .= "		subCheckFlg = true;\n";
	$htmlbody .= "		return true;\n";
	$htmlbody .= "	}\n";
	$htmlbody .= "}\n";
	$htmlbody .= "//-->\n";
	$htmlbody .= "</SCRIPT>\n";




#	$htmlbody .= "</center> \n";


#	$htmlbody .= "       <table border=0  bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";
#
#	$htmlbody .= "        <tr> \n";
#	$htmlbody .= "          <td width=\"50%\" bgcolor=#9999FF>\n";
#	$htmlbody .= "          </td>\n";
#	$htmlbody .= "        </tr> \n";
#
#	$htmlbody .= "        <tr> \n";
#	$htmlbody .= "          <td >\n";


	$htmlbody .= "<center>\n";

#	$htmlbody .= "<font size=\"3\" color=#9966FF><b>●ツクル君のめくりっこ２</b></font><br>\n";
	$htmlbody .= "<font size=\"3\"><b>第 $PgmID 回 ツクル君のめくりっこ２ 今回のステージ $TStagenam </b></font><br>\n";

	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form1 onSubmit=\"return subCheck()\" >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"dsp_pgmgame2\">\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"BAXX\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"\"  NAME=\"FID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"FIDN\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$PgmID\"  NAME=\"PGMID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$CmdID\"  NAME=\"CMDID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$htmlbody .= "       <table border=0   align=\"center\" width=\"100%\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"100%\" >\n";


	$htmlbody .= "<table cellspacing=\"0\" bgcolor=#00FF00 border=2 bordercolor=#000000>\n";
	#$htmlbody .= " <tr>\n";
	#$htmlbody .= "  <td width=32 heigth=32>\n";
	#$htmlbody .= "   <img src=images/coma_kuro.gif border=0 name=kurokaiten onClick=\"SetKuro();\">\n";




	$htmlbody .= "$HtmlDataPrint";



	#$htmlbody .= "  </td>\n";
	#$htmlbody .= " </tr>\n";
	$htmlbody .= "</table>\n";

	$htmlbody .= "          </td >\n";
	$htmlbody .= "        </tr> \n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td width=\"100%\" >\n";

	#$htmlbody .= "<br>\n";
	$htmlbody .= "<font size=\"2\">オセロゲームのようなものです。</font><br>\n";
	$htmlbody .= "<font size=\"2\">黒のこまで白のこまを挟んで反転させ、最終的に黒のこまが多くなれば、あなた様の勝ちです。</font><br>\n";
	$htmlbody .= "<font size=\"2\">あなた様が勝つことができると、さらにチャレンジゲームに参加することができます。</font><br>\n";
	#$htmlbody .= "<br>\n";

	$htmlbody .= "<font size=\"2\"><b>見事勝つことができると、「かけたＧＰ×黒のこま数」ＧＰ獲得できます。</b></font><br>\n";

	#$htmlbody .= "<br>\n";
	$htmlbody .= "<font size=\"2\"><b>チャレンジゲームまでいき正解すると、さらに「かけたＧＰ×黒のこま数×３」のＧＰ獲得となります。</b></font><br>\n";




	$PistrPGMID = $PgmID;
	$PistrMEMBID = $MembID;
	SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない
		#$htmlbody .= "<font size=\"3\"><b>今回のツクル君のめくりっこ２へ参加していません。</b></font><br>\n";
		#$htmlbody .= "<font size=\"3\"><b>下記で、参加する事が可能\です。</b></font><br>\n";

		$Fidkitaigp = 0;

	       	$Kurosu = 0;
	       	$Sirosu = 0;
	       	$Haisu = 0;
	       	$T3su = 0;
	       	$Allsu = 0;
	       	$Winkoma = 0;
	       	$Quizcnt = 0;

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
	}

	if ($CmdID == 1){

		if ($Winkoma >0){

		}else{



			$Winkoma=0;

			#かけたＧＰをマイナスします。

			$htmlbody .= " <br>あなたが前回かけたGPは、 $Fidkitaigp GPです。<br>\n";

			$Getgp = 0;


			#枚数かけるかけたＧＰを獲得！
			$Getgp = $Fidkitaigp * -1;
			$Getgpsum = $Getgp;

			if ($Winkoma == 0){


				#デフォルト値の設定を変更
				$Gp=$Gp+$Getgp;
				SQL_UPD_ANM6010_MEMBGP($PiobjRDB_Database);

				$Getgpf=0+$Getgp;

				#ＧＰログ
				SQL_INS_ANM6050_GETGP($PiobjRDB_Database);

				if ($Getgp > 0){
					$Gpmsg=" $Getgp GP獲得。\n";
				}else{
					$Gpmsg=" $Getgp GP失った。\n";
				}

			}else{

				if ($Getgp > 0){
					#$Gpmsg=" $Getgp GP獲得。\n";
					$Gpmsg=" すでに加算済みです。\n";
				}else{
					#$Gpmsg=" $Getgp GP失った。\n";
					$Gpmsg=" すでに減算済みです。\n";
				}
			}


			if ($Getgpsum > 0){
				$htmlbody .= "\n";
				$htmlbody .= "$THname 様は 「はじめからやる！」のため $Getgpsum ＧＰ獲得なされました。\n";
				$htmlbody .= "<br>\n";
				$htmlbody .= "※$Gpmsg\n";

			}else if ($Getgpsum < 0){
				$htmlbody .= "\n";
				$htmlbody .= "$THname 様は 「はじめからやる！」のため $Getgpsum ＧＰ失ってしまいました。\n";
				$htmlbody .= "<br>\n";
				$htmlbody .= "※$Gpmsg\n";
			}else{
				$htmlbody .= "\n";
				$htmlbody .= "$THname 様は 「はじめからやる！」のためＧＰの増減はありませんでした。\n";
				$htmlbody .= "\n";
			}

			$PistrPGMID=$PgmID;
			$PistrMEMBID=$MembID;
			SQL_DEL_PGM3540_PGMID($PiobjRDB_Database);

			$PistrPGMID=$PgmID;
			$PistrMEMBID=$MembID;
			SQL_DEL_PGM3530_PGMIDMEMBID($PiobjRDB_Database);

		}

	}








	$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>１ゲーム あたり、 $GpMax ＧＰまでが上限です。</b></font><br>\n";


	if ( $Gp >  $GpMax * 1){
		$Gp = $GpMax * 1;
	}

	$htmlbody .= "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $Gp ＧＰまで </font> かけることが出来ます。</b></font><br>\n";

	$PistrPGMID = $PgmID;
	$PistrMEMBID = $MembID;
	SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない
		$htmlbody .= "<font size=\"3\"><b>今回のツクル君のめくりっこ２へ参加していません。</b></font><br>\n";
		$htmlbody .= "<font size=\"3\"><b>下記で、参加する事が可能\です。</b></font><br>\n";

		$Fidkitaigp = (int)($Gp*0.1);
		if ($Fidkitaigp < 1){
			$Fidkitaigp = $Gp;
		}

#		##前回のゲームでかけていたＧＰをデフォルトにします。
#
#		$PistrMEMBID = $MembID;
#		SQL_CHK_3530_MEMBID($PiobjRDB_Database);
#		if ($intRet == 0){
#		}else{
#			$ref = mysql_fetch_array($sth);
#
#		       	$Fidkitaigp = $ref['FIDKITAIGP'};
#
#		}


		##前回のゲームでかけていたＧＰをデフォルトにします。

		$PistrMEMBID = $MembID;
		SQL_CHK_PGM3530_MAXPGMIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$MaxpgmID = $ref['MAXPGMID'];

			$PistrPGMID = $MaxpgmID;
			$PistrMEMBID = $MembID;
			SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);

				if ($ref['FIDKITAIGP'] > 0){
					$Fidkitaigp = $ref['FIDKITAIGP'];
				}
			}


		}

	       	$Kurosu = 0;
	       	$Sirosu = 0;
	       	$Haisu = 0;
	       	$T3su = 0;
	       	$Allsu = 0;
	       	$Winkoma = 0;
	       	$Quizcnt = 0;

		$Hcnt=$sec.$min.$hour.$mday;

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

	       	$Hcnt = $ref['HCNT'];
		
	}

	$htmlbody .= "          </td >\n";
	$htmlbody .= "        </tr> \n";
	$htmlbody .= "       </table >\n";

	$htmlbody .= "<br>\n";


	#日付と時刻を確認して、23:00を超えていたらワーニングを出します。
	if ($hour > 22){

		$htmlbody .= "<font color=\"#9999FF\" size=\"2\"><br>\n";
		$htmlbody .= "現在の時刻は $Trktim です。日付をまたいでのゲームはできません。<br>ゲーム中でも途中キャンセルとなってしまいます。<br>（時間切れによる途中キャンセルの場合は、ＧＰの増減は発生しません）<br>\n";
		$htmlbody .= "「第 $PgmID 回 ツクル君のめくりっこ！ 今回のステージ $TStagenam 」が<br>行える時間がわずかしかありませんので、ご注意ください。<br>\n";
		$htmlbody .= "</font><br>\n";
	}

	#ゲームに参加している場合は、表示のみ行い、ゲームの続きをするで続行する
#まだゲームしていない場合は、初期化する
	$PistrPGMID = $PgmID;
	$PistrMEMBID = $MembID;
	SQL_CHK_PGM3530_PGMIDMEMBID($PiobjRDB_Database);
	if ($intRet == 0){

		##$htmlbody .= "あなたのかけるＧＰ<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\"> GPかける<br>\n";

		$htmlbody .= "<strong><font color=\"#000000\" size=\"4\">あなたのかけるＧＰ：</font></strong> \n";
		$htmlbody .= "<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\" size=\"8\"\n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "<b>GPかける</b><br>\n";

		$htmlbody .= "<br>\n";
		$htmlbody .= "<input type=submit  value=\"これで挑戦する\" name=bsubmit \n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		$htmlbody .= ">\n";
		$htmlbody .= "<br>一度かけると、取り消すことはできなくなります。ご注意ください。<br>\n";
		$htmlbody .= "<br>\n";
		$htmlbody .= "かけるGPを入力し、「これで挑戦する」ボタンを押すとゲームが開始されます。<br>\n";

	}else{


		#ゲームの勝敗が決まっている場合、すでに勝利している場合は、翌日のチャレンジとなります。

		if ($Winkoma >0){

			$htmlbody .= "本日のチャレンジは終了しました。<br>\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "翌日になれば、チャレンジが可能\になります。<br>\n";
			$htmlbody .= "お楽しみにお待ちください！<br>\n";
			$htmlbody .= "<br>\n";
			#$htmlbody .= "<input type=submit  value=\"引き続き挑戦する\" name=bsubmit ><br>\n";
			#$htmlbody .= "「引き続き挑戦する」ボタンを押すとゲームが再開されます。<br>\n";

		}else{
			$htmlbody .= "前回は あなた様は $Fidkitaigp GPかけていました<br>\n";
#			$htmlbody .= "<br>\n";
#			$htmlbody .= "<input type=submit  value=\"引き続き挑戦する\" name=bsubmit ><br>\n";
#			$htmlbody .= "「引き続き挑戦する」ボタンを押すとゲームが再開されます。<br>\n";
#
#			#$htmlbody .= "「はじめからやる」ボタンを押すと、一度クリアされますが、あなた様のＧＰから 今回かけたＧＰ $Fidkitaigp GPが減算されます。<br>\n";
#			#$htmlbody .= " <input type=\"button\" name=\"button2\" value=\"はじめからやる\"  onClick=\"SetCmd2('1');\" ><br>\n";
#
#			$htmlbody .= "一日一回のゲームです。一度ゲームを始めるとやり直すことはできません。<br>\n";#
#			$htmlbody .= " <input type=\"button\" name=\"button2\" value=\"もう一度やる\"  onClick=\"SetCmd2('1');\" ><br>\n";



			#$htmlbody .= "あなたのかけるＧＰ<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\"> GPかける<br>\n";

			$htmlbody .= "<strong><font color=\"#000000\" size=\"4\">あなたのかけるＧＰ：</font></strong> \n";
			$htmlbody .= "<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\" size=\"8\"\n";
			$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
			$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
			$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			$htmlbody .= " onMouseOver=\"this.focus()\" \n";
			$htmlbody .= ">\n";
			$htmlbody .= "<b>GPかける</b><br>\n";

			$htmlbody .= "<br>\n";
			$htmlbody .= "<input type=submit  value=\"これで挑戦する\" name=bsubmit \n";
			$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
			$htmlbody .= ">\n";
			$htmlbody .= "<br>一度かけると、取り消すことはできなくなります。ご注意ください。<br>\n";
			$htmlbody .= "<br>\n";
			$htmlbody .= "かけるGPを入力し、「これで挑戦する」ボタンを押すとゲームが開始されます。<br>\n";


		}
	}


	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$Hcnt\"  NAME=\"HCNT\" >\n";
	$htmlbody .= "</FORM>\n";
	$htmlbody .= "</center>\n";

	#$htmlbody .= "          </td >\n";
	#$htmlbody .= "        </tr> \n";
	#$htmlbody .= "       </table>\n";

	$htmlbody .= "<br>\n";

/*

	$htmlbody .= "<center>\n";
	$htmlbody .= "うまく、御遊戯が行えない場合は、お手数ですが、下記URLをクリックしていただいて、Flash Player をダウンロード、インストールして頂きますようお願い致します。<br>\n";
	$htmlbody .= "Flash Player は、無料ですので、ご安心ください。これにより、より快適に御遊戯頂ける様になりました。<br>\n";
	$htmlbody .= "<a href=\"http://www.macromedia.com/jp/software/flashplayer/\" target=\"_blank\" >ここをクリック！ http://www.macromedia.com/jp/software/flashplayer/</a><br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "Flash Player は最新のものをお使いください。Flash Player 6 以上を推奨しています。（5以下は、正常に動作しません）<br>\n";
	$htmlbody .= "Flash Player 5 以下をお使いの場合は、Flash Player 6 以上へアップグレード（再インストール）して頂きますようお願い致します。<br>\n";
	$htmlbody .= "                        このページは、このまま閉じてください。\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "</center>\n";
	$htmlbody .= "<br>\n";

*/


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
