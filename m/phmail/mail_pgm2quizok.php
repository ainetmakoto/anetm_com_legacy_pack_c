<?php
//ライブラリ読み込み
require_once("Mail.php");
require_once("Mail/mime.php");
mb_language("Japanese");
mb_internal_encoding ("SJIS");
 
//function mail_pgm2quizok ($to,$hname,$url,$id,$email) {

require_once("./phmail/mail_batmail.php");

$from='reg@anetm.com';
$fromname='(懸賞)ＶＣＯＮ事務局';
//$to;
$subject='【VCON】ツクル君のめくりっこ！すぅぱぁからのお知らせ';
$body='';
$attachfile='';

	$body .= "$hname 様。\n";


	##メール記録用
	$ISN_EMMAILOGEmsubject=$subject;


require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLSOG6140.php");



	#ツクル君の独り言
	#配列全体を空のリストにする
	#@HITOROGOTOOderrnd = (); 
	//splice (@HITOROGOTOOderrnd,0);
	$HITOROGOTOOderrnd;


	$HITOROGOTOsthkeisairr=0;

	SQL_CHK_SOG6140_MSGIDALL($PiobjRDB_Database);
	$sthkeisai = $sth;


	while($ref = mysql_fetch_array($sthkeisai) ) {

	       	$VMsgnam = $ref['MSGNAM'];

		$HITOROGOTOsthkeisairr++;
		//splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);
		$HITOROGOTOOderrnd[$HITOROGOTOsthkeisairr]=$VMsgnam;

	}

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';




###独り言取得ここまで
$DSP_CMRNDOMMZ_AdcontID='';
$DSP_ADPCMRNDOMMZ_AdcontID='';




	##スピードくじ
	$Dsp_Cmrondom2_Basyo=4;
	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
//	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
//	DSP_CMRNDOM();
	require_once("./phdsp/dsp_cmrndom.php");

	$Vtextcm1=$Vtext;
	$Vtextcm2=$Vtext2;

	##記事中
	$Dsp_Cmrondom2_Basyo=2;
	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
//	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";
//	DSP_CMRNDOM2();
	require_once("./phdsp/dsp_cmrndom2.php");
	$BBBVtextcm1=$Vtext;
	$BBBVtextcm2=$Vtext2;


