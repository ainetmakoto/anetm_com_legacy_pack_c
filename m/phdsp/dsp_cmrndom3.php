<?php
//sc=chk_quizdata
//クイズデータを取得する


require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6190.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6191.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6013.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6968.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLADP6190.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLADP6191.php");




##最初の一つ

#掲載が可能な広告件数
#$OderID1='';
#$OderID2='';
#$OderID3='';
#$OderID4='';

$Cmrndomspdurl3='';

$Oderrnd;
$OderrndADP;

$sthkeisairr=0;
##$sthkeisairr++;


#	$PistrJANRUID=500;
#	SQL_CHK_6190_JANRUID();

#乗せない広告のADCONTID をリストしておく
	$PistrANMKENSAK='';
	$Kensak='';
	if (strlen($DSP_CMRNDOMMZ_AdcontID) == 0) {
	}else{
		if (strlen($Kensak) == 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_ANM6190.".ADCONTID not in (0 ".$DSP_CMRNDOMMZ_AdcontID." )";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_ANM6190.".ADCONTID not in (0 ".$DSP_CMRNDOMMZ_AdcontID." )";
			$Kensak .= ")";
		}
		$PistrANMKENSAK=$Kensak;
	}

#乗せない広告のADCONTID をリストしておく
	$PistrADPKENSAK='';
	$Kensak='';
	if (strlen($DSP_ADPCMRNDOMMZ_AdcontID) == 0) {
	}else{
		if (strlen($Kensak) == 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_ADP6190.".ADCONTID not in (0 ".$DSP_ADPCMRNDOMMZ_AdcontID." )";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_ADP6190.".ADCONTID not in (0 ".$DSP_ADPCMRNDOMMZ_AdcontID." )";
			$Kensak .= ")";
		}
		$PistrADPKENSAK=$Kensak;
	}









	$Dsp_Cmrondom2_Basyo = 2;
	##記事中
	##スピードプロモーション

	##自動広告（共通枠）
	##メール広告とスピードくじ広告のみ
	$PistrSPDKUJI_IN="'0','10'";
	$PistrATDSPTYPE=1;
	$PistrKENSAK=$PistrADPKENSAK;
	SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLMUSEIGENATDSPTYPE($PiobjRDB_Database);
	if ($intRet == 0){
	#ユーザー該当なし
	##アイネットマコト

		$AdpmembID = '';

		$PistrKENSAK=$PistrANMKENSAK;

		#スピードくじがつくもののみ！
		##SQL_CHK_6190_ADCONTIDALLORDERADCONTIDSPDKUJI();
		SQL_CHK_ANM6190_ADCONTIDALLORDERADCONTID($PiobjRDB_Database);

	}else{
	#ユーザー該当あり

		#該当あり
		##スピードプロモーション

	}





	$sthkeisai = $sth;
	if ($intRet == 0){
	#掲載するものがなかったら
	#広告なし

	}else{

		$sths = $sth;
		while($ref = mysql_fetch_array($sths)) {

		       	$AdcontID = $ref['ADCONTID'];
			$AdpmembID = $ref['MEMBID'];

			$IttiFlg=0;

			#配列の中を検索して該当するものがなければ、追加処理
#			foreach $value ( @Oderrnd ){
#
#				if ($value == $AdcontID){
#				##print "A→ $value: <BR>";
#					$IttiFlg=1;
#				}
#			}

			if ($IttiFlg == 0){
			#配列の中に同じものがないときのみ追加します。

				$sthkeisairr++;
					
				//splice (@Oderrnd ,$sthkeisairr,1,$AdcontID);
				//splice (@OderrndADP ,$sthkeisairr,1,$AdpmembID);

				$Oderrnd[$sthkeisairr]=$AdcontID;
				$OderrndADP[$sthkeisairr]=$AdpmembID;

			}
		}
	}



	$Keisairec=$sthkeisairr;
	$Magzrec=$sthkeisairr;


	#乱数
	//$RndoderID= int(rand $sthkeisairr);
	$RndoderID= mt_rand(0, $sthkeisairr);


	$OderID=$Oderrnd[$RndoderID];

	#そして、参加しているマガジンの一覧を表示します。
	#デフォルトでは、購読するにチェック

	$Endcmflg=0;

	$r=0;
	if ($Magzrec <= 0){

	}else{

		$roopr=0;
		while(1){

			#乱数
			//$RndoderID= int(rand $sthkeisairr);
			$RndoderID= mt_rand(0, $sthkeisairr);

			$OderID=$Oderrnd[$RndoderID];
			$AdpmembID=$OderrndADP[$RndoderID];

			break;

		}

		$AdcontID=$OderID;

		$Vmail='';


		if (strlen($AdpmembID) == 0){
		##アイネットマコト
			$PistrADCONTID=$AdcontID;
			SQL_CHK_ANM6191_ADCONTID($PiobjRDB_Database);
		}else{
		##スピードプロモーション
			$PistrMEMBID=$AdpmembID;
			$PistrADCONTID=$AdcontID;
			SQL_CHK_ADP6191_ADCONTIDMEMBID($PiobjRDB_Database);
		}


		while($ref = mysql_fetch_array($sth)) {

		       	$Melmagx = $ref['MELMAGX'];
			$Vmail .= "$Melmagx\n";
		}

		$Vtext .= "\n";

		if (strlen($Vmail) == 0){
			$Vmail .= "\n";
		}

	##アドレスをスピードくじにする
		if (strlen($AdpmembID) == 0){
		##アイネットマコト
			$PistrADCONTID=$AdcontID;
			SQL_CHK_ANM6190_ADCONTID($PiobjRDB_Database);
		}else{
		##スピードプロモーション
			$PistrADCONTID=$AdcontID;
			$PistrMEMBID=$AdpmembID;
			SQL_CHK_ADP6190_ADCONTIDMEMBID($PiobjRDB_Database);
		}


		while($ref = mysql_fetch_array($sth)) {

		       	$Url = $ref['URL'];
		}


		#退避
		$WMosts=$Mosts;
		$WOderID=$OderID;
		$WGp=$Gp;
		$WAtariflg=$Atariflg;
		$WAtarikitai=$Atarikitai;

		#初期値の設定
		$Mosts = 0;
		$Gp = 0;
		$Atariflg = 0;
		$Atarikitai = 0;
		$OderID = $year.$mon.$mday.$hour.$min.$sec.$MembID;
		
#スピードくじなし
#		SQL_INS_6968_ODERID();
#

	##アクセスしているメンバーID

		$VAMembID = $MembID;

		#さらに、IDの先頭０をカットします。
		$VAMembID=$VAMembID+0;

		#数字部分を暗号化します。
		//$PistrNUMTOANGO=$VAMembID;
		//COV_NUMTOANGO();
		//$AMembID=$PistrNUMTOANGO;
		$AMembID=COV_NUMTOANGO($VAMembID);


	##広告URLのオーダーID

	       	$VOderID = $OderID;

		#さらに、先頭０をカットします。
		###$VOderID=$VOderID+0;
		##オーバーフローを起こすので、やめる


#		#数字部分を暗号化します。
#		$PistrNUMTOANGO=$VOderID;
#		COV_NUMTOANGO();
#		$AOderID=$PistrNUMTOANGO;

		#$Vmail =~ s/$PCNOSEKAEURL2/ $PCSSL_20\/$PCCGINAME_00?SC=R&u=$AOderID&as=$AMembID /ig;
		#$Vmail =~ s/$PCNOSEKAEURL2/ $PCSSL_20\/$PCCGINAME_00?SC=R&u=$AOderID /ig;


	##アドレスをスピードくじにする
		if (strlen($AdpmembID) == 0){
		##アイネットマコト
			//$Vmail =~ s/$PCNOSEKAEURL2/ $Url /ig;
			$Vmail = str_replace($PCNOSEKAEURL2, $Url, $Vmail);

		}else{
		##スピードプロモーション
			#$Vmail .= "\n";
			#$Vmail .= "=> $Url\n";
		}



		#復元
		$Mosts=$WMosts;
		$OderID=$WOderID;
		$Gp=$WGp;
		$Atariflg=$WAtariflg;
		$Atarikitai=$WAtarikitai;


		#$Vtext .= "$Vmail";
		$Vtext .= "\n";
		$Vtext .= "===[　▼PR　]=========================================================\n";
		$Vtext .= "$Vmail";
		$Vtext .= "========================================================[　▲PR　]====\n";


	##乗せない広告のＩＤをリストしておきます
		if (strlen($AdpmembID) == 0){
		##アイネットマコト

			$DSP_CMRNDOMMZ_AdcontID .= ",$AdcontID";
		}else{
		##スピードプロモーション
			$DSP_ADPCMRNDOMMZ_AdcontID .= ",$AdcontID";

			if ($Dsp_Cmrondom2_Basyo == 1){
			##ヘッダ
			##スピードプロモーション
				$Dspcnt=1;
				$Dsphcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPHCNT($PiobjRDB_Database);
			}else if ($Dsp_Cmrondom2_Basyo == 2){
			##記事中
			##スピードプロモーション
				$Dspcnt=1;
				$Dspkcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPKCNT($PiobjRDB_Database);
			}else if ($Dsp_Cmrondom2_Basyo == 3){
			##フッタ
			##スピードプロモーション
				$Dspcnt=1;
				$Dspfcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPFCNT($PiobjRDB_Database);
			}else if ($Dsp_Cmrondom2_Basyo == 4){
			##スピードくじ
			##スピードプロモーション
				$Dspcnt=1;
				$Dspscnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPSCNT($PiobjRDB_Database);
			}


			$PistrMEMBID=$AdpmembID;
			SQL_UPD_ADP6190_ADCONTIDMEMBIDADDATDSPCNT($PiobjRDB_Database);

		}



	}

?>
