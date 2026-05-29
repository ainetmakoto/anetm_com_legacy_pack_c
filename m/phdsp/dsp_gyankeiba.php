<?php
//sc=dsp_bingo
//ビンゴ設定完了画面を表示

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


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";



#	if (($Trktim >= '11:59:00' and $Trktim <= '12:00:00') or ($Trktim >= '14:59:00' and $Trktim <= '15:00:00') or ($Trktim >= '17:59:00' and $Trktim <= '18:00:00') or ($Trktim >= '20:59:00' and $Trktim <= '21:00:00') or ($Trktim >= '22:59:00' and $Trktim <= '23:00:00') ){
#		$InputErrMsg1 = "出走１分前です。今回のレースは締め切られました。現在は、レースの準備をしています。<br>現在は、レースへの参加、または取り消しすることができません。";
#	}

#$GpMax=500000;
$GpMax=1000000;
	if($Regkbn == $PCREGKBNID_01){
#		$GpMax=5000;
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



	#かけたＧＰの合計を計算する
	$r=0;
	$Umagpsum=0;
	while(1){
		$r++;

		if ($r > 16  ){
			break;
		}
			
		/*
		@Fields = ('UMAGP'.$r);
		foreach (@Fields) {
		$Umagp = $in{$_};
		}
		*/

		$Umagp = ${'UMAGP'.$r};

		//echo "$r : $Umagp<br>\n";
		//if ( $Umagp =~ /[^0-9]/ ) {

	if ($Umagp>''){

		if ( IS_NUM($Umagp) ) {
		}else{
			$InputErrMsg1 = "あなたのかけるＧＰを半角数字で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}

		if ( $Umagp < 0 ) {
			$InputErrMsg1 = "あなたのかけるＧＰを 0 以上で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}


		#if ( $Umagp > 100000 ) {
		#	$InputErrMsg1 = "あなたのかけるＧＰを 100000 以下で入力してください。";
		#	DSP_INPUTERRMSG();
		#	exit;
		#}

		$Umagpsum = $Umagpsum + $Umagp;


	}

	}

	if ( $Umagpsum > $GpSeigen ) {
		$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $GpSeigen を超えています。<br>";
		$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
		DSP_INPUTERRMSG();
	}


	if ( $Umagpsum > $GpMax ) {
		$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $GpMax を超えています。<br>";
		$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
		DSP_INPUTERRMSG();
	}



	$r=0;
	$Umagpsum=0;
	while(1){
		$r++;

		if ($r > 16  ){
			break;
		}

	
		/*
		@Fields = ('UMAGP'.$r);
		foreach (@Fields) {
		$Umagp = $in{$_};
		}

		@Fields = ('UMAID'.$r);
		foreach (@Fields) {
		$UmaID = $in{$_};
		}
		*/


		$Umagp = ${'UMAGP'.$r};
		$UmaID = ${'UMAID'.$r};

		if (strlen($UmaID) == 0){
			$UmaID=0;
		}

		$Umagpsum = $Umagpsum + $Umagp;

		#一旦自分がかけたＧＰを初期化します。
		$PistrKEIBALACEID = $KeibalaceID;
		$PistrUMAID = $UmaID;
		$PistrMEMBID = $MembID;
		SQL_DEL_ANM3040_KEIBALACEID($PiobjRDB_Database);

##$Logsql=$query."* $UmaID *";

		#かけたＧＰが、1以上の場合のみ追加します。
		if ( $Umagp > 0 ) {

			$Umakitaigp = $Umagp;

			#追加します。
			SQL_INS_ANM3040_KEIBALACEIDUMAID($PiobjRDB_Database);

		}


	}


	#実際に、ＧＰの増減を行うのは、レース結果の作成時のみ
	#ここでは、まだＧＰの増減をしてはならない。
	#ＧＰをプールするという概念。



//	$htmlbody .= "Content-type: text/html\n\n";

##ヘッダ２を表示
//	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
//	DSP_HEADF();



#	$htmlbody .= "       <table border=0  bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";

#	$htmlbody .= "        <tr> \n";
#	$htmlbody .= "          <td width=\"50%\">\n";

##今回分のレースを表示します。
#	$htmlbody .= "<br>\n";
#	$htmlbody .= "<br>\n";
#	$htmlbody .= "       <table border=0  bgcolor=#FFFFFF bordercolor=#FF6600 align=\"center\" height=\"10\" >\n";

#	$htmlbody .= "        <tr> \n";
#	$htmlbody .= "          <td width=\"50%\" bgcolor=#FF6600>\n";
	$htmlbody .= "<font size=\"3\" color=#FF6600><b>●今回のレースで、あなたのかけたＧＰは、次のとおりです。</b></font><br>\n";
#	$htmlbody .= "          </td>\n";
#	$htmlbody .= "        </tr> \n";
#	$htmlbody .= "        <tr> \n";
#	$htmlbody .= "          <td width=\"50%\">\n";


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

//		$htmlbody .= "<table width=500 border=1  bgcolor=#FFFFFF bordercolor=#9966FF>\n";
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


		#$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>１獣 あたり、 100000 ＧＰまでが上限です。</b></font><br>\n";

		$htmlbody .= "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $GpSeigen ＧＰまで </font> かけることが出来ます。</b></font><br>\n";
		$htmlbody .= "<font size=\"2\"  color=#0000FF ><b>かけた合計のＧＰが $GpSeigen ＧＰを超えないようにしてくださいね。</b></font><br>\n";



		$htmlbody .= "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF width=600 >\n";
		$htmlbody .= "        <tr> \n";
		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣名称</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>実績勝ち数</font>\n";
		$htmlbody .= "          </td>\n";

		$htmlbody .= "          <td  bgcolor=#9999FF rowspan=\"3\"> \n";
		$htmlbody .= "  <font color=#FFFFFF>あなたの<br>かける<br>ＧＰは？</font>\n";
		$htmlbody .= "          </td>\n";

		$htmlbody .= "        </tr> \n";
		$htmlbody .= "        <tr> \n";

		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣タイプ</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣体調</font>\n";
		$htmlbody .= "          </td>\n";


		$htmlbody .= "        </tr> \n";
		$htmlbody .= "        <tr> \n";

		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣脚力</font>\n";
		$htmlbody .= "          </td>\n";
		$htmlbody .= "          <td  bgcolor=#9999FF  width=\"30%\" > \n";
		$htmlbody .= "  <font color=#FFFFFF>獣オッズ</font>\n";
		$htmlbody .= "          </td>\n";

//		$htmlbody .= "          <td  bgcolor=#9999FF > \n";
//		$htmlbody .= "  <font color=#FFFFFF>あなたのかけるＧＰは？</font>\n";
//		$htmlbody .= "          </td>\n";

		$htmlbody .= "        </tr>\n";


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


			$htmlbody .= "          <td  rowspan=\"3\"> \n";
			$htmlbody .= "  $Umakitaigp \n";
			$htmlbody .= "   <br>ＧＰ かける。\n";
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

			$UMAGP = 'UMAGP'.$r;

//			$htmlbody .= "          <td  > \n";
//			$htmlbody .= "  $Umakitaigp \n";
//			$htmlbody .= "   ＧＰ かける。\n";
//			$htmlbody .= "          </td>\n";


		}

		$htmlbody .= "        </tr>\n";
		$htmlbody .= "      </table>\n";

		$htmlbody .= "      </center>\n";

		$htmlbody .= "      <br>\n";



	}

#	$htmlbody .= "          </td>\n";
#	$htmlbody .= "        </tr>\n";
#	$htmlbody .= "       </table>\n";

	$htmlbody .= "<font size=\"3\"><b>それでは、レース結果までお楽しみに・・・しばらくお待ちください。</b></font><br><br>\n";
	$htmlbody .= "<font size=\"3\"><b>レース結果は、$THname 様の <br> $Email のアドレスへ通知されます。</b></font><br>\n";
	$htmlbody .= "<font size=\"3\"><b>また、ユーザールームからも最大で過去５回までのレース結果を確認できます。</b></font><br>\n";


#	$htmlbody .= "          </td>\n";
#	$htmlbody .= "        </tr>\n";


#	$htmlbody .= "       </table>\n";


#	$htmlbody .= "</center>\n";

/*

	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$htmlbody .= "<center>\n";
	$htmlbody .= "                        このページは、このまま閉じてください。\n";
#	$htmlbody .= "<br>\n";
#	#$htmlbody .= " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "</center>\n";
	$htmlbody .= "	</FORM>\n";
	$htmlbody .= "<br>\n";

*/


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
