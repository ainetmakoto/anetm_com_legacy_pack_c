<?php
//sc=dsp_membtrkupd
//メールマガジン変更画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6017.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6910.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6914.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6915.php");


$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";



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

	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$Hname=COV_TRIMSTR($Hname);


	$THname=COV_TAGSTR($Hname);


	//$htmlbody .= "<center><img border=0 src=$PCIMAGFILE/mgz.gif><br></center> \n";
        //$htmlbody .= "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	//$htmlbody .= "<br>\n";
	//$htmlbody .= "\n";

	//$htmlbody .= "<center>\n";
	//$htmlbody .= "<a href=\"$PCCGINAME_00?SC=DSP_WEBSELKEN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=3>ツクル君のカルトクイズを 検索する</font></a>\n";
	//$htmlbody .= "</center>\n";

	$htmlbody .= "<center>\n";
	$htmlbody .= "<table><tr><td>\n";

	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	//$htmlbody .= "マガジンは、週刊です。（毎週火曜配信）<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "購読する・しないは、ユーザー様の意志にお任せしています。<br>\n";
	$htmlbody .= "購読する場合は、購読にチェックをいれます。<br>\n";
	$htmlbody .= "購読をしない、または解除する場合は、購読のチェックをはずします。<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	$htmlbody .= "  <tr> \n";
	$htmlbody .= "    <td> <br>\n";


	$htmlbody .= "      <blockquote> \n";
	$htmlbody .= "        <p><font size=\"3\"><b>◆メールマガジン購読の登録・解除ページ◆<br>\n";
	$htmlbody .= "          </b></font></p>\n";
	//$htmlbody .= "        <hr>\n";






//登録しているメールマガジンすべてを表示します。
//	SQL_CHK_RGM6910_ALL($PiobjRDB_Database);
$PistrKENSAK="";
$PistrGROUPBY="";
$PistrORDERBY=" NKYYMD ,NKYTIM ";
$PistrLIMIT="";
	SQL_CHK_RGM6910_ALLKENSAK($PiobjRDB_Database);
