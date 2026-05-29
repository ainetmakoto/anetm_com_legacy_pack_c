<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");


	//ここで一旦、ログインできるか確認する
	//引数に値をセット
	$PistrMEMBID = $MembID;		  
	//メンバーＩＤのチェック
	SQL_CHK_ANM6010_MEMBIDALLSTS($PiobjRDB_Database);

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;

	if ($intRet == 0){
	//新規追加する


		//SQL_INS_6010_MEMBID();

	}else{
	//すでに登録済みの場合は、無視


		$ref = mysql_fetch_array($sth);

        	$Email = $ref['EMAIL'];
        	$Hname = $ref['HNAME'];
        	$Pass = $ref['PASS'];
        	$Ybnno = $ref['YBNNO'];
        	$AdrkenID = $ref['ADRKENID'];
        	$Gp = $ref['GP'];
        	$Vp = $ref['VP'];
        	$Birthdaynen = $ref['BIRTHDAYNEN'];
        	$MonthID = $ref['MONTHID'];
        	$DayID = $ref['DAYID'];
        	$SexID = $ref['SEXID'];
        	$SyokuID = $ref['SYOKUID'];
        	$JyusyoID = $ref['JYUSYOID'];
        	$SyID = $ref['SYID'];
        	$Imode = $ref['IMODE'];
        	$OyamembID = $ref['OYAMEMBID'];

	       	$Login = $ref['LOGIN'];
	       	$Nkyymd = $ref['NKYYMD'];
	       	$Nkytim = $ref['NKYTIM'];

        	$Cmpname = $ref['CMPNAME'];
        	$Cmpnamef = $ref['CMPNAMEF'];

        	$Simei = $ref['SIMEI'];
        	$Simeif = $ref['SIMEIF'];
        	$Adrsi = $ref['ADRSI'];
        	$Jtelno = $ref['JTELNO'];
        	$Faxno = $ref['FAXNO'];

	}




	$TCmpname=COV_TAGSTR($Cmpname);
	$TCmpnamef=COV_TAGSTR($Cmpnamef);
	$TSimeif=COV_TAGSTR($Simeif);
	$TSimei=COV_TAGSTR($Simei);
	$TYbnno=COV_TAGSTR($Ybnno);
	$TAdrkenID=COV_TAGSTR($AdrkenID);
	$TAdrsi=COV_TAGSTR($Adrsi);
	$TJtelno=COV_TAGSTR($Jtelno);
	$TFaxno=COV_TAGSTR($Faxno);
	$TBirthdaynen=COV_TAGSTR($Birthdaynen);
	$TMonthID=COV_TAGSTR($MonthID);
	$TDayID=COV_TAGSTR($DayID);
	$TSexID=COV_TAGSTR($SexID);
	$THname=COV_TAGSTR($Hname);
	$TEmail=COV_TAGSTR($Email);
	$TPass=COV_TAGSTR($Pass);


$htmlbody .= $Hname."様<br />\n";





	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "function doIt3(stcall,act,ac2)\n";
	$htmlbody .= "{\n";
	$htmlbody .= "	document.Form.ODERID.value = act;\n";
	$htmlbody .= "	document.Form.SEQID.value = ac2;\n";
	$htmlbody .= "	document.Form.AC.value = \"\" ;\n";
	$htmlbody .= "	document.Form.SC.value = stcall;\n";
	$htmlbody .= "	document.Form.submit();\n";
	$htmlbody .= "}\n";
	$htmlbody .= "//-->\n";
	$htmlbody .= "</SCRIPT>\n";



	//$htmlbody .= " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	//$htmlbody .= "  <tr>\n";
	//$htmlbody .= "    <td>\n";
	//$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
	//$htmlbody .= "        <tr> \n";
	//$htmlbody .= "          <td> \n";
	//$htmlbody .= "\n";
	//$htmlbody .= "\n";


	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_membsyohinkaku\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$htmlbody .= "              <input type=\"hidden\" name=\"ODERID\" value=\"$OderID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SEQID\" value=\"$SeqID\" >\n";

	$htmlbody .= "●最近のご当選 \n";
	//$PistrODERID = $OderID;		  
	//$PistrSEQID = $SeqID;		  
	//SQL_CHK_6970_ODERIDSEQIDMEMBID();


	$PistrODERID = $OderID;		  
	$PistrSEQID = $SeqID;		  
	$PistrKENSAK = "  "."ODERID = '".$PistrODERID."'";
	$PistrKENSAK .= " and "."SEQID = '".$PistrSEQID."'";
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	SQL_CHK_ANM6970_ALLKENSAK($PiobjRDB_Database);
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

		//$htmlbody .= "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		//$htmlbody .= " <tr> \n";
		//$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
