<?php
//sc=dsp_bingoroom
//ビンゴ設定画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3000.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3030.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3040.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3100.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3110.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3120.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3200.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3210.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3220.php");

//ツクル君
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3430.php");

$htmldatas = '';

require_once("./phdsp/chk_secure.php");



#$GpMax=500000;
$GpMax=1000000;
	if($Regkbn == $PCREGKBNID_01){
		#$GpMax=5000;
		$GpMax=100000;
	}


	#if ( $Gp >  100000 * 5){
	#	$Gp = 100000 * 5;
	#}
	if ( $Gp >  $GpMax){
		$GpSeigen = $GpMax;
	}else{
		$GpSeigen=$Gp;
	}

//	$htmlbody .= "Content-type: text/html\n\n";

##ヘッダ２を表示
//	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
//	DSP_HEADF();


//	$PistrTRIMSTR = $Hname;
//	COV_TRIMSTR();
//	$Hname=$PistrTRIMSTR;
	$Hname=COV_TRIMSTR($Hname);


//	$PistrTAGSTR = $Hname;
//	COV_TAGSTR();
//	$THname=$PistrTAGSTR;
	$THname=COV_TAGSTR($Hname);


	$htmlbody .= "<font size=\"3\" color=#FF6600><b>●さあ、今回のレースに参加してみよう！</b></font><br>\n";


	#現在行われているレースのＩＤを取得します。
	SQL_CHK_ANM3010_KEIBALACEIDDESC1($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない
		$htmlbody .= "<font size=\"3\"><b>レースは、行われていません。しばらくお待ちください。</b></font><br>\n";

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		$ref = mysql_fetch_array($sth);
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref['KEIBALACEID'];

	       	$WezID = $ref['WEZID'];
	       	$BabID = $ref['BABID'];
	       	$KyoriID = $ref['KYORIID'];


		#天気名取得します。
		$PistrWEZID = $WezID;
		SQL_CHK_ANM3100_WEZID($PiobjRDB_Database);
		if ($intRet == 0){
       			$Weznam = '大荒れ';
		}else{

			$ref = mysql_fetch_array($sth);
       			$WezID = $ref['WEZID'];
       			$Weznam = $ref['WEZNAM'];
		}

		#馬場名取得します。
		$PistrBABID = $BabID;
		SQL_CHK_ANM3110_BABID($PiobjRDB_Database);
		if ($intRet == 0){
       			$Babnam = 'アスファルト';

		}else{

			$ref = mysql_fetch_array($sth);
       			$BabID = $ref['BABID'];
       			$Babnam = $ref['BABNAM'];
		}

		#距離名取得します。
		$PistrKYORIID = $KyoriID;
		SQL_CHK_ANM3120_KYORIID($PiobjRDB_Database);
		if ($intRet == 0){

       			$Kyorinam = '1m';
		}else{
			$ref = mysql_fetch_array($sth);
       			$KyoriID = $ref['KYORIID'];
       			$Kyorinam = $ref['KYORINAM'];
		}

		$Keibanam = "第 $KeibalaceID 回レース。 ";
		$Keibanambr = "第 $KeibalaceID 回<br>レース。 ";

		$htmlbody .= "      <center>\n";

		//$htmlbody .= "<table width=500 border=1  bgcolor=#FFFFFF bordercolor=#9966FF>\n";
		$htmlbody .= "<table width=320 border=1  bgcolor=#FFFFFF bordercolor=#9966FF>\n";
		$htmlbody .= "<tr>\n";
//		$htmlbody .= " <td bgcolor=#9966FF width=200 >\n";
		$htmlbody .= " <td bgcolor=#9966FF width=128 >\n";
		$htmlbody .= "  <font color=#FFFFFF>レース</font>\n";
		$htmlbody .= " </td>\n";
//		$htmlbody .= " <td bgcolor=#9966FF width=100 >\n";
		$htmlbody .= " <td bgcolor=#9966FF width=64 >\n";
		$htmlbody .= "  <font color=#FFFFFF>お天気</font>\n";
		$htmlbody .= " </td>\n";
//		$htmlbody .= " <td bgcolor=#9966FF width=100 >\n";
		$htmlbody .= " <td bgcolor=#9966FF width=64 >\n";
		$htmlbody .= "  <font color=#FFFFFF>馬場</font>\n";
		$htmlbody .= " </td>\n";
//		$htmlbody .= " <td bgcolor=#9966FF width=100 >\n";
		$htmlbody .= " <td bgcolor=#9966FF width=64 >\n";
		$htmlbody .= "  <font color=#FFFFFF>全長</font>\n";
		$htmlbody .= " </td>\n";
		$htmlbody .= "</tr>\n";
		$htmlbody .= "<tr>\n";
		$htmlbody .= " <td   >\n";
		$htmlbody .= "  <font size=\"3\" color=#9966FF><b> $Keibanambr </b></font>\n";
		$htmlbody .= " </td>\n";
		$htmlbody .= " <td   >\n";
		$htmlbody .= "  $Weznam \n";
		$htmlbody .= " </td>\n";
		$htmlbody .= " <td   >\n";
		$htmlbody .= "  $Babnam \n";
		$htmlbody .= " </td>\n";
		$htmlbody .= " <td   >\n";
		$htmlbody .= "  $Kyorinam \n";
		$htmlbody .= " </td>\n";
		$htmlbody .= "</tr>\n";
		$htmlbody .= "</table>\n";


		$htmlbody .= "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<font color=#0000FF> $GpSeigen ＧＰまで </font> かけることが出来ます。</b></font><br>\n";
		#$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>かけた合計が $GpSeigen ＧＰを超えなければ、ひとつの獣での制限はありません。</b></font><br>\n";

		$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>かけた合計のＧＰが $GpSeigen ＧＰを超えないようにしてください。</b></font><br>\n";

		$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form2>\n";
		$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
		$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"dsp_gyankeiba\">\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$KeibalaceID\"  NAME=\"KEIBALACEID\" >\n";
		$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
		$htmlbody .= "       <table border=1  bgcolor=#FFFFFF bordercolor=#9966FF width=\"100%\" >\n";
		$htmlbody .= "        <tr> \n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣名称</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>実績勝ち数</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"40%\"  rowspan=\"3\"> \n";
		$htmlbody .= "  <font color=#FFFFFF>あなたの<br>かける<br>ＧＰは？</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "        </tr> \n";
		$htmlbody .= "        <tr> \n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣タイプ</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣体調</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "        </tr> \n";
		$htmlbody .= "        <tr> \n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣脚力</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9966FF width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣オッズ</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "        </tr> \n";
//		$htmlbody .= "        <tr> \n";
//		$htmlbody .= "          <td  bgcolor=#9966FF width=\"32%\"  rowspan=\"3\"> \n";
//		$htmlbody .= "  <font color=#FFFFFF>あなたの<br>かける<br>ＧＰは？</font>\n";
//		$htmlbody .= "          </td>\n";
//		$htmlbody .= "        </tr>\n";


		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_ANM3030_KEIBALACEIDALLORDERKEIBALACEID($PiobjRDB_Database);
		$sthm = $sth;
		$r=0;
		while($ref = mysql_fetch_array($sthm)) {

			$r++;

		       	$UmaID = $ref['UMAID'];
		       	$UmatypeID = $ref['UMATYPEID'];
		       	$UmalvID = $ref['UMALVID'];
		       	$UmaconID = $ref['UMACONID'];
		       	$Umakitaisu = $ref['UMAKITAISU'];
		       	$Umakitaioz = $ref['UMAKITAIOZ'];
		       	$Umakitaigp = $ref['UMAKITAIGP'];
		       	$Umasou = $ref['UMASOU'];
		       	$Umawin = $ref['UMAWIN'];
		       	$Umajyuni = $ref['UMAJYUNI'];

			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_ANM3000_UMAID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmaID = $ref['UMAID'];
	       			$Umanam = $ref['UMANAM'];
			}


			#出走場をタイプ名取得します。
			$PistrUMATYPEID = $UmatypeID;
			SQL_CHK_ANM3200_UMATYPEID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umatypenam = 'くせもの';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmatypeID = $ref['UMATYPEID'];
	       			$Umatypenam = $ref['UMATYPENAM'];
			}

			#出走場を脚力レベル名取得します。
			$PistrUMALVID = $UmalvID;
			SQL_CHK_ANM3210_UMALVID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umalvnam = '0';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmalvID = $ref['UMALVID'];
	       			$Umalvnam = $ref['UMALVNAM'];
			}

			#出走場を体調名取得します。
			$PistrUMACONID = $UmaconID;
			SQL_CHK_ANM3220_UMACONID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umaconnam = '絶不調';
			}else{

				$ref = mysql_fetch_array($sth);
	       			$UmaconID = $ref['UMACONID'];
	       			$Umaconnam = $ref['UMACONNAM'];
			}

			#自分がかけているＧＰを取得
			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			$PistrMEMBID = $MembID;
			SQL_CHK_ANM3040_KEIBALACEIDMEMBIDUMAID($PiobjRDB_Database);
			if ($intRet == 0){
	       			$Umakitaigp = 0;
			}else{
				$ref = mysql_fetch_array($sth);
	       			$Umakitaigp = $ref['UMAKITAIGP'];
			}

			$htmlbody .= "        <tr> \n";
			$htmlbody .= "          <td  > \n";
			$htmlbody .= "  $Umanam \n";
			$htmlbody .= "          </td>\n";
			$htmlbody .= "          <td  align=right > \n";
			$htmlbody .= "  $Umawin 勝\n";
			$htmlbody .= "          </td>\n";

			$UMAGP = 'UMAGP'.$r;

			$htmlbody .= "          <td   rowspan=\"3\" > \n";
			$htmlbody .= "  <input type=text name=$UMAGP size=8  value=\"$Umakitaigp\"\n";
			$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
			$htmlbody .= " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#$htmlbody .= " onMouseOver=\"this.focus()\" \n";
			$htmlbody .= "  > \n";
			$htmlbody .= "<br> ＧＰ かける。<br> \n";


			$ChkSel0='';
			$ChkSel1='';
			$ChkSel10='';
			$ChkSel100='';
			$ChkSel1000='';
			$ChkSel5000='';
			$ChkSel10000='';
			$ChkSel100000='';
			$ChkSel200000='';
			$ChkSel300000='';
			$ChkSel400000='';
			$ChkSel500000='';
			$ChkSel1000000='';

			if ($Umakitaigp <=0  ){
				$ChkSel0='selected';
			}else if ($Umakitaigp <=1 ){
				$ChkSel1='selected';
			}else if ($Umakitaigp <=10 ){
				$ChkSel10='selected';
			}else if ($Umakitaigp <=100 ){
				$ChkSel100='selected';
			}else if ($Umakitaigp <=1000 ){
				$ChkSel1000='selected';
			}else if ($Umakitaigp <=5000 ){
				$ChkSel5000='selected';
			}else if ($Umakitaigp <=10000 ){
				$ChkSel10000='selected';
			}else if ($Umakitaigp <=100000 ){
				$ChkSel100000='selected';
			}else if ($Umakitaigp <=200000 ){
				$ChkSel200000='selected';
			}else if ($Umakitaigp <=300000 ){
				$ChkSel300000='selected';
			}else if ($Umakitaigp <=400000 ){
				$ChkSel400000='selected';
			}else if ($Umakitaigp <=500000 ){
				$ChkSel500000='selected';
			}else if ($Umakitaigp <=10000000 ){
				$ChkSel10000000='selected';
			}else{
				$ChkSel0='selected';
			}

			$UMAGPSEL=$UMAGP."sel";
			$UMAGPSELCH=$UMAGP."selch";
			$htmlbody .= "<select name=\"$UMAGPSEL\" onChange=$UMAGPSELCH(this.value);\n";
			$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#000000;border:1 solid #FF9900;\"\n";
			$htmlbody .= " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			$htmlbody .= "  >\n";

			$htmlbody .= "<option value=0 $ChkSel0>0</option>\n";
			$htmlbody .= "<option value=1 $ChkSel1>1</option>\n";
			$htmlbody .= "<option value=10 $ChkSel10>10</option>\n";
			$htmlbody .= "<option value=100 $ChkSel100>100</option>\n";
			$htmlbody .= "<option value=1000 $ChkSel1000>1000</option>\n";
			$htmlbody .= "<option value=5000 $ChkSel5000>5000</option>\n";
			$htmlbody .= "<option value=10000 $ChkSel10000>10000</option>\n";
			$htmlbody .= "<option value=100000 $ChkSel100000>100000</option>\n";
			$htmlbody .= "<option value=200000 $ChkSel200000>200000</option>\n";
			$htmlbody .= "<option value=300000 $ChkSel300000>300000</option>\n";
			$htmlbody .= "<option value=400000 $ChkSel400000>400000</option>\n";
			$htmlbody .= "<option value=500000 $ChkSel500000>500000</option>\n";
			$htmlbody .= "<option value=1000000 $ChkSel1000000>1000000</option>\n";
			$htmlbody .= "</select>\n";


			$htmlbody .= "<SCRIPT language=JavaScript>\n";
			$htmlbody .= "<!--\n";
			$htmlbody .= "function $UMAGPSELCH(objdata)\n";
			$htmlbody .= "{\n";
			$htmlbody .= "	 if (objdata==\"\"){\n";
			$htmlbody .= "  }else{\n";
			$htmlbody .= "	 	document.Form2.$UMAGP.value = objdata;\n";
			$htmlbody .= "  }\n";
			$htmlbody .= "}\n";
			$htmlbody .= "//-->\n";
			$htmlbody .= "</SCRIPT>\n";


			$UMAID = 'UMAID'.$r;

			$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$UmaID\"  NAME=\"$UMAID\" >\n";

			$htmlbody .= "          </td>\n";

			$htmlbody .= "        </tr> \n";
			$htmlbody .= "        <tr> \n";
			$htmlbody .= "          <td   > \n";
			$htmlbody .= "  $Umatypenam \n";
			$htmlbody .= "          </td>\n";
			$htmlbody .= "          <td   > \n";
			$htmlbody .= "  $Umaconnam \n";
			$htmlbody .= "          </td>\n";
			$htmlbody .= "        </tr> \n";
			$htmlbody .= "        <tr> \n";
			$htmlbody .= "          <td   > \n";
			$htmlbody .= "  $Umalvnam \n";
			$htmlbody .= "          </td>\n";
			$htmlbody .= "          <td  align=right  > \n";
			$htmlbody .= "  × $Umakitaioz 倍<br>（現在）\n";
			$htmlbody .= "          </td>\n";







		}

		$htmlbody .= "        </tr>\n";
		$htmlbody .= "      </table>\n";

		$htmlbody .= "      </center>\n";

		$htmlbody .= "      <br>\n";
		$htmlbody .= "      <center>\n";
		$htmlbody .= "                              <input type=\"submit\" name=\"Submitm\" value=\"これで参加する\" \n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		$htmlbody .= ">\n";
		$htmlbody .= "                              <input type=\"reset\" name=\"reset\" value=\"やり直し\" \n";
		$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		$htmlbody .= ">\n";
		#$htmlbody .= "<br><font size=\"3\" color=#0000FF><b>アップグレード中です。しばらくお待ちください。</b></font><br><br>\n";
		$htmlbody .= "      </center>\n";


		$htmlbody .= "</FORM>\n";

	}

	#$htmlbody .= "          </td>\n";
	#$htmlbody .= "        </tr>\n";
	#$htmlbody .= "       </table>\n";



