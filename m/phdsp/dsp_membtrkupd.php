<?php
//sc=dsp_membtrkupd
//登録情報変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";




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


if ( strpos("data".$Email,"freeuser@anetm.com") >0){

//ゲストで参加中は、初期化します。
$Hname='';
$Email='';
$Pass='';

}else{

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


	//メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn == $PCREGKBNID_01){
		$htmlbody .= "下記内容をご登録いただくだけで、獲得できるBPが10倍にアップします！<br>\n";
		$htmlbody .= "さらに、賞品獲得のチャンスが倍増です！<br>\n";

	}



	$htmlbody .= "        <table width=\"90%\" border=\"0\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#00FF00\">\n";
	$htmlbody .= "          <tr>\n";
	$htmlbody .= "            <td>\n";





	$htmlbody .= "			        <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	$htmlbody .= "          <tr> \n";
	$htmlbody .= "            <td width=\"5%\">   </td>\n";
	$htmlbody .= "            <td width=\"95%\"> \n";

	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_membtrkupdkaku\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


	//$htmlbody .= "                <a name=\"NEWTRK\">七福神のメールでビンゴ！</a> <br>\n";
	//$htmlbody .= "                <br>\n";
	$htmlbody .= "                <strong><font size=\"4\">ハンドル名：&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</font></strong>                \n";
	$htmlbody .= "                <input type=\"text\" name=\"HNAME\" value=\"$THname\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:active;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                例）ビンゴ太郎<br>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                <strong><font size=\"4\">メールアドレス：&nbsp;</font></strong>                \n";
	$htmlbody .= "                <input type=\"text\" name=\"EMAIL\"  size=\"40\" value=\"$TEmail\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                例）user@anetm.com<br>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                <strong><font size=\"4\">パスワード ：&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</font></strong>                \n";
	$htmlbody .= "                <input type=\"password\" name=\"PASS\" size=\"16\" maxlength=\"8\" value=\"$TPass\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                半角英数字4桁～8桁 <br>\n";
	$htmlbody .= "                <br>\n";
	//$htmlbody .= "                <input type=\"checkbox\" name=\"YKOKUMGZ\" checked>\n";
	//$htmlbody .= "【予告】七福神のメールでビンゴ！を受け取る（事前にビンゴの抽選番号を３つお伝えします。ビンゴチャンス拡大！）\n";




	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "●下記は、賞品を発送する為の住所情報です。必須ではありませんが、ご当選時に下記情報のご登録が無い場合は、賞品の発送が行えません。ご当選より７日以内にご登録を確認できない場合は、ご当選は無効とさせて頂きますのでご了承ください。<br>\n";
	$htmlbody .= "個人情報のお取り扱いにおきまして、より安全に運用させて頂く為に、メールで個人情報のやりとりを行うような運用は行いません。<br>\n";
	$htmlbody .= "                <br>\n";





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
	$htmlbody .= "                        <input type=\"text\" name=\"SIMEI\" size=\"20\" value=\"$TSimei\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                            <font color=\"#999999\">例）山田  太郎</font>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                        <strong><font size=\"4\">氏名フリガナ：&nbsp;</font></strong>\n";
	$htmlbody .= "                        <input type=\"text\" name=\"SIMEIF\" size=\"20\" value=\"$TSimeif\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                            <font color=\"#999999\">例）ヤマダ  タロウ</font>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                        <strong><font size=\"4\">郵便番号：&nbsp;</font></strong>\n";
	$htmlbody .= "                        <input type=\"text\" name=\"YBNNO\" size=\"20\" value=\"$TYbnno\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                            <font color=\"#999999\">例）847-1234</font>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                        <strong><font size=\"4\">住所：&nbsp;</font></strong>\n";
	$htmlbody .= "                        \n";

	$htmlbody .= "                              <select name=\"ADRKENID\" size=\"1\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onmouseover=\"this.focus()\" \n";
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
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                          <font color=\"#999999\">例）福岡市西区</font>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                        <strong><font size=\"4\">電話番号：&nbsp;</font></strong>\n";
	$htmlbody .= "                        <input type=\"text\" name=\"JTELNO\" size=\"20\"  value=\"$TJtelno\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                            <font color=\"#999999\">例）000-000-0000</font>\n";
	$htmlbody .= "                <br>\n";
	$htmlbody .= "                        <strong><font size=\"4\">ＦＡＸ番号：&nbsp;</font></strong>\n";
	$htmlbody .= "                        <input type=\"text\" name=\"FAXNO\" size=\"20\"  value=\"$TFaxno\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";
	$htmlbody .= "                            <font color=\"#999999\">例）000-000-0000</font>\n";
	$htmlbody .= "                <br>\n";




	$htmlbody .= "\n";
	$htmlbody .= "                <p align=\"center\"><font size=\"2\"><br>\n";
	$htmlbody .= "                  </font> \n";
	$htmlbody .= "                  <input type=\"submit\" name=\"Submitm\" value=\"これで情報の変更をする\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                  <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                  <br>\n";
	$htmlbody .= "                </p>\n";
	$htmlbody .= "            </FORM>\n";
	$htmlbody .= "            </td>\n";
	$htmlbody .= "          </tr>\n";
	$htmlbody .= "        </table>\n";
	$htmlbody .= "\n";
	$htmlbody .= "			</td>\n";
	$htmlbody .= "          </tr>\n";
	$htmlbody .= "        </table>\n";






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