//		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>日付 </b></font>\n";
		//$htmlbody .= " </td> \n";
		//$htmlbody .= "  <td> \n";
//		$htmlbody .= "$Strymd \n";
		//$htmlbody .= "  </td> \n";
		//$htmlbody .= " </tr> \n";

		//$htmlbody .= " <tr> \n";
		//$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
//		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>賞品 </b></font>\n";
		//$htmlbody .= " </td> \n";
		//$htmlbody .= "  <td> \n";
//		$htmlbody .= "$TTkrvpnam \n";
		//$htmlbody .= "  </td> \n";
		//$htmlbody .= " </tr> \n";

		//$htmlbody .= " <tr> \n";
		//$htmlbody .= " <td align=center bgcolor=#9966FF width=\"30%\"> \n";
//		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>ご当選のコメント </b></font>\n";
		//$htmlbody .= " </td> \n";
		//$htmlbody .= "  <td> \n";
//		$htmlbody .= "   <textarea name=\"MELMAGX\" cols=\"71\" rows=\"10\" >$ZMelmagx</textarea>\n";
		//$htmlbody .= "  </td> \n";
		//$htmlbody .= " </tr> \n";
	
		//$htmlbody .= "</table> \n";



///////////////////////


		$htmlbody .= "                        <strong><font size=\"4\">日付：&nbsp;</font></strong>\n";
		$htmlbody .= "$Strymd\n";
		$htmlbody .= "<br>\n";
		$htmlbody .= "<br>\n";


		$htmlbody .= "                        <strong><font size=\"4\">賞品：&nbsp;</font></strong>\n";
		$htmlbody .= "$TTkrvpnam\n";
		$htmlbody .= "<br>\n";
		$htmlbody .= "<br>\n";

		$htmlbody .= "                        <strong><font size=\"4\">ご当選のコメント：&nbsp;</font></strong>\n";
		//$htmlbody .= "                        <input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
		//$htmlbody .= ">\n";
		$htmlbody .= "   <textarea name=\"MELMAGX\" cols=\"71\" rows=\"10\" >$ZMelmagx</textarea>\n";
		//$htmlbody .= "                            <font color=\"#999999\">例）山田  太郎</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "<br>\n";






///////////////////////


