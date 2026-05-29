<?php
//sc=dsp_bingodmok
//変更完了画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6013.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6017.php");


$htmldatas = '';


/////////////


require_once("./phdsp/chk_secure.php");



	//一旦すべてのメールマガジン購読を解除します。
	$PistrMEMBID = $MembID;		  
	SQL_DEL_RGM6017_MEMBID($PiobjRDB_Database);
	//SQL_DEL_6017_THENMEMBID($PiobjRDB_Database);

	//そして、購読するメールマガジンのＩＤを追加処理します。

	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq  ){
			break;
		}

		$fileds='UK'.$r;
		$Ukchk = $$fileds;

		if($Ukchk == 'on'){
		//チェックをつける

			$fileds='UL'.$r;
			$MgzID = $$fileds;

			SQL_INS_RGM6017_UNIQKEY($PiobjRDB_Database);
		}
	}

//VCON NEWSのメールマガジンは必須。


	//$MgzID=$PCMGZID_01;
	//SQL_INS_6017_MEMBID();

//	require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
//	DSP_RGMMAINMENU();





	$htmlbody .= "        <div align=\"center\"><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご登録ありがとうございました。</font></b></font><br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        <p><font color=\"#FF66CC\">次回から有効となります。</font><br>\n";
	$htmlbody .= "      <br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";
	//$htmlbody .= "          <a href=\"index.htm\">戻る</a><br>\n";
	$htmlbody .= "    <br><br><a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_RGMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\">ユーザールームメニューに戻るには、<br>ここをクリックしてください。</a>  \n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "        </div>\n";


require_once("./phdsp/dsp_rgmmainmenu.php");



/////////////



///////////////////////////////////////////////////////////////////////////


?>
