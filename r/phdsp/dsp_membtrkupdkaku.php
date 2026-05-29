<?php
//sc=dsp_membtrkupdkaku
//登録情報変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");


$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";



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

$Email =strtolower($Email);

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





	//ここで、ハンドル名の重複をチェックする
	$PistrKENSAK=" HNAME = '".$CHname."'";
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	SQL_CHK_RGM6010_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	if ($intRet == 0){
	//新規追加する
	
	}else{
	//ハンドル名がすでにある

		if ($intRet > 1){
		//２件以上の場合、変更できなくします。

			$InputErrMsg1 = "申し訳ございませんが、そのハンドル名（ニックネーム）はお使いになれません。";
			//$InputErrMsg2 = "重複の登録はできません。";
			$InputErrMsg2 = "他のハンドル名（ニックネーム）でお願い致します。";
			DSP_INPUTERRMSG();
		}else{
			//１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			//変更できなくします。
			while($ref = mysql_fetch_array($sth)) {
		        	$SMembID = $ref['MEMBID'];
				if ($SMembID == $MembID ) {

				}else{

					$InputErrMsg1 = "申し訳ございませんが、そのハンドル名（ニックネーム）はお使いになれません。";
					//$InputErrMsg2 = "重複の登録はできません。";
					$InputErrMsg2 = "他のハンドル名（ニックネーム）でお願い致します。";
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






	$htmlbody .= " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#9966FF\">\n";
	$htmlbody .= "  <tr>\n";
	$htmlbody .= "    <td>\n";
	$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td> \n";


	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_membtrkupdok\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

//メンバー基本情報

	//$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	//$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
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


	$htmlbody .= "登録の確認画面です。<br>\n";
	$htmlbody .= "この情報でよろしければ「これで 登録確定 します」ボタンをおしてねっ<br>\n";


	$htmlbody .= "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";



	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ハンドル名：</font></strong></td>\n";
	$htmlbody .= "        <td>$THname \n";
	$htmlbody .= "                                <font color=\"#999999\">&nbsp;</font><br>\n";
	$htmlbody .= "</td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "\n";
	$htmlbody .= "      <tr>\n";
	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong></td>\n";
	$htmlbody .= "        <td>$TEmail \n";
	$htmlbody .= "                                <font color=\"#999999\">&nbsp;</font><br>\n";
	$htmlbody .= "</td>\n";
	$htmlbody .= "      </tr>\n";
	$htmlbody .= "\n";
//	$htmlbody .= "      <tr>\n";
//	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">パスワード：</font></strong></td>\n";
//	$htmlbody .= "        <td>$TPass \n";
//	$htmlbody .= "                                <font color=\"#999999\">&nbsp;</font><br>\n";
//	$htmlbody .= "</td>\n";
//	$htmlbody .= "      </tr>\n";





//	$htmlbody .= "      <tr>\n";
//	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名</font></strong></td>\n";
//	$htmlbody .= "        <td>\n";
//
//	$htmlbody .= "          $TCmpname<br>\n";
//
//	$htmlbody .= "          </td>\n";
//	$htmlbody .= "      </tr>\n";
//
//	$htmlbody .= "      <tr>\n";
//	$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">会社名フリガナ</font></strong></td>\n";
//	$htmlbody .= "        <td>\n";
//
//	$htmlbody .= "          $TCmpnamef<br>\n";
//
//	$htmlbody .= "          </td>\n";
//	$htmlbody .= "      </tr>\n";
//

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





	$htmlbody .= "      <br>        <center>\n";
	$htmlbody .= "          <font size=\"2\">\n";
	$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"これで 登録確定 します\" \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "                                <input type=\"button\" name=\"reset\" value=\"戻る\"   onClick=history.go(-1)\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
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
//	$htmlbody .= "      <font size=\"2\">※上記ボタンを押したあと、確認画面が表\示されます。確認画面で必ず、これで情報の変更を確定をする「これで 情報の変更確定 します」のボタンをお手数ですが押してください。情報の変更確定がないと情報の変更されたとみなされません。</font><br>\n";
//	$htmlbody .= "ご登録いただいたお客様専用の<a href=\"login.htm\">ユーザールーム</a>を設けております。<br>\n";
//	$htmlbody .= "        ユーザールームへログインする際、お客様の設定されましたパスワードで利用できる（ログインできる）ようになっておりますので、パスワードの設定も、上記でお願いいたします。<br>\n";
//	$htmlbody .= "        <br>            <br>\n";
//	$htmlbody .= "            <font color=\"#666666\">バーチャルコネクションのサービスでは、上記の内容を開示することはありません。<br>\n";
//	$htmlbody .= "            各種サービスにおけるによる不正防止。また、バーチャルコネクションでのご活用のサービスによっては、あなたの情報が参考になる場合がありますが、他のユーザーに開示されることはありませんのでご安心下さい。効果的なサービスを目的としているため、上記の情報等にご協力ください。<br>\n";
//	$htmlbody .= "            職業、性別、生年月日などは、ＶＣＯＮサービスの拡充でもっとも相応しいとされるコンテンツを提供させて頂くための統計となるものであり、他への公開は一切ありません。また個人を特定するために使用するものではありませんので、ご安心ください。<br> \n";
//	$htmlbody .= "            </font>\n";




	$htmlbody .= "            </FORM>\n";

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