#	$htmlbody .= "          </td>\n";
#	$htmlbody .= "        </tr>\n";
#	$htmlbody .= "       </table>\n";


#	$htmlbody .= "</center>\n";

	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

#	$htmlbody .= "<center>\n";
#	$htmlbody .= "                        このページは、このまま閉じてください。\n";
##	$htmlbody .= "<br>\n";
##	#$htmlbody .= " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
#	$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
#	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
#	$htmlbody .= ">\n";
#	$htmlbody .= "</center>\n";
	$htmlbody .= "	</FORM>\n";
	$htmlbody .= "<br>\n";

	$htmlbody .= "<font size=\"2\"><b>１位をあてるゲームです。見事、当たれば、「あなたのかけたＧＰ × 獣オッズ」ＧＰを獲得できます。</b></font><br>\n";
	$htmlbody .= "<font size=\"2\"><b>一度に、複数の獣に、ＧＰをかけることが出来ます。</b></font><br>\n";
	$htmlbody .= "<font size=\"2\"><b>獣オッズは、変動しますのでご了承ください。（最低　×２）</b></font><br>\n";
	$htmlbody .= "<font size=\"2\"><b>かけたＧＰは、レース締切まで変更することも出来ます。</b></font><br>\n";
	$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、0 ＧＰで再度登録してください。</b></font><br>\n";
	#$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>１獣 あたり、 100000 ＧＰまでが上限です。</b></font><br>\n";