$PistrKENSAK="";
$PistrGROUPBY="";
$PistrORDERBY="";
$PistrLIMIT="";
	$sthu = $sth;
	if ($intRet == 0){
	//ユーザー該当なし


		$htmlbody .= "            <p>購読できるメールマガジンはありません。</p>\n";


	}else{


		while($ref = mysql_fetch_array($sthu)) {


			$r++;

	        	$MgzID = $ref['MGZID'];
	        	$Email = $ref['EMAIL'];
	        	$Melmagnam = $ref['MELMAGNAM'];
	        	$Bigmsg = $ref['BIGMSG'];
	        	$Simei = $ref['SIMEI'];
	        	$Url = $ref['URL'];
		       	$Hksyuki = $ref['HKSYUKI'];
		       	$Hkmon = $ref['HKMON'];
		       	$Hktue = $ref['HKTUE'];
		       	$Hkweb = $ref['HKWEB'];
		       	$Hkthu = $ref['HKTHU'];
		       	$Hkfri = $ref['HKFRI'];
		       	$Hksat = $ref['HKSAT'];
		       	$Hksun = $ref['HKSUN'];
		       	$Nkyymd = $ref['NKYYMD'];
		       	$Nkytim = $ref['NKYTIM'];

			if ($PCMGZID_01 == $MgzID){
			//会報誌は必須です。


				$MgzIDChk="";
				//ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6017_MEMBIDMGZID($PiobjRDB_Database);
				if ($intRet == 0){
				//ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}


				$Ukchk = 'UK'.$r;
				$htmlbody .= "        <input type=hidden name=$Ukchk  value=\"$MgzIDChk\" >\n";
				$Uklst = 'UL'.$r;
				$htmlbody .= "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}else if ($PCMGZID_03 == $MgzID){
			//


				$MgzIDChk="";
				//ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6017_MEMBIDMGZID($PiobjRDB_Database);
				if ($intRet == 0){
				//ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}

				$Ukchk = 'UK'.$r;
				$htmlbody .= "        <input type=hidden name=$Ukchk value=\"$MgzIDChk\"  >\n";
				$Uklst = 'UL'.$r;
				$htmlbody .= "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}else if ($PCMGZID_04 == $MgzID){
			//会報誌は必須です。(i)


				$MgzIDChk="";
				//ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6017_MEMBIDMGZID($PiobjRDB_Database);
				if ($intRet == 0){
				//ユーザー該当なし
				
				}else{
					$MgzIDChk='on';
				}

				$Ukchk = 'UK'.$r;
				$htmlbody .= "        <input type=hidden name=$Ukchk value=\"$MgzIDChk\"  >\n";
				$Uklst = 'UL'.$r;
				$htmlbody .= "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

			}else{






				//イメージの取得

				$Vmail = '';

				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6914_MGZID($PiobjRDB_Database);
				$Kair=0;
				while($ref = mysql_fetch_array($sth)) {

					$Kair++;
					if ($Kair == 1){
					}else{
						$Vmail .= "\n";
					}

				       	$Mgzimg = $ref['MGZIMG'];
					$Vmail .= "$Mgzimg";

				}

				$Mgzimg=$Vmail;



				//説明の取得

				$Vmail = '';

				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6915_MGZID($PiobjRDB_Database);
				$Kair=0;
				while($ref = mysql_fetch_array($sth)) {

					$Kair++;
					if ($Kair == 1){
					}else{
						$Vmail .= "\n";
					}

				       	$Mgzset = $ref['MGZSET'];
					$Vmail .= "$Mgzset";

				}

				$Mgzset=$Vmail;







				$Melmagnam=COV_TRIMSTR($Melmagnam);

				$Bigmsg=COV_TRIMSTR($Bigmsg);

				$Email=COV_TRIMSTR($Email);

				$Url=COV_TRIMSTR($Url);

				$Mgzimg=COV_TRIMSTR($Mgzimg);

				$Mgzset=COV_TRIMSTR($Mgzset);

				$Hksyuki=COV_TRIMSTR($Hksyuki);



				$MSyuki='';
				if ($Hkmon == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '月曜日';
					}else{
						$MSyuki = $MSyuki.',月曜日';
					}
					$CHkmon=1;
				}else{
					$CHkmon=0;
				}
				if ($Hktue == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '火曜日';
					}else{
						$MSyuki = $MSyuki.',火曜日';
					}
					$CHktue=1;
				}else{
					$CHktue=0;
				}
				if ($Hkweb == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '水曜日';
					}else{
						$MSyuki = $MSyuki.',水曜日';
					}
					$CHkweb=1;
				}else{
					$CHkweb=0;
				}
				if ($Hkthu == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '木曜日';
					}else{
						$MSyuki = $MSyuki.',木曜日';
					}
					$CHkthu=1;
				}else{
					$CHkthu=0;
				}
				if ($Hkfri == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '金曜日';
					}else{
						$MSyuki = $MSyuki.',金曜日';
					}
					$CHkfri=1;
				}else{
					$CHkfri=0;
				}
				if ($Hksat == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '土曜日';
					}else{
						$MSyuki = $MSyuki.',土曜日';
					}
					$CHksat=1;
				}else{
					$CHksat=0;
				}
				if ($Hksun == '1' ) {
					if (strlen($MSyuki) == 0){
						$MSyuki = '日曜日';
					}else{
						$MSyuki = $MSyuki.',日曜日';
					}
					$CHksun=1;
				}else{
					$CHksun=0;
				}



				$TMelmagnam=COV_TAGSTR($Melmagnam);

				$TBigmsg=COV_TAGSTR($Bigmsg);

				$TEmail=COV_TAGSTR($Email);

				$TUrl=COV_TAGSTR($Url);

				$TMgzimg=COV_TAGSTR($Mgzimg);

				$TMgzset=COV_TAGSTR($Mgzset);

				$THksyuki=COV_TAGSTR($Hksyuki);


				$MgzIDChk="";
				//ユーザーがこのマガジンを購読しているかをチェックします。
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_CHK_RGM6017_MEMBIDMGZID($PiobjRDB_Database);
				if ($intRet == 0){
				//ユーザー該当なし
				
				}else{
					$MgzIDChk='checked';
				}

				$htmlbody .= "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
				$htmlbody .= "        <tr bgcolor=\"#FF66CC\"> \n";
				$htmlbody .= "          <td colspan=\"2\"> \n";
				$htmlbody .= "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
				$htmlbody .= "          </td>\n";
				$htmlbody .= "        </tr>\n";
				$htmlbody .= "        <tr> \n";
				$htmlbody .= "          <td height=\"198\" width=\"34%\"> \n";
				$htmlbody .= "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




				//イメージファイルを改行で分解取得する
				$Kseq=0;
				$Spoint=0;

				$Mgzimg=COV_DQKSTR($Mgzimg);

				$TLength=strlen($Mgzimg);

				$EFlg=0;

				while(1) {
					$Kseq++;
					$SStr=substr($Mgzimg,$Spoint,1);
					$SStr2=substr($Mgzimg,$Spoint,16);
					$SLength=strlen($SStr);

					if ($Spoint >= $TLength  ){
						break;
					}
					$Spoint=$Spoint+$SLength;


					if ($SStr2 == "<MAKORIN_KAIGYO>"){


						//$PistrTAGSTR = $Mgzimgs;
						//COV_TAGSTR();
						//$TMgzimg=$PistrTAGSTR;

						$EFlg=1;


						$Mgzimgs=COV_TRIMSTR($Mgzimgs);

						if (strlen($Mgzimgs) == 0){
						//イメージなし				
						}else{
							$htmlbody .= "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

						}

						$Mgzimgs="";
						$Spoint=$Spoint+15;

					}

					if ($EFlg == 0){

						$Mgzimgs=$Mgzimgs.$SStr;
					}
					$EFlg=0;	
				
				}	


				$htmlbody .= "            </a></div>\n";
				$htmlbody .= "          </td>\n";
				$htmlbody .= "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
				$htmlbody .= "            <div align=\"center\"> \n";
				$htmlbody .= "              <p><br>\n";
				$htmlbody .= "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
				$htmlbody .= "              <p><font size=\"2\">\n";

				$htmlbody .= "$TMgzset\n";

				$htmlbody .= "               </font></p>\n";
				$htmlbody .= "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
				$htmlbody .= "                <tr> \n";
				$htmlbody .= "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
				$htmlbody .= "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
				$htmlbody .= "                </tr>\n";
				$htmlbody .= "                <tr> \n";
				$htmlbody .= "                  <td width=\"20%\"><font size=\"2\">登録</font></td>\n";
				$htmlbody .= "                  <td width=\"80%\"><font size=\"2\">　クリック　→　 \n";

				#$htmlbody .= "                    <input type=\"checkbox\" name=\"$MgzID\" value=\"$MgzIDChk\">\n";

				$Ukchk = 'UK'.$r;
				$htmlbody .= "        <input type=checkbox name=$Ukchk  $MgzIDChk >\n";
				$Uklst = 'UL'.$r;
				$htmlbody .= "	<INPUT TYPE=hidden NAME=$Uklst value=\"$MgzID\" >\n";

				$htmlbody .= "                    </font></td>\n";
				$htmlbody .= "                </tr>\n";
				$htmlbody .= "              </table>\n";
				$htmlbody .= "              <font size=\"1\">（※解除はクリックを外してください。）</font></div>\n";
				$htmlbody .= "          </td>\n";
				$htmlbody .= "        </tr>\n";
				$htmlbody .= "      </table>\n";

				$htmlbody .= "        <blockquote> \n";

				$htmlbody .= "            <p>\n";
				$htmlbody .= "              <b>E-mailアドレス</b>： \n";
				$htmlbody .= "              <a href=mailto:$Email\">$Email</a>\n";
				$htmlbody .= "              <br>\n";
				$htmlbody .= "              <b>URL</b>：\n";
				$htmlbody .= "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
				$htmlbody .= "              <br>\n";
				$htmlbody .= "            </p>\n";


				$htmlbody .= "            </blockquote> \n";

			}
			



		}


	}
	$htmlbody .= "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";

	$htmlbody .= "</td>\n";
	$htmlbody .= "</tr>\n";
	$htmlbody .= "</table>\n";

	$htmlbody .= "            <center> \n";
	$htmlbody .= "                        <input type=\"button\" name=\"Submitm\" value=\"確定\"  onClick=doIt('dsp_bingodmok','')>\n";
	$htmlbody .= "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	$htmlbody .= "            </center>\n";
	//$htmlbody .= "            <hr>\n";
	$htmlbody .= "            <p>　</p>\n";
	$htmlbody .= "<br>\n";

	$htmlbody .= "</td></tr></table>\n";
	$htmlbody .= "</center>\n";


	//$htmlbody .= "<center>\n";
	//$htmlbody .= "<br>\n";
	//$htmlbody .= " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	//$htmlbody .= "</center>\n";
	$htmlbody .= "	</FORM>\n";
	$htmlbody .= "<br>\n";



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