//	require "$PCMOJPATH/DSP/DSP_CMRNDOMCLK.CGI";
//	DSP_CMRNDOMCLK();

	require_once("./phdsp/dsp_cmrndomclk.php");





	#乱数
	$RndoderID= mt_rand(1,  $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= mt_rand(1,  $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];


	$Mailbody ='';

	$body .= "\n";
	$body .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "バーチャルコネクション の「ツクル君のめくりっこ！すぅぱぁ」$now\n";
	$body .= "   ∧       第 $PgmID 回\n";
	$body .= " < ●))彡   ツクル君のめくりっこ！すぅぱぁのおしらせです。 \n";
	$body .= " mm====     Home:   http://anetm.com/m/mekurisp.htm \n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";

	$rr=4;

	#乱数
	$CmRandmChkID = mt_rand(0, $rr);
	if ($CmRandmChkID == 0 ){
	##成果報酬
		$body .= "$BBBVtextcm1\n";
	}else if ($CmRandmChkID == 1 ){
		##クリック広告
		$body .= "$Melmagx2\n";
	}else if ($CmRandmChkID == 2 ){
		##クリック広告
		$body .= "$Melmagx3\n";
	}else{
	##クリック広告
		$body .= "$Melmagx1\n";
	}

	$body .= "\n";

#メッセージランダムにかえる

	$body .= "◆ $ChanceGP GP を獲得するためのチャレンジ！果たして成功か・・・？\n";
	$body .= "\n";
	$body .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
	$body .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "● $Hname 様\n";
	$body .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$body .= "\n";
	$body .= "こんにちは！ \n";
	$body .= "第 $PgmID 回「ツクル君のめくりっこ！すぅぱぁ」ご参加、ありがとうございます。\n";
	$body .= "\n";
	$body .= "さて、ツクル君から \n";
	$body .= "　　「ツクル君のめくりっこ！すぅぱぁチャレンジゲーム結果」のお知らせです。\n";


	$body .= "★今回出題された問題\n";
	$body .= "\n";
	$body .= "光る玉は、文字を形成している点です。\n";
	$body .= "盤面に隠れている文字は何でしょう・・・？\n";
	$body .= "\n";


	$body .= "★あなたの回答\n";
	$body .= "\n";
	$body .= "「 $UserSelnam 」\n";
	$body .= "\n";


	$body .= "★解答\n";
	$body .= "\n";
	$body .= "「 $Selnam 」\n";
	$body .= "\n";

//	$PistrNUMTOANGO=$PgmID;
//	COV_NUMTOANGO();
//	$AKEIBAOderID=$PistrNUMTOANGO;

	$AKEIBAOderID=COV_NUMTOANGO($PgmID);

	#$body .= "こちらで確認が行えます。\n";
	#$body .= "$PCSSL_250/$PCCGINAME_00?yID=$sec$mon&o=$AKEIBAOderID&SC=P&z=$sec \n";
	$body .= "\n";
	if ($UserSelID == $SelID){
	#正解
		#さらにボーナスとして、獲得ＧＰが倍になります。
		$body .= "正解です！\n";
		$body .= "さらにボーナスとして、 $ChanceGP ＧＰ獲得！\n";

		#枚数かけるかけたＧＰを獲得！
		$Getgp = $ChanceGP;
		$Getgpsum = $Getgp;
#
#		#デフォルト値の設定を変更
#		$Gp=$Gp+$Getgp;
#		SQL_UPD_ANM6010_MEMBGP($PiobjRDB_Database);
#
#		$Getgpf=0+$Getgp;
#
#		#ＧＰログ
#		SQL_INS_ANM6050_GETGP($PiobjRDB_Database);


		##基本情報を更新します
		$Addgp=$Getgp;

		$PistrMEMBID = $MembID;
		SQL_UPD_ANM6010_MEMBADDGP($PiobjRDB_Database);



		##ＧＰログに追加します。
		$Getgpf=0+$Getgp;

##ＧＰログの日付は、前回の最終日付である

#		       	$TAIHIGplogTrkymd = $Trkymd;
#		       	$TAIHIGplogTrktim = $Trktim;
#
#
#		       	$Trkymd = $GplogTrkymd;
#		       	$Trktim = $GplogTrktim;

$Gpkbn=$PCGPKBNID_05;
		#ＧＰログ
		##SQL_INS_6050_GETGP();
		SQL_INS_ANM6050_GETGPGPKBN($PiobjRDB_Database);

##ＧＰログの日付を当月に変更しました。締めが変わった後の問題。アクセス回数による強制保存で逃げることになったから



		$body .= "※このメールは、上記ＧＰが加算された後に配信されています。\n";

		$body .= "◆チャンスゲームで獲得できるGPは、次の計算式で求められたものです。\n";
		#$body .= "$ChanceGP GP獲得 = かけたGP $Fidkitaigp GP × 黒 $CKURO_Sum 枚 × 2倍\n";

		if ($Ccoin1 > 0){
			$body .= "コイン発動で ".$Ccoin1."倍（めくりっこ！すぅぱぁ配当 ".$Ccoin1." 倍発動）\n";
			$body .= "$ChanceGP GP獲得 = かけたGP ".$Fidkitaigp."GP × 黒 ".$Kurosu."枚 ×3倍 ×".$Ccoin1."倍\n";
		}else{
			$body .= "$ChanceGP GP獲得 = かけたGP ".$Fidkitaigp."GP × 黒 ".$Kurosu."枚 ×3倍\n";

		}

	}else{
	#誤り
		#チャレンジ失敗。
		$body .= "残念です・・・\n";
		$body .= "チャレンジ失敗・・・\n";

	}




	$body .= "$Vtextcm1\n";
	$body .= "\n";
	$body .= "このメールは、「ツクル君のめくりっこ！すぅぱぁ」へ今回参加された方に、\n";
	$body .= "配信されています。\n";
	$body .= "※参加していない場合は、配信対象となりません。\n";
	$body .= "\n";
	$body .= "最後まで見てくれて、ありがとうございます。\n";
	$body .= "それでは、また。\n";
	$body .= "\n";
	$body .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$body .= "発行元：バーチャルコネクション\n";
	$body .= "発行責任者：鶴丸\n";
	$body .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
	$body .= "お問い合わせ: http://anetm.com/m/info.htm\n";
	$body .= "\n";
	$body .= "このメールは、アイネットマコトを利用して発行しています。\n";
	$body .= "お得なサービスがいっぱい！( http://anetm.com/m/ )\n";
	$body .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

	$rr=3;

	#乱数
	$CmRandmChkID = mt_rand(0, $rr);
	if ($CmRandmChkID == 0 ){
	##成果報酬
		$body .= "$Melmagx1\n";
	}else  if ($CmRandmChkID == 1 ){
	##クリック広告
		$body .= "$Melmagx2\n";
	}else{
	##クリック広告
		$body .= "$Melmagx3\n";
	}

	$body .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";

	##メール記録用
	$ISN_EMMAILOGMailbody=$body;



	mail_batmail($from, $fromname, $to, $subject, $body, $attachfile);


//}


?>

