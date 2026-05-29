<?php
//sc=dsp_rgmmainmenu
//発表画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM3410.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM3440.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");

//require_once("./phdsp/chk_logindata.php");

//require_once("./phdsp/chk_bingodata.php");


$rankhtmlbody = '';


//$htmlbody .= $Hname."様<br />\n";



//前回のビンゴ抽選のレース結果を作成します。


	//現在行われているビンゴのＩＤを取得します。
	//SQL_CHK_3410_BINGOIDDESC1();
	SQL_CHK_RGM3410_BINGOIDDESC2($PiobjRDB_Database);
	if ($intRet == 0){
	//ビンゴは、行われていない

	}else{
	//ビンゴが行われていた。

//抽選に参照するのは、必ず一回前のもの（これは、２回並行リレータスクのため）

		//レース結果の作成を行います。
//２回フェッチする（前回）（これは、２回並行リレータスクのため）
		$ref = mysql_fetch_array($sth);
		$ref = mysql_fetch_array($sth);

		//最大シーケンス番号を取得します。
	       	$BingoID = $ref['BINGOID'];







		$MFidnSHTML='';
		$MFidnS='';
		$OOatari='';

		$PistrBINGOID=$BingoID;
		$PistrMEMBID='000000000M';
		//オープン分のみ抜き取ります。
		$PistrFIDH=1;
		$Rkai=0;
		////SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPEN();
		//SQL_CHK_3440_BINGOIDMEMBIDFIDNOTOPENLIST();

	$PistrKENSAK = " BINGOID ='".$PistrBINGOID."'";
	$PistrKENSAK .= " and MEMBID ='".$PistrMEMBID."'";
	$PistrKENSAK .= " and FIDH ='".$PistrFIDH."'";
	$PistrGROUPBY='';
	$PistrORDERBY=' TRKYMD,TRKTIM';
	$PistrLIMIT='';
		SQL_CHK_RGM3440_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';

		while($ref = mysql_fetch_array($sth)) {

		       	$VFidn = $ref['FIDN'];
			//２桁に調整する
			$VFidn = substr($VFidn+100,1,2);

		       	$VHTMLTrkymd = $ref['TRKYMD'];
		       	$VHTMLTrktim = $ref['TRKTIM'];

			$Rkai++;
			
			$MFidnS .= $VFidn.' ';

			$MFidnSHTML .= "".$Rkai." 回目の抽選番号は<br>\n";
			$MFidnSHTML .= "┏━┓ <br>\n";
			$MFidnSHTML .= "┃".$VFidn."┃ ".$VFidn." 番  です。(".$VHTMLTrkymd." ".$VHTMLTrktim."）<br>\n";
			$MFidnSHTML .= "┗━┛ <br>\n";
			//$MFidnSHTML .= "$Rkai 回目の抽選番号は<br>\n";

		}

		if (strlen($MFidnSHTML) == 0){

			$MFidnSHTML .= "抽選は開始されていません。開始までしばらくお待ちください。<br>\n";
		}





		//$rankhtmlbody .=  "<HTML>\n";
		//$rankhtmlbody .=  "<HEAD>\n";
		//$rankhtmlbody .=  "<TITLE>第 $BingoID 回七福神のメールでビンゴ！ 抽選番号の発表\</TITLE>\n";
		//$rankhtmlbody .=  "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		//$rankhtmlbody .=  "</HEAD>\n";
		//$rankhtmlbody .=  "<body>\n";
		//$rankhtmlbody .=  "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";


		//$rankhtmlbody .=  "<br>\n";

		$rankhtmlbody .=  "<font color=#9966FF size=3>第 ".$BingoID." 回七福神のメールでビンゴ！ 抽選番号の発表\ </font>".$now." 現在<br>\n";


		$rankhtmlbody .=  "<br>\n";

		$rankhtmlbody .=  "<font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
		$rankhtmlbody .=  $MFidnSHTML."\n";
		$rankhtmlbody .=  "</font>\n";

		$rankhtmlbody .=  "\n";
		$rankhtmlbody .=  "<br>\n";
		//$rankhtmlbody .=  "<hr color=#6633FF>\n";
		$rankhtmlbody .=  "さらに、　第 ".$BingoID." 回七福神のメールでビンゴ！　へ参加いただいております方には、<br>個別に、ご参加いただいているビンゴカードに沿った解説を交えて、<br>メールでご連絡差し上げますので、ご確認いただきますようお願いいたします。<br>\n";
		$rankhtmlbody .=  "ラッキーラインのご説明や、ビンゴ状況の情報が記載されております。<br>\n";
		//$rankhtmlbody .=  "<a href=\"index.php\">\n";
		//$rankhtmlbody .=  "詳しくは、こちらをご覧ください。\n";
		//$rankhtmlbody .=  "</a>\n";
		//$rankhtmlbody .=  "<br>\n";
		//$rankhtmlbody .=  "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
		//$rankhtmlbody .=  "</body>\n";
		//$rankhtmlbody .=  "</HTML>\n";





	}







/////////////



$htmlbody .= $rankhtmlbody."<br />\n";


//$htmlbody .= "<br />\n";
//$htmlbody .= "賞品は毎月月末に発送致します。<br />\n";

$htmlbody .= "<a href=\"index.php\">\n";
$htmlbody .= "詳しくは、こちらをご覧ください。\n";
$htmlbody .= "</a>\n";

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
