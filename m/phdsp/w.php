<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8120.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8020.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8080.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");


	$MonsyuID = substr($AC,0,14);
	$MakmembID = substr($AC,14,8);



	#問題集の情報を取得します。
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	$PistrKENSAK = " MAKMEMBID = '".$MakmembID."'";
	$PistrKENSAK.= " and MONSYUID = '".$MonsyuID."'";
	$PistrGROUPBY='';
	$PistrORDERBY="";
	$PistrLIMIT='';
//	SQL_CHK_WEB8020_MONSYUIDMAKMEMBID($PiobjRDB_Database);
	SQL_CHK_WEB8020_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	if ($intRet == 0){
		$InputErrMsg1 = "該当するメルマガテストは登録されておりません。";
		//$InputErrMsg2 = "システムエラーが発生しました。";
		//$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();
		exit;
	}
	else {

		while($ref = mysql_fetch_array($sth)) {
	        	$Monsyunam = $ref['MONSYUNAM'];
	        	$Secnam = $ref['SECNAM'];
	        	$Allpoint = $ref['ALLPOINT'];
	        	$Gokakupoint = $ref['GOKAKUPOINT'];
	        	$Monsyumemo = $ref['MONSYUMEMO'];
	        	$SbtID = $ref['SBTID'];
	        	$SecID = $ref['SECID'];

			//$PiSbtID = $SbtID;
			//GET_SBTIDMSG();
			//$Sbtnam = $PiSbtname;

		}
	}



	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "function doIt(stcall,act)\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	document.Form.Action.value = act;\n";
	$htmlbody .= "	document.Form.SC.value = stcall;\n";
	$htmlbody .= "	document.Form.submit();\n";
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

	$htmlbody .= "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";
        #$htmlbody .= "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	#$htmlbody .= "</center> \n";

	$htmlbody .= "<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form onSubmit=\"return subCheck()\">\n";
	//$htmlbody .= "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form onSubmit=\"return subCheck()\">\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=Action value=\"AOUT\">\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=SC value=\"wa\">\n";
	$htmlbody .= "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=EMAIL size=23 maxlength=8 value=$Email >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=HNAME size=23 maxlength=8 value=$Hname >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=MONSYUID size=23 maxlength=8 value=$MonsyuID >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=MAKMEMBID size=23 maxlength=8 value=$MakmembID >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=MAXREC size=23 maxlength=8 value=$Maxrec >\n";
	$htmlbody .= "<INPUT TYPE=hidden NAME=SECID value=$SecID >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$htmlbody .= "<center> \n";

	$htmlbody .= "<table border=\"0\" width=\"70%\" cellspacing=\"0\" cellpadding=\"0\">\n";
	$htmlbody .= "<tr>\n";
	$htmlbody .= "<td >\n";

	$htmlbody .= "<font size=\"4\"><b>◆問題</b></font><br>\n";




	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_WEB8080_MONSYUIDMAKMEMBID($PiobjRDB_Database);

	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";

	if ($intRet == 0){
		$htmlbody .= "該当するテストは登録されておりません。 <br>\n";
	}
	else {





		while($ref = mysql_fetch_array($sth)) {
	        	$MonsyuID = $ref['MONSYUID'];
	        	$MakmembID = $ref['MAKMEMBID'];
	        	$QuesID = $ref['QUESID'];
	        	$Questext = $ref['QUESTEXT'];
	        	$SelID = $ref['SELID'];
	        	$Seltext = $ref['SELTEXT'];

	        	$Queskst = $ref['QUESKST'];





			$QUESSEQ = 'SEQQ'.$QuesID;
			$htmlbody .= "<input type=hidden value=$QuesID name=$QUESSEQ>\n";


			//$PistrTAGSTR=$Questext;
			//COV_TAGSTR();
			//$TQuestext=$PistrTAGSTR;
			//$PistrTAGSTR=$Seltext;
			//COV_TAGSTR();
			//$TSeltext=$PistrTAGSTR;

			$TQuestext=COV_TAGSTR($Questext);
			$TSeltext=COV_TAGSTR($Seltext);


			$htmlbody .= "<font size=\"3\"><b>$TQuestext</b></font><br>\n";


			$htmlbody .= "<br>\n";
			$htmlbody .= "<br>\n";


			$htmlbody .= "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";



			#選択肢
			$SELSEQ = 'SEQS'.$QuesID;

			$htmlbody .= "                            <tr> \n";
			#$htmlbody .= "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
			$htmlbody .= "                              <td ><font size=\"2\"> \n";
			$htmlbody .= "                                <input type=radio name =$SELSEQ value =$SelID \n";
			$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#FFFFFF;border:1 solid #9966FF;\"\n";
			#$htmlbody .= " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			#$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#$htmlbody .= " onMouseOver=\"this.focus()\" \n";
			$htmlbody .= "> \n";
			$htmlbody .= "</font>\n";
			$htmlbody .= "<font size=\"3\">$TSeltext</font></td>\n";
			$htmlbody .= "                            </tr>\n";

			$OldQuesID = $QuesID;
			while($ref = mysql_fetch_array($sth)) {
		        	$MonsyuID = $ref['MONSYUID'];
		        	$MakmembID = $ref['MAKMEMBID'];
		        	$QuesID = $ref['QUESID'];
		        	$Questext = $ref['QUESTEXT'];
		        	$SelID = $ref['SELID'];
		        	$Seltext = $ref['SELTEXT'];

				//$PistrTAGSTR=$Questext;
				//COV_TAGSTR();
				//$TQuestext=$PistrTAGSTR;


				//$PistrTAGSTR=$Seltext;
				//COV_TAGSTR();
				//$TSeltext=$PistrTAGSTR;

				$TQuestext=COV_TAGSTR($Questext);
				$TSeltext=COV_TAGSTR($Seltext);
	

				if ($OldQuesID == $QuesID){
				#同じ問題番号のとき


					if (strlen($Seltext) == 0){
					}else{

						$htmlbody .= "                            <tr> \n";
						#$htmlbody .= "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
						$htmlbody .= "                              <td ><font size=\"2\"> \n";
						$htmlbody .= "                                <input type=radio name =$SELSEQ value =$SelID \n";
						$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#FFFFFF;border:1 solid #9966FF;\"\n";
						#$htmlbody .= " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
						#$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
						#$htmlbody .= " onMouseOver=\"this.focus()\" \n";
						$htmlbody .= "> \n";
						$htmlbody .= "</font>\n";
						$htmlbody .= "<font size=\"3\">$TSeltext</font></td>\n";
						$htmlbody .= "                            </tr>\n";
					}


				}else{
				#新しい問題番号が出現した



					$htmlbody .= "                          </table>\n";

					$htmlbody .= "<font size=\"4\"><b>◆問題</b></font><br>\n";

					$QUESSEQ = 'SEQQ'.$QuesID;
					$htmlbody .= "<input type=hidden value=$QuesID name=$QUESSEQ>\n";

					$htmlbody .= "<font size=\"3\"><b>$TQuestext</b></font><br>\n";

					$htmlbody .= "                          <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";

					#選択肢
					$SELSEQ = 'SEQS'.$QuesID;


					$htmlbody .= "                            <tr> \n";
					#$htmlbody .= "                              <td width=\"13\"><font size=\"2\">1.</font></td>\n";
					$htmlbody .= "                              <td ><font size=\"2\"> \n";
					$htmlbody .= "                                <input type=radio name =$SELSEQ value =$SelID>\n";
					$htmlbody .= "                                </font>\n";
					$htmlbody .= "                              <font size=\"3\">$TSeltext</font></td>\n";
					$htmlbody .= "                            </tr>\n";


					$OldQuesID = $QuesID;
			
				}


			}
		}

	}

	$htmlbody .= "                          </table>\n";

	$htmlbody .= "</td>\n";
	$htmlbody .= "</tr>\n";
	$htmlbody .= "</table>\n";

$htmlbody .= "<br />\n";
$htmlbody .= "回答を選択して「解答」ボタンを押すのらっ！<br />\n";
$htmlbody .= "<br />\n";
	
	if ($MembID == ''){
		$htmlbody .= "<font size=\"2\">GPをプレゼントするので、回答するには、VCONに参加してね。スピードくじも付いてくるよっ！</font><br>\n";
		$htmlbody .= "<font size=\"2\"><a href=\"$PCHOME_10/reg.htm\">参加する</a></font><br>\n";
	}else{
		$htmlbody .= "<input type=\"submit\" name=\"submit2\" value=\"解答\" \n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		$htmlbody .= ">\n";
	}
	$htmlbody .= "<br>\n";
	$htmlbody .= "<font size=\"2\">正解はE-mailにてお送りします。</font><br>\n";

	$htmlbody .= "</center> \n";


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
