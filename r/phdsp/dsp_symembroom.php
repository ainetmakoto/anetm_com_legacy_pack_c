<?php
//sc=dsp_rgmmainmenu
//発表画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");

//require_once("./phdsp/chk_logindata.php");

//require_once("./phdsp/chk_bingodata.php");


$rankhtmlbody = '';

$THname=COV_TAGSTR($Hname);





	$htmlbody .= "<b><font size=\"2\" color=\"#6666FF\">お友達を紹介してください。</font></b><br>\n";
	$htmlbody .= "<p align=\"center\"><font color=\"#FF0033\"><b>（重要）</b></font></p>\n";
	$htmlbody .= "<p align=\"center\"><font size=\"2\">お友達紹介は、ねずみ講ではありません。不特定多数（お友達でない方々）へ<br>\n";
	$htmlbody .= "無差別に送る（スパムメール）は絶対にしないでください。この様な行為をされた方は<br>\n";
	$htmlbody .= "即刻退会処理をさせて頂きます。それまでに獲得された BP や賞品の当選権利等は全て無効となります。</font></p>\n";
	$htmlbody .= "<br>\n";



	#$htmlbody .= "          ★「オーナープレゼント」を開始しました。2002/10 からスタートします。<br>\n";
	#$htmlbody .= "          （今回は 10月 11月 12月 から抽選します。）<br>\n";
	$htmlbody .= "          七福神のメールでビンゴ！へ紹介を受けた方がランキングで賞品を獲得されますと、<br>\n";
	$htmlbody .= "          紹介していただいた方にも賞品（図書カード 2000円分）を抽選で1名様にプレゼントします。<br>\n";
	$htmlbody .= "          (^^)/ 知らないうちに賞品が当たるかも！<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "          年間(1/1～12/31)に一度です。<br>\n";
	$htmlbody .= "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大36名の中で</font>累積BPの多い方」に当たります。（同順の場合は抽選です。）<br>\n";
	$htmlbody .= "          今回の締め切り $year/12/31 発表\は ".($year+1)."/01/02 です。<br>\n";

	$htmlbody .= "      <div align=\"center\">\n";
	$htmlbody .= "        <p>お友達紹介<br>\n";
	$htmlbody .= "          <br>\n";
	$htmlbody .= "          <br>\n";
	#$htmlbody .= "          クッキーを使用しております。７日間保存され、再度訪れた際にも紹介登録につながるようにしています。\n";
	#$htmlbody .= "          <br>\n";
	$htmlbody .= "        </p>\n";

//	$htmlbody .= "        <table width=\"650\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#9999FF\" bgcolor=\"#FFFFFF\">\n";
	$htmlbody .= "        <table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#9999FF\" bgcolor=\"#FFFFFF\">\n";
	$htmlbody .= "          <tr>\n";
	$htmlbody .= "            <td><font color=\"#FFFFFF\"><b><font color=\"#6666FF\">お友達を紹介する文面です。コピーして貼\り付けてご使用ください。</font></b></font></td>\n";
	$htmlbody .= "          </tr>\n";




	$htmlbody .= "            メール<br>\n";


//	$htmlbody .= "              <textarea name=\"MELMAGXm\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	$htmlbody .= "              <textarea name=\"MELMAGXm\" cols=\"42\" style=\"font-family:ＭＳ ゴシック, \n";
	$htmlbody .= "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	$htmlbody .= "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"10\"  wrap=hard>\n";

////
	#メンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、メンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	//$PistrNUMTOANGO=$ReqmembID;
	$AReqmembID=COV_NUMTOANGO($ReqmembID);
	//$AReqmembID=$PistrNUMTOANGO;

$Dm="";
$Dm .= "";
$Dm .= "┏━┓┏━┓┏━┓┏━┓┏━┓\n";
//$Dm .= "┃図┃┃書┃┃カ┃┃ー┃┃ド┃\n";
$Dm .= "┃プ┃┃レ┃┃ゼ┃┃ン┃┃ト┃\n";
$Dm .= "┗━┛┗━┛┗━┛┗━┛┗━┛ \n";
$Dm .= "ビンゴゲームで賞品獲得できる！\n";
$Dm .= "無料のサービスです！息抜きにどうぞっ！\n";
//$Dm .= "参加は、下記URLまで \n";
$Dm .= " $PCSSL_10/i.php?o=".$AReqmembID."\n";
//$Dm .= "月間ＢＰランキングで、図書カード 2,000円分 を３名様にプレゼント！\n";
//$Dm .= "１位 , ２位 , ３３位 の方（同順の場合は抽選です。）\n";

#$Dm .="$PCSSL_10/i.cgi?o=$AReqmembID";

	$htmlbody .= "$Dm\n";
	$htmlbody .= "</textarea></td>\n";
	$htmlbody .= "          </tr>\n";


	$htmlbody .= "        </table>\n";



	$htmlbody .= "<br>\n";
	$htmlbody .= "        <br>\n";
	$htmlbody .= "        <br>\n";
	$htmlbody .= "      </div>\n";


	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<br>\n";
	#$htmlbody .= "※すでにバーチャルコネクションのオーナーである場合でも、お客様のメールアドレスで判別して、オーナーを認識していますのでご安心ください。<br>\n";
	$htmlbody .= "<br>\n";







/////////////



$htmlbody .= $rankhtmlbody."<br />\n";


$htmlbody .= "<br />\n";
//$htmlbody .= "賞品は毎月月末に発送致します。<br />\n";

//$htmlbody .= "<a href=\"index.php\">\n";
//$htmlbody .= "詳しくは、こちらをご覧ください。\n";
//$htmlbody .= "</a>\n";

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
