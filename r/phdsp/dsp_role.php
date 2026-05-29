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

//require_once("./phdsp/chk_secure.php");



//$htmlbody .= $Hname."様<br />\n";


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

//ルールの説明です。

	$htmlbody .= "■ルールの説明です<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "■ルール<br />\n";
	$htmlbody .= "縦、横、斜めのラインのビンゴを当てるゲームです。<br />\n";
	$htmlbody .= "見事、当たれば、ＢＰを獲得できます。<br />\n";
	$htmlbody .= "１回のゲームで、１種類のビンゴカードのみで参加することが出来ます。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "ビンゴカードは、自分の好きな番号配置で作成できます。<br />\n";
	$htmlbody .= "抽選は、全員一律で同じ番号になりますので、戦略性抜群です。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "01～25 までの25個の数字が自動抽選されて、オープンされていきます。番号抽選の回数は１５回です。<br />\n";
	$htmlbody .= "番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。<br />\n";
	$htmlbody .= "抽選が開始されるまではいつでも取り消しできます。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "■ビンゴゲームへの参加（自身で都度行います）<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "ビンゴゲームへの参加（エントリーは）アプリ左下にあります「Entry」ボタンから行います。（または、ユーザールームにあります「Entry」ボタンから行います）<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "エントリーは、毎日行う必要があります。これは、自身で自由な番号配置でビンゴカードを作成頂くためです。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "本ビンゴゲームは、ラッキービンゴラインで揃えるなど戦略的な要素もあり、お客様自身で狙って配置して頂くものです。<br />\n";
	$htmlbody .= "もちろん、番号配置の作業が嫌な方でも「おまかせカード」ボタンを使って、即座にカード作成し、エントリーが可能です。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "■賞品を獲得するには<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "本ビンゴゲームを御遊戯頂いて、ＢＰを獲得して下さい。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "獲得されたＢＰは、ユーザー単位で月間ＢＰランキングとしてランキング公開されます。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"smfgprankvw.htm\" target=\"_blank\">\n";
	$htmlbody .= "月間ＢＰランキングは、こちらより確認が行えます。<br />\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "各時刻 15分,45分で 集計更新される形式です。順位で1000位を超える方は、「1000位超過」と表示します。\n";
	$htmlbody .= "締めである月末は23:59に集計され、下記のランキングで確認できます。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"smfgprankvwold.htm\" target=\"_blank\">\n";
	$htmlbody .= "前月の懸賞対象BPランキングTOP300\n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"m.php?SC=dsp_rgmhappyou\" target=\"_blank\">\n";
	$htmlbody .= "前回のＢＰランキング当選者の発表 \n";
	$htmlbody .= "</a>\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "前回のＢＰランキング当選者への方へは、ユーザールームにて告知もあり、「賞品当選情報」のメニューより賞品のお受け取りへと進んでいきます。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "注意！！<br />\n";
	$htmlbody .= "※個人情報の取り扱いをより堅固に行うため、メールで住所等をお尋ねさせて頂く運用を廃止させて頂きました。ご協力をお願い致します。\n";
	$htmlbody .= "このため、弊社サービスより、メールでお客様の個人情報をお尋ねする事は一切ございません。\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "■テクニック要素<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "・抽選番号を予め知ることができる予告機能をお試しください。<br />\n";
	$htmlbody .= "事前に無料で３つまでは知ることができるはずです。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "・ラッキービンゴラインで揃うように番号配置をする。<br />\n";
	$htmlbody .= "ラッキービンゴラインは、ひとつのラインが揃うだけで倍率が圧倒的に上がります。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "・４ビンゴを狙う。<br />\n";
	$htmlbody .= "ビンゴラインの数が多いほど、倍率が圧倒的に上がります。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "・スピードくじ。<br />\n";
	$htmlbody .= "スピードくじには、レアですが高額ＢＰを一撃で獲得できる要素があります。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "・アプリ版での有料オプションも<br />\n";
	$htmlbody .= "最終兵器です。５つまで事前に番号をお知らせする機能です。一度設定すると無期限で利用できるオプションとなります。<br />\n";
	$htmlbody .= "毎回、少なくともひとつはラッキービンゴラインで揃えることが出来るはずです。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "■本懸賞について、「アイネットマコト」が行うものであり、「米国アップル社」は、一切関係ありません。<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";
	$htmlbody .= "<a href=\"m.php?SC=dsp_qa\">\n";
	$htmlbody .= "■ＦＡＱ・お問い合わせ<br />\n";
	$htmlbody .= "</a><br />\n";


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