/*
	$htmlbody .= "<font size=\"3\" color=#FF6600><b>●過去５回分のレース結果を表\示しています</b></font><br>\n";
//	$htmlbody .= "結果ハイライト(IE 4.0以上)<br>\n";
	$htmlbody .= "結果ハイライト<br>\n";

	#現在行われているレースのＩＤを取得します。
	SQL_CHK_ANM3010_KEIBALACEIDALLORDERKEIBALACEID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		$sthm = $sth;
		$r=0;
		$ref = mysql_fetch_array($sthm);
		while($ref = mysql_fetch_array($sthm)) {

			$r++;

			if ($r > 5){
				break;
			}

			#最大シーケンス番号を取得します。
		       	$KeibalaceID = $ref['KEIBALACEID'];
		       	$Keibanam = $ref['KEIBANAM'];

			//$PistrNUMTOANGO=$KeibalaceID;
			//COV_NUMTOANGO();
			//$AOderID=$PistrNUMTOANGO;
			$AOderID=COV_NUMTOANGO($KeibalaceID);

			$htmlbody .= "<a href=\"$PCPHPNAME_00?yID=$sec$mon&o=$AOderID&SC=GN&x=$sec\"  target=\"_blank\"><font size=2>\n";
			$htmlbody .= "$Keibanam <br>\n";
			$htmlbody .= "</font></a>\n";

		}
	}
*/

##フッタ２を表示
//	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
//	DSP_FUTTAF();




/////////////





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
