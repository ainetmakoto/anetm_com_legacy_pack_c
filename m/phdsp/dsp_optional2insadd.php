<?php
//sc=dsp_top
//新規登録する画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7012.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7013.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7030.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7031.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7032.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7033.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7034.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7035.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7036.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM7037.php");

//MEMBIDは引数で渡す
require_once("./phdsp/chk_secure.php");

$Svname='';

//MEMBIDがキャッシュに残っているなら、この段階でレシート情報とコインの追加は行ってもよい

//MEMBIDが、まだ確定していないなら、
//サーバーログイン時に反映するので、ここでは何もしなくもよい。

$GetcoinID='0';
$Gpkbn='0';
$Getcoinzanmax='0';
$Getcoinzannow='0';


//消費型のアイテム購入はログインが必須
//ログイン済みでなければ購入できないようにしておく必要がある（２重購入の防止、また複数デバイスでの対応の解決のため）


	if (strlen($optional2)>=1 ){

		if ($optional2>=1 ){
			//コインの追加を実施する
			//アプリごとにコインＩＤは異なります。

			$GetcoinID='0';

			if ($Applino == "1"){
				//育てゲーム
				$GetcoinID=$PCCOINID_91001;
				$Gpkbn=$PCGPKBNID_01;	#ツクル君の育てゲーム４

				$Svname='ツクル君の育てゲーム３ 獲得ＧＰを２倍にするチャンス';

			}
			if ($Applino == "2"){
				//めくりっこ！
				$GetcoinID=$PCCOINID_91002;
				$Gpkbn=$PCGPKBNID_04;	#めくりっこ２

				$Svname='ツクル君のめくりっこ２ 獲得ＧＰを１０倍にするチャンス';

			}
			if ($Applino == "3"){
				//めくりっこ！すーぱー！
				$GetcoinID=$PCCOINID_91003;
				$Gpkbn=$PCGPKBNID_05;	#めくりっこ２すぅぱぁ

				$Svname='ツクル君のめくりっこ！すーぱー！ 獲得ＧＰを１０倍にするチャンス';

			}
			if ($Applino == "4"){
				//クイズ
				$GetcoinID=$PCCOINID_91004;
				$Gpkbn=$PCGPKBNID_06;	#クイズ
				$Svname='ツクル君のカルトクイズ！ 獲得ＧＰを１０倍にするチャンス';
			}
			if ($Applino == "5"){
				//パネラー
				$GetcoinID=$PCCOINID_91005;
				$Gpkbn=$PCGPKBNID_07;	#パネラー
				$Svname='ツクル君のパネラー！ 獲得ＧＰを１０倍にするチャンス';
			}
			if ($Applino == "6"){
				//かけっこ！
				$GetcoinID=$PCCOINID_91006;
				$Gpkbn=$PCGPKBNID_03;	#かけっこ
				$Svname='ツクル君のかけっこ！ 獲得ＧＰを１０倍にするチャンス';
			}
			if ($Applino == "7"){
				//世直し旅
				$GetcoinID=$PCCOINID_91007;
				$Gpkbn=$PCGPKBNID_08;	#世直し旅
				$Svname='ツクル君の世直し旅！ 獲得ＧＰを１０倍にするチャンス';
			}
			if ($Applino == "8"){
				//ビンゴ
				$GetcoinID=$PCCOINID_91008;
				$Gpkbn=$PCGPKBNID_02;	#メールでビンゴ
				$Svname='ツクル君のメールでビンゴ！ 獲得ＧＰを１０倍にするチャンス';
			}

		}
	}	

	if (strlen($MembID)==10 ){
	//MEMBIDが判明状態

		//SQL_INS_ANM7012_UNIQKEY($PiobjRDB_Database);  //MEMBIDを含むレシートテーブル
		//SQL_INS_ANM7013_UNIQKEY($PiobjRDB_Database);  //MEMBIDがないレシートテーブル


		##有料コインには、５回までとか３日までとかの制限はなく、追加できる分すべて追加する
		##つまり、３０回とか３０日とかもありえる

		$Addcoinzannow=3;
		
		//$Addcoinzannow=$optional2;



		$PistrMEMBID=$MembID;
		$PistrGETCOINID=$GetcoinID;
		SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
		if ($intRet == 0){
			$Getcoinzannow=3;
			$Getcoinzanmax='0';
			$Addcoinzannow++; //初回は４回、もしくは４日間にしておく
			SQL_INS_ANM6052_UNIQKEY($PiobjRDB_Database);


		}else{
			$ref = mysql_fetch_array($sth);
			$Getcoinzannow  = $ref['GETCOINZANNOW'];
			$Getcoinzanmax = $ref['GETCOINZANMAX'];
			if ($Getcoinzannow == "0"){
				$Addcoinzannow++; //初回は４回、もしくは４日間にしておく
			}

			SQL_UPD_ANM6052_GETCOINIDMEMBIDADDGETCOINZANNOW($PiobjRDB_Database);

		}

		//$Getcoinzanmax='0';
		//$Getcoinzannow='0';



	}else{
	//まだ新規登録がされていないか、ログインがされていない状態
	//MEMBIDが不明状態

		//リストアがないので、セッションには残さずに、
		//レシートテーブルに書き込みます。

		//SQL_INS_ANM7013_UNIQKEY($PiobjRDB_Database);  //MEMBIDがないレシートテーブル

		//ログイン時に再送信するので、ここでは何もしなくて良い

	}

/*
	//５ナンバーのオプション Optional2
	//セッションで取得したサービスフラグに更新します。
	if (strlen($_SESSION['SV2'])==1 ){

		##$Sv2 = 1;
		##$PistrMEMBID=$MembID;
		##SQL_UPD_ANM6010_MEMBIDSV2($PiobjRDB_Database);

	}
*/


$htmldatas = '';



$htmlbody .= "<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= "<tr>\n";
$htmlbody .= " <td align=\"left\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "        <center>\n";
//$htmlbody .= "<img src=\"smfimage/smftopcan.png\" width=\"320\">\n";
$htmlbody .= "        </center>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "\n";
$htmlbody .= "<font color=\"#009900\">".$Svname."が利用できるようになりました！<br />\n";
$htmlbody .= "\n";
$htmlbody .= "</font>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "\n";
$htmlbody .= "<table width=\"320\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= " <tr>\n";
$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

//$htmlbody .= "<a href=\"m.php?SC=dsp_newreg\" >\n";

//$htmlbody .= "<img src=\"smfimage/smfnewreg_1.png\" width=\"150\" border=\"0\">\n";

//$htmlbody .= "</a>\n";


$htmlbody .= "  </td>\n";
$htmlbody .= "  <td align=\"center\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\">\n";

$htmlbody .= "<a href=\"m.php?SC=dsp_login\" >\n";

$htmlbody .= "<img src=\"smfimage/smflogin_1.png\" width=\"150\" border=\"0\">\n";

$htmlbody .= "</a>\n";

$htmlbody .= "\n";
$htmlbody .= "  </td>\n";
$htmlbody .= " </tr>\n";
$htmlbody .= "</table>\n";
$htmlbody .= "\n";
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
