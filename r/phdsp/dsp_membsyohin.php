<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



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



	$htmlbody .= " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	$htmlbody .= "  <tr>\n";
	$htmlbody .= "    <td>\n";
	$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
	$htmlbody .= "        <tr> \n";
	$htmlbody .= "          <td> \n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";

	$htmlbody .= "当選なされました賞品を事務局より発送する為には、お送り先のご住所の情報が必要です。\n";
	$htmlbody .= "ご住所のご登録がお済で無い場合は、「<a href=\"$PCPHPNAME_00?yID=$sec$mon$mday&SC=dsp_membtrkupd&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\" >登録情報変更</font></a>」よりご登録をお願い致します。\n";
	$htmlbody .= "住所情報に不備がございますと、賞品の発送を行うことが出来ない場合がございます。\n";
	$htmlbody .= "<br />\n";

	$htmlbody .= "            <FORM action=$PCPHPNAME_00 method=POST name=Form>\n";
	$htmlbody .= "              <input type=\"hidden\" name=AC value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=SC value=\"dsp_membsyohindtl\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	$htmlbody .= "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$htmlbody .= "              <input type=\"hidden\" name=\"ODERID\" value=\"\" >\n";
	$htmlbody .= "              <input type=\"hidden\" name=\"SEQID\" value=\"\" >\n";

	$htmlbody .= "●最近のご当選 \n";
//	SQL_CHK_6970_MEMBIDYMDTIM();


	$PistrMEMBID = $MembID;		  
	$PistrKENSAK = "  "."MEMBID = '".$PistrMEMBID."'";
	$PistrGROUPBY='';
	$PistrORDERBY = " "."TRKYMD desc";
	$PistrORDERBY .= " , "."TRKTIM desc";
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

$htmlbody .= "<br><b><font color=#ff0000>★賞品ご当選のお客様へ。</font><br>  \n";
//$htmlbody .= "<br><b><font color=#ff0000>★2017年12月3日より順次発送致します。この度は、大きく遅れまして申し訳ありません。<br>  \n";
//$htmlbody .= "<br><b><font color=#ff0000>★2018年6月30日より順次発送致します。この度は、大きく遅れまして申し訳ありません。<br>  \n";
//$htmlbody .= "<br><b><font color=#ff0000>★2020年5月18日より順次発送致します。この度は、大きく遅れまして申し訳ありません。<br>  \n";
//$htmlbody .= "4月発送を予定しておりましたが、コロナにつき再送も見合わせておりました。<br>  </font></b>\n";
//$htmlbody .= "2018年6月までに、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";
//$htmlbody .= "今しばらくお待ちください。<br>  </font></b>\n";


//$htmlbody .= "4月発送を予定しておりましたが、コロナにつき再送も見合わせておりました。<br>  </font></b>\n";
$htmlbody .= "<br><b><font color=#ff0000>★2022年6月3日より順次発送致します。この度は、大きく遅れまして申し訳ありません。<br>  \n";
$htmlbody .= "2022年7月までに、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";
$htmlbody .= "今しばらくお待ちください。<br>  </font></b>\n";

		$htmlbody .= "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009900 bgcolor=\"#FFFFFF\" > \n";
		$htmlbody .= " <tr> \n";
		$htmlbody .= " <td align=center bgcolor=#009900 width=\"20%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>日付 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " <td align=center bgcolor=#009900 width=\"60%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>賞品 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " <td align=center bgcolor=#009900 width=\"20%\"> \n";
		$htmlbody .= " <font size=\"3\" color=#FFFFFF><b>賞品発送依頼 </b></font>\n";
		$htmlbody .= " </td> \n";
		$htmlbody .= " </tr> \n";

		while($ref = mysql_fetch_array($sthu)) {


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

			$htmlbody .= " <tr> \n";
			$htmlbody .= "  <td> \n";
			$htmlbody .= "$Strymd \n";
			$htmlbody .= "  </td> \n";
			$htmlbody .= "  <td> \n";
			$htmlbody .= "$TTkrvpnam \n";
			$htmlbody .= "  </td> \n";
			$htmlbody .= "  <td> \n";

			if ($Mosts == 0){
				$htmlbody .= "<input type=button  value=\"送付申\請する\" name=bsubmit onClick=doIt3('dsp_membsyohindtl','$OderID','$SeqID'); \n";
				//$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
				$htmlbody .= ">\n";
			}else if ($Mosts == 2){
				$htmlbody .= "送付申\請済み \n";
			}else if ($Mosts == 4){
				$htmlbody .= "発送済み \n";
			}else{
				$htmlbody .= "キャンセル、または無効 \n";

			}
			$htmlbody .= "  </td> \n";
			$htmlbody .= " </tr> \n";



		}

		$htmlbody .= "</table> \n";

	}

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
