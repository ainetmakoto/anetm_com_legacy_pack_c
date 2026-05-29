<?php
//sc=dsp_newregkaku
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");

$Hname=$Updhname;
$Email=$Updemail;
$Pass=$Updpass;


	$Hname=COV_TRIMSTR($Hname);

	$Email=COV_TRIMSTR($Email);

	$Pass=COV_TRIMSTR($Pass);

	if(strlen($Hname) == 0){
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

////パスワードがアルファベットと数字だけであるかをチェックします
//	if ($Pass =~ /[^a-zA-Z0-9]/)  {
//		$InputErrMsg1 = "あなたのパスワードを正しく入力してください。（半角英数字にしてねっ）";
//		DSP_INPUTERRMSG();
//	}

	$YKOKUMGZChk=$YKOKUMGZ;
	if ($YKOKUMGZChk == 'on' || $YKOKUMGZChk == 1){
		$YKOKUMGZChk=1;
		$YKOKUMGZChknam='checked';
		$YKOKUMGZChknammgz="抽選番号予\告マガジン「【予\告】七福神のメールでビンゴ！」を購読する（無料）";
	}else{
		$YKOKUMGZChk=0;
		$YKOKUMGZChknam='';
		$YKOKUMGZChknammgz='';
	}


	$CHname=COV_SINGQSTR($Hname);
	$CEmail=COV_SINGQSTR($Email);
	$CPass=COV_SINGQSTR($Pass);

	$THname=COV_TAGSTR($Hname);
	$TEmail=COV_TAGSTR($Email);
	$TPass=COV_TAGSTR($Pass);


	//ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$CEmail;
	SQL_CHK_ANM6000_EMAIL($PiobjRDB_Database);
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

			//print "	<INPUT TYPE=hidden NAME=RET1 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}



	//ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$CEmail;
	SQL_CHK_ANM6010_EMAIL($PiobjRDB_Database);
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





$htmldatas = '';



	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_newmembtrkok\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##メンバー基本情報

#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
#	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";

	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"age\" value=\"$age\" >\n";
	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"adspd\" value=\"$adspd\" >\n";

	$htmlbody .= "	<INPUT TYPE=\"hidden\" NAME=\"YKOKUMGZ\" value=\"$YKOKUMGZChk\" >\n";



#	$htmlbody .= "		<img src=$PCIMAGFILE/tittle.gif  border=0>\n";
	$htmlbody .= "              <p align=\"center\">\n";
	$htmlbody .= "\n";
	$htmlbody .= "登録の確認画面です。<br>\n";
	$htmlbody .= "この情報でよろしければ「これで 登録確定 します」ボタンをおしてねっ<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "\n";
	$htmlbody .= "　</p>\n";


//	$htmlbody .= "              <table width=\"500\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";
//	$htmlbody .= "                <tr valign=\"top\"> \n";
//	$htmlbody .= "                  <td> \n";
	$htmlbody .= "                    <p align=\"center\"><br>\n";
	$htmlbody .= "                      <font size=\"1\">(セキュリティで守られておりますのでご安心下さい・・・）</font> \n";
	$htmlbody .= "                    </p>\n";


//	$htmlbody .= "                    <blockquote> \n";
//	$htmlbody .= "                      <table width=\"440\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	$htmlbody .= "                      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	$htmlbody .= "                        <tr> \n";
	$htmlbody .= "                          <td colspan=\"2\"> \n";
	$htmlbody .= "                            <p>\n";
	$htmlbody .= "                              <br>\n";
	$htmlbody .= "                              <font size=\"2\"><b>あなたのハンドル名は？：</b></font>  \n";
	$htmlbody .= "                              $THname \n";
	$htmlbody .= "                              <br>\n";
	$htmlbody .= "                              <font size=\"2\"><b>あなたのe-mailは？：</b></font> \n";
	$htmlbody .= "                              $TEmail \n";
	$htmlbody .= "                              <br>\n";
	#$htmlbody .= "                              <font size=\"2\"><b>あなたのパスワードは？：</b></font>  \n";
	#$htmlbody .= "                              $TPass \n";
	#$htmlbody .= "                              <br>\n";
	#$htmlbody .= "                              (ログイン時に使用します。半角英数字のみ。最大８文字まで。）<br>\n";

	$htmlbody .= "                              <font size=\"2\"><b></b></font> \n";
	$htmlbody .= "                              $YKOKUMGZChknammgz \n";
	$htmlbody .= "                              <br>\n";
	$htmlbody .= "                              <br>\n";
#規約の挿入
#	$htmlbody .= "<SCRIPT language=JavaScript>\n";
#	$htmlbody .= "<!--\n";
#	$htmlbody .= "function doKiyakuOk()\n";
#	$htmlbody .= "{\n";
#	$htmlbody .= "	document.Form.ok1.value = 'これで 登録確定 します';\n";
#	$htmlbody .= "}\n";
#	$htmlbody .= "function doKiyakuCancel()\n";
#	$htmlbody .= "{\n";
#	$htmlbody .= "	document.Form.ok1.value = 'キャンセル';\n";
#	$htmlbody .= "}\n";
#	$htmlbody .= "//-->\n";
#	$htmlbody .= "</SCRIPT>\n";
#
#	$htmlbody .= "                      <p align=\"center\"><font size=\"2\">(以下の規約をお読みください）</font></p>\n";
#	$htmlbody .= "                      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
#	$htmlbody .= "                        <tr> \n";
#	$htmlbody .= "                        <td> \n";
#
#	#$htmlbody .= "                         <textarea name=\"SETUMEI\" cols=\"100\" rows=\"10\">\n";
#	$htmlbody .= "                         <textarea name=\"SETUMEI\" cols=\"50\" rows=\"10\">\n";
#
#	$Template = "kiyakutext.htm";
#	open (FH,"<$Template");
#	#$htmlbody .= "Content-type: text/html\n\n";
#	while (<FH>){
#		print;
#	}
#
#	#$htmlbody .= "                           \n";
#	$htmlbody .= "                         </textarea>\n";
#
#	$htmlbody .= "                        </td> \n";
#	$htmlbody .= "                        </tr>\n";
#	$htmlbody .= "                      </table>\n";
#
#	$htmlbody .= "                      <p align=\"center\">\n";
#	$htmlbody .= "		 <input type=\"radio\" name=\"KIYAKUOK\" value=\"SURU\" onClick=doKiyakuOk() checked> 同意する\n";
#	$htmlbody .= "		 <input type=\"radio\" name=\"KIYAKUOK\" value=\"SINAI\" onClick=doKiyakuCancel() > 同意しない\n";
#	$htmlbody .= "                      </p>\n";



	#$htmlbody .= "                      <p align=\"center\">\n";
	#$htmlbody .= "                        <br>\n";
	#$htmlbody .= "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	#$htmlbody .= "                        <br>\n";
	#$htmlbody .= "                      </p>\n";
	#$htmlbody .= "                              </font>\n";
	$htmlbody .= "                            </p>\n";
	$htmlbody .= "                            <p align=\"center\"><font size=\"2\"><br>\n";
	$htmlbody .= "                              </font> \n";
	$htmlbody .= "                              <input type=\"submit\" name=\"ok1\" value=\"これで 登録確定 します\" >\n";
	$htmlbody .= "                              <input type=\"button\" name=\"reset\" value=\"やり直し　戻る\"  onClick=history.go(-1)>\n";
	$htmlbody .= "                              <br>\n";
	$htmlbody .= "                            </p>\n";
	$htmlbody .= "                          </td>\n";
	$htmlbody .= "                        </tr>\n";
	$htmlbody .= "                      </table>\n";
//	$htmlbody .= "                    </blockquote>\n";

//	$htmlbody .= "                  </td>\n";
//	$htmlbody .= "                </tr>\n";
//	$htmlbody .= "              </table>\n";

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
