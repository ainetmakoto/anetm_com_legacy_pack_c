<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";


	$ChkMelmagx=$Melmagx;
	$ChkMelmagx =  COV_TRIMSTR($ChkMelmagx);
	$ChkMelmagx =  str_replace("\n","",$ChkMelmagx);

	if ( strlen($ChkMelmagx) == 0 ){
		$InputErrMsg1 = "当選のコメントを入力してください。";
		DSP_INPUTERRMSG();
	}

	$PistrMELMAGXSTR = $Melmagx;
//	#COV_MELMAGXSTR();
	$TMelmagx=$PistrMELMAGXSTR;

$TZMelmagx=$TMelmagx;

$Email = COV_TRIMSTR($Email);
$Email =strtolower($Email);

$Pass = COV_TRIMSTR($Pass);





	$Ybnno=COV_TRIMSTR($Ybnno);
	$AdrkenID=COV_TRIMSTR($AdrkenID);
	$SyokuID=COV_TRIMSTR($SyokuID);
	$Birthdaynen=COV_TRIMSTR($Birthdaynen);
	$MonthID=COV_TRIMSTR($MonthID);
	$DayID=COV_TRIMSTR($DayID);
	$SexID=COV_TRIMSTR($SexID);
	$Hname=COV_TRIMSTR($Hname);
	$Email=COV_TRIMSTR($Email);
	$Pass=COV_TRIMSTR($Pass);