/*


		//$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
		//$htmlbody .= "                      <tr>\n";
		//$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名</font></strong></td>\n";
		$htmlbody .= "                        <td><input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                            <font color=\"#999999\">例）山田  太郎</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                      <tr>\n";
		$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">氏名フリガナ</font></strong></td>\n";
		$htmlbody .= "                        <td><input type=\"text\" name=\"SIMEIF\" size=\"20\" value=\"$TSimeif\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                            <font color=\"#999999\">例）ヤマダ  タロウ</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                      <tr>\n";
		$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">郵便番号</font></strong></td>\n";
		$htmlbody .= "                        <td><input type=\"text\" name=\"YBNNO\" size=\"20\" value=\"$TYbnno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                            <font color=\"#999999\">例）847-1234</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                      <tr>\n";
		$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">住所</font></strong></td>\n";
		$htmlbody .= "                        <td>\n";

		$htmlbody .= "                              <select name=\"ADRKENID\" size=\"1\"\n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onmouseover=\"this.focus()\" \n";
		$htmlbody .= ">\n";


//		#$htmlbody .= "                          <option>下記より選択してください</option>\n";
//		SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
//		#件数の獲得
		SQL_CHK_ANM6330_ADRKENIDALLORDERADRKENID($PiobjRDB_Database);
//		$reccount = $sth->rows;
		while($ref = mysql_fetch_array($sth)) {
	        	$SAdrkenID = $ref['ADRKENID'];
	        	$SAdrkennam = $ref['ADRKENNAM'];
			if ($SAdrkenID == $AdrkenID ) {
				$htmlbody .= "        		<option value=$SAdrkenID selected>$SAdrkennam</option>\n";
			}
			else {
				$htmlbody .= "        		<option value=$SAdrkenID>$SAdrkennam</option>\n";
			}
		}


		$htmlbody .= "                              </select>\n";



		$htmlbody .= "                          <input type=\"text\" name=\"ADRSI\" size=\"40\"  value=\"$TAdrsi\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                          <font color=\"#999999\">例）福岡市西区</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                      <tr>\n";
		$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">電話番号</font></strong></td>\n";
		$htmlbody .= "                        <td><input type=\"text\" name=\"JTELNO\" size=\"20\"  value=\"$TJtelno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                            <font color=\"#999999\">例）000-000-0000</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                      <tr>\n";
		$htmlbody .= "                        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ＦＡＸ番号</font></strong></td>\n";
		$htmlbody .= "                        <td><input type=\"text\" name=\"FAXNO\" size=\"20\"  value=\"$TFaxno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                            <font color=\"#999999\">例）000-000-0000</font></td>\n";
		$htmlbody .= "                      </tr>\n";
		$htmlbody .= "                    </table>\n";


*/







	//	$htmlbody .= "                        <strong><font size=\"4\">会社名：&nbsp;</font></strong>\n";
	//	$htmlbody .= "                        <input type=\"text\" name=\"CMPNAME\" size=\"20\" value=\"$Cmpname\" \n";
	//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	//	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	//	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	//	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	//	$htmlbody .= ">\n";
	//	$htmlbody .= "                            <font color=\"#999999\">例）山田株式会社</font>\n";
	//	$htmlbody .= "                <br>\n";
	//	$htmlbody .= "                        <strong><font size=\"4\">会社名フリガナ：&nbsp;</font></strong>\n";
	//	$htmlbody .= "                        <input type=\"text\" name=\"CMPNAMEF\" size=\"20\" value=\"$Cmpnamef\" \n";
	//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	//	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	//	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	//	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	//	$htmlbody .= ">\n";
	//	$htmlbody .= "                            <font color=\"#999999\">例）ヤマダカブシキガイシャ</font>\n";
	//	$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">氏名：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                            <font color=\"#999999\" size=\"2\">例）山田  太郎</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">氏名フリガナ：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <input type=\"text\" name=\"SIMEIF\" size=\"20\" value=\"$TSimeif\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                            <font color=\"#999999\" size=\"2\">例）ヤマダ  タロウ</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">郵便番号：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <input type=\"text\" name=\"YBNNO\" size=\"20\" value=\"$TYbnno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                            <font color=\"#999999\" size=\"2\">例）847-1234</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">住所：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        \n";

		$htmlbody .= "                              <select name=\"ADRKENID\" size=\"1\"\n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onmouseover=\"this.focus()\" \n";
		$htmlbody .= ">\n";


		//$htmlbody .= "                          <option>下記より選択してください</option>\n";
		SQL_CHK_ANM6330_ADRKENIDALLORDERADRKENID($PiobjRDB_Database);
		//件数の獲得
	//	$reccount = $sth->rows;
		while($ref = mysql_fetch_array($sth)) {
	        	$SAdrkenID = $ref['ADRKENID'];
	        	$SAdrkennam = $ref['ADRKENNAM'];
			if ($SAdrkenID == $AdrkenID ) {
				$htmlbody .= "        		<option value=$SAdrkenID selected>$SAdrkennam</option>\n";
			}
			else {
				$htmlbody .= "        		<option value=$SAdrkenID>$SAdrkennam</option>\n";
			}
		}


		$htmlbody .= "                              </select>\n";


		$htmlbody .= "                          <input type=\"text\" name=\"ADRSI\" size=\"40\"  value=\"$TAdrsi\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                          <font color=\"#999999\" size=\"2\">例）福岡市西区</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">電話番号：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <input type=\"text\" name=\"JTELNO\" size=\"20\"  value=\"$TJtelno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                            <font color=\"#999999\" size=\"2\">例）000-000-0000</font>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <strong><font size=\"4\">ＦＡＸ番号：&nbsp;</font></strong>\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                        <input type=\"text\" name=\"FAXNO\" size=\"20\"  value=\"$TFaxno\" \n";
//		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//		$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//		$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//		$htmlbody .= " onMouseOver=\"this.focus()\" \n";
		$htmlbody .= ">\n";
		$htmlbody .= "                <br>\n";
		$htmlbody .= "                            <font color=\"#999999\" size=\"2\">例）000-000-0000</font>\n";
		$htmlbody .= "                <br>\n";






	}



	$htmlbody .= "      <br>        <center>\n";
	$htmlbody .= "          <font size=\"2\">\n";
	$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"これで賞品の発送を依頼する\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                                <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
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
