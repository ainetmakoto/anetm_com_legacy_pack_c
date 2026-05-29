<?php
//sc=dsp_top
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");


$htmldatas = '';

if (strlen($_SESSION['APPLINO'])>0){
	$Applino = $_SESSION['APPLINO'];
}

$canpenimg='smftopcan.png';

if ($Applino == "1"){
	$canpenimg='smftopcan_sodate.png';
}
if ($Applino == "2"){
	$canpenimg='smftopcan_mekurikko.png';
}
if ($Applino == "3"){
	$canpenimg='smftopcan_mekurikkosuper.png';
}
if ($Applino == "4"){
	$canpenimg='smftopcan_quiz.png';
}
if ($Applino == "5"){
	$canpenimg='smftopcan_panel.png';
}
if ($Applino == "6"){
	$canpenimg='smftopcan_kakekko.png';
}
if ($Applino == "7"){
	$canpenimg='smftopcan_yonaosi.png';
}
if ($Applino == "8"){
	$canpenimg='smftopcan_bingo.png';
}



$htmlbody .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= "<tr>\n";
$htmlbody .= " <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "        <center>\n";
$htmlbody .= "<img src=\"smfimage_ori/".$canpenimg."\" width=\"320\">\n";
$htmlbody .= "        </center>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "\n";
$htmlbody .= "<font color=\"#009900\">ＶＣＯＮ懸賞！は、ゲームをしてＧＰポイントを貯めて、図書カード獲得を狙う全国ランキング懸賞サイトです。「スピードくじ」もついてお楽しみ！息抜きにも最適です！無料ですので、どうぞお気軽にお楽しみください！<br />\n";
//$htmlbody .= "毎月、ランキングで　<strong>1位、2位、33位　入賞の方3名様</strong>。（重複順位は抽選）毎月月末締め切りで、<strong><a href=\"gprank.htm\" target=\"_blank\">翌月2日に発表</a></strong>！\n";
$htmlbody .= "毎月、ランキングで　<strong>1位、2位、3位、33位、77位　入賞の方5名様</strong>。（重複順位は抽選）毎月月末締め切りで、<strong><a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\">翌月2日に発表</a></strong>！\n";
$htmlbody .= "</font>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        <br>\n";










//アプリからアクセスする場合は、常に $Guest は１になっている（ゲスト参加可能なアクセスの意味）
if ($Guest == 1){


//echo "*".$MembID."*<br>\n";

	//アプリからのアクセスの場合は、ゲストモードでの参加が可能
	$htmlbody .= "<table width=\"320\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	$htmlbody .= " <tr>\n";

	if ($MembID == "" || strlen($MembID) == 0 || strlen($MembID) != 10){
	//まだログイン実績のないアプリからのアクセスの場合
	//新規登録するのか、ゲストで参加するのか、ログインするのか３拓させます

		$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

		$htmlbody .= "<a href=\"m.php?SC=dsp_newreg\" >\n";
		$htmlbody .= "<img src=\"smfimage/smfnewreg_1.png\" width=\"75\" border=\"0\">\n";
		$htmlbody .= "</a>\n";

		$htmlbody .= "  </td>\n";


		$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

		$htmlbody .= "<a href=\"m.php?SC=dsp_newmembtrkokfree\" >\n";
		$htmlbody .= "<img src=\"smfimage/smfnewregfree_1.png\" width=\"150\" border=\"0\">\n";
		$htmlbody .= "</a>\n";

		$htmlbody .= "  </td>\n";


		$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

		$htmlbody .= "<a href=\"m.php?SC=dsp_login\" >\n";
		$htmlbody .= "<img src=\"smfimage/smflogin_1.png\" width=\"75\" border=\"0\">\n";
		$htmlbody .= "</a>\n";

		$htmlbody .= "\n";
		$htmlbody .= "  </td>\n";

	}else{
	//すでに、ログインしたことがあるアプリからのアクセスの場合
	//ゲストで継続させます
	//新規登録はもうさせずに、登録情報変更をさせます。
	//また、ログインは常時表示中のログインボタンからいつでも可能（このログインはすでにアカウントを持っている方）
	//登録情報の変更では、ダミーのメールアドレスは表示せずにＮＵＬＬで表示します。
	
		//$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

		//$htmlbody .= "<a href=\"m.php?SC=dsp_newmembtrkokfree\" >\n";
		//$htmlbody .= "<img src=\"smfimage/smfnewregfree_1.png\" width=\"150\" border=\"0\">\n";
		//$htmlbody .= "</a>\n";

		//$htmlbody .= "  </td>\n";
	}


	$htmlbody .= " </tr>\n";
	$htmlbody .= "</table>\n";



}else{
//ＰＣやモバイルからアクセスする場合は、常に $Guest はヌルになっている（ゲスト参加出来ないアクセスの意味）

	//通常の場合
	$htmlbody .= "<table width=\"320\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
	$htmlbody .= " <tr>\n";
	$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

	$htmlbody .= "<a href=\"m.php?SC=dsp_newreg\" >\n";

	$htmlbody .= "<img src=\"smfimage/smfnewreg_1.png\" width=\"150\" border=\"0\">\n";

	$htmlbody .= "</a>\n";


	$htmlbody .= "  </td>\n";
	$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

	$htmlbody .= "<a href=\"m.php?SC=dsp_login\" >\n";

	$htmlbody .= "<img src=\"smfimage/smflogin_1.png\" width=\"150\" border=\"0\">\n";

	$htmlbody .= "</a>\n";

	$htmlbody .= "\n";
	$htmlbody .= "  </td>\n";
	$htmlbody .= " </tr>\n";
	$htmlbody .= "</table>\n";


	$htmlbody .= "<br />\n";
	$htmlbody .= "携帯など、メールアドレスの受信設定で制限されている方は、「 @anetm.com 」からのメールを許可してください。<br />\n";
	$htmlbody .= "<br />\n";

}







$htmlbody .= " </td>\n";
$htmlbody .= "</tr>\n";
$htmlbody .= "</table>\n";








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