/*
	if (strlen($Hname) == 0 ) {
		$InputErrMsg1 = "あなたのハンドル名を入力してください。";
		DSP_INPUTERRMSG();
	}
	if(strlen($Email) == 0){
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if(strlen($Pass) == 0){
		$InputErrMsg1 = "あなたのパスワードを入力してください。";
		DSP_INPUTERRMSG();
	}
*/

	if (strlen($Ybnno) == 0 ) {
//#		$InputErrMsg1 = "あなたのお住まいの郵便番号を入力してください。";
//#		DSP_INPUTERRMSG();
	}else{

		if (substr($Ybnno,3,1) == '-' ) {
		}else{
			$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
			DSP_INPUTERRMSG();
		}
//		if ($Ybnno =~ /(.[0-9]*)\-(.[0-9]*)/)  {
		if (strlen($Ybnno) == 8 ) {
		}else{
			$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
			DSP_INPUTERRMSG();
		}
	}


	$CHname=COV_SINGQSTR($Hname);
	$CEmail=COV_SINGQSTR($Email);
	$CPass=COV_SINGQSTR($Pass);


	$CSimei=COV_SINGQSTR($Simei);
	$CSimeif=COV_SINGQSTR($Simeif);
	$CYbnno=COV_SINGQSTR($Ybnno);

	$CAdrkenID=COV_SINGQSTR($AdrkenID);
	$CAdrsi=COV_SINGQSTR($Adrsi);
	$CJtelno=COV_SINGQSTR($Jtelno);
	$CFaxno=COV_SINGQSTR($Faxno);
	$CSyokuID=COV_SINGQSTR($SyokuID);
	$CBirthdaynen=COV_SINGQSTR($Birthdaynen);
	$CMonthID=COV_SINGQSTR($MonthID);
	$CDayID=COV_SINGQSTR($DayID);
	$CSexID=COV_SINGQSTR($SexID);



	$THname=COV_TAGSTR($Hname);
	$TEmail=COV_TAGSTR($Email);
	$TPass=COV_TAGSTR($Pass);

	$TSimei=COV_TAGSTR($Simei);
	$TSimeif=COV_TAGSTR($Simeif);
	$TYbnno=COV_TAGSTR($Ybnno);

	$TAdrkenID=COV_TAGSTR($AdrkenID);
	$TAdrsi=COV_TAGSTR($Adrsi);
	$TJtelno=COV_TAGSTR($Jtelno);
	$TFaxno=COV_TAGSTR($Faxno);
	$TSyokuID=COV_TAGSTR($SyokuID);
	$TBirthdaynen=COV_TAGSTR($Birthdaynen);
	$TMonthID=COV_TAGSTR($MonthID);
	$TDayID=COV_TAGSTR($DayID);
	$TSexID=COV_TAGSTR($SexID);






	//ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$CEmail;
	SQL_CHK_RGM6010_EMAIL($PiobjRDB_Database);
	if ($intRet == 0){
	//新規追加する
	
	}else{
	//メールアドレスがすでにある

		if ($intRet > 1){
		//２件以上の場合、変更できなくします。

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();
		}else{
			//１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			//変更できなくします。
			while($ref = mysql_fetch_array($sth)) {
		        	$SMembID = $ref['MEMBID'];
				if ($SMembID == $MembID ) {

				}else{

					$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
					$InputErrMsg2 = "重複の登録はできません。";
					DSP_INPUTERRMSG();
				}
			}

			//print "	<INPUT TYPE=hidden NAME=RET2 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}



//都道府県
	$Adrkennam='';
	$PistrADRKENID=$AdrkenID;
	SQL_CHK_ANM6330_ADRKENID($PiobjRDB_Database);
	while($ref = mysql_fetch_array($sth)) {
        	$SAdrkenID = $ref['ADRKENID'];
        	$SAdrkennam = $ref['ADRKENNAM'];
		$Adrkennam=$SAdrkennam;
	}







	$htmlbody .= "<font size=\"3\" color=#FF6600><b>賞品発送依頼の確認画面です。<br>\n";
	$htmlbody .= "この情報でよろしければ「これで 賞品発送依頼 確定 します」ボタンをおしてねっ</b></font><br>\n";


	$htmlbody .= " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlbody .= "  <tr>\n";
	$htmlbody .= "    <td>\n";
	$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td> \n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";


	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_membsyohinok\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

//##メンバー基本情報

	#$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	#$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";

	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"CMPNAMEF\" value=\"$CCmpnamef\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"CMPNAME\" value=\"$CCmpname\" >\n";

	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SIMEIF\" value=\"$CSimeif\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SIMEI\" value=\"$CSimei\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"ADRSI\" value=\"$CAdrsi\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"JTELNO\" value=\"$CJtelno\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"FAXNO\" value=\"$CFaxno\" >\n";

	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	$htmlbody .= "              <input type=\"hidden\" name=\"ODERID\" value=\"$OderID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SEQID\" value=\"$SeqID\" >\n";



//##都道府県
	$Adrkennam='';
	$PistrADRKENID=$AdrkenID;
	//SQL_CHK_6330_ADRKENID();
	SQL_CHK_ANM6330_ADRKENID($PiobjRDB_Database);
	while($ref = mysql_fetch_array($sth)) {
        	$SAdrkenID = $ref['ADRKENID'];
        	$SAdrkennam = $ref['ADRKENNAM'];
		$Adrkennam=$SAdrkennam;
	}




	$htmlbody .= "●最近のご当選 \n";
	//$PistrODERID = $OderID;		  
	//$PistrSEQID = $SeqID;		  
	//$PistrMEMBID = $MembID;		  
	//SQL_CHK_6970_ODERIDSEQIDMEMBID();

	$PistrODERID = $OderID;		  
	$PistrSEQID = $SeqID;		  
	$PistrKENSAK = "  "."ODERID = '".$PistrODERID."'";
	$PistrKENSAK .= " and "."SEQID = '".$PistrSEQID."'";
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	SQL_CHK_RGM6970_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';


	$sthu = $sth;
	if ($intRet == 0){
		$htmlbody .= "            <p>ご当選履歴はありません。</p>\n";
	}else{



		$ref = mysql_fetch_array($sthu);

		$r++;

        	$OderID = $ref['ODERID'];
        	$SeqID = $ref['SEQID'];
        	$Vp = $ref['VP'];
        	$Mosts = $ref['MOSTS'];
        	$Tkrvpnam = $ref['TKRVPNAM'];
        	$Trkymd = $ref['TRKYMD'];
        	$Trktim = $ref['TRKTIM'];

		//$PistrTAGSTR = $Tkrvpnam;
		//COV_TAGSTR();
		//$TTkrvpnam=$PistrTAGSTR;
		$TTkrvpnam=COV_TAGSTR($Tkrvpnam);

		$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';

		$htmlbody .= "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>日付 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= "  <td> \n";
		$htmlbody .= "$Strymd \n";
		$htmlbody .= "  </td> \n";
		$htmlbody .= " </tr> \n";

		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>賞品 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= "  <td> \n";
		$htmlbody .= "$TTkrvpnam \n";
		$htmlbody .= "  </td> \n";
		$htmlbody .= " </tr> \n";

		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>ご当選のコメント </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= "  <td> \n";
		$htmlbody .= "   <textarea name=\"MELMAGX\" cols=\"71\" rows=\"10\" >$TZMelmagx</textarea>\n";
		$htmlbody .= "  </td> \n";
		$htmlbody .= " </tr> \n";
	
		$htmlbody .= "</table> \n";



	}


	$htmlbody .= "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";




	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $TSimei\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名フリガナ</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $TSimeif\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">郵便番号</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $TYbnno\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">住所</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $Adrkennam $TAdrsi\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">電話番号</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $TJtelno\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ＦＡＸ番号</font></strong></td>\n";
	$htmlbody .= "        <td>\n";

	$htmlbody .= "          $TFaxno\n";

	$htmlbody .= "          </td>\n";
	$htmlbody .= "      </tr>\n";

	$htmlbody .= "   </table>\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <br>        <center>\n";
	$htmlbody .= "          <font size=\"2\">\n";
	$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"これで 賞品発送依頼 確定 します\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                                <input type=\"button\" name=\"reset\" value=\"戻る\"   onClick=history.go(-1)\n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "          </font>\n";
	$htmlbody .= "        </center>\n";
	$htmlbody .= "		      </form>\n";
	$htmlbody .= "</td>\n";
	$htmlbody .= "  </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "	</td>\n";
	$htmlbody .= "  </tr>\n";
	$htmlbody .= "</table>\n";
	$htmlbody .= "\n";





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
