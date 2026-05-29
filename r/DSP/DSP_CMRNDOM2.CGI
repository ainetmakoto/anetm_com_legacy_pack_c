#!/usr/local/bin/perl
##########################################
#  クリック広告申し込み掲載するもの表示  2000.06.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_CMRNDOM2 {


##最初の一つ

#掲載が可能な広告件数
#$OderID1='';
#$OderID2='';
#$OderID3='';
#$OderID4='';

$Cmrndomspdurl2='';

splice (@Oderrnd,0);

$sthkeisairr=0;
##$sthkeisairr++;


#	$PistrJANRUID=500;
#	SQL_CHK_6190_JANRUID();

#乗せない広告のADCONTID をリストしておく
	$PistrANMKENSAK='';
	$Kensak='';
	if (sub_p16strlength($DSP_CMRNDOMMZ_AdcontID) eq 0) {
	}else{
		if (sub_p16strlength($Kensak) eq 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_6190.".ADCONTID not in (0 $DSP_CMRNDOMMZ_AdcontID )";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6190.".ADCONTID not in (0 $DSP_CMRNDOMMZ_AdcontID )";
			$Kensak .= ")";
		}
		$PistrANMKENSAK=$Kensak;
	}

#乗せない広告のADCONTID をリストしておく
	$PistrADPKENSAK='';
	$Kensak='';
	if (sub_p16strlength($DSP_ADPCMRNDOMMZ_AdcontID) eq 0) {
	}else{
		if (sub_p16strlength($Kensak) eq 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_ADP6190.".ADCONTID not in (0 $DSP_ADPCMRNDOMMZ_AdcontID )";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_ADP6190.".ADCONTID not in (0 $DSP_ADPCMRNDOMMZ_AdcontID )";
			$Kensak .= ")";
		}
		$PistrADPKENSAK=$Kensak;
	}


	##スピードプロモーションのオーナーの紹介者である場合は、
	##スピードプロモーションのオーナーの広告を掲載します

	##キーワードをメールアドレスにして検索します
	#検索の実行
	$PistrMEMBID = $MembID;
	SQL_CHK_6013_MEMBID();
	if ($intRet eq 0){
	#ユーザー該当なし
	##アイネットマコト

		$AdpmembID = '';

		$PistrKENSAK=$PistrANMKENSAK;

		#スピードくじがつくもののみ！
		##SQL_CHK_6190_ADCONTIDALLORDERADCONTIDSPDKUJI();
		SQL_CHK_6190_ADCONTIDALLORDERADCONTID();

	}else{
	#ユーザー該当あり

		$ref = $sth->fetchrow_hashref();
		$AdpmembID = $ref->{'ADPMEMBID'};

	##メール広告とスピードくじ広告のみ
		$PistrSPDKUJI_IN="'0','10'";

	##ヘッダ掲載？記事中掲載？フッタ掲載？
	##フッタ掲載の場合は、無料であるので、取り出しかまいません。

		if ($Dsp_Cmrondom2_Basyo eq 1){
		##ヘッダ
		##スピードプロモーション
			$PistrSVSID=10;
			$PistrMEMBID=$AdpmembID;
			$PistrKENSAK=$PistrADPKENSAK;
			SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLADP();
		}elsif ($Dsp_Cmrondom2_Basyo eq 2){
		##記事中
		##スピードプロモーション
			$PistrMEMBID=$AdpmembID;
			$PistrKENSAK=$PistrADPKENSAK;
			SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLMUSEIGEN();
		}elsif ($Dsp_Cmrondom2_Basyo eq 3){
		##フッタ
		##スピードプロモーション
			$PistrSVSID=30;
			$PistrMEMBID=$AdpmembID;
			$PistrKENSAK=$PistrADPKENSAK;
			SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLADP();
		}elsif ($Dsp_Cmrondom2_Basyo eq 4){
		##スピードくじ
		##スピードプロモーション
			$PistrSVSID=40;
			$PistrMEMBID=$AdpmembID;
			$PistrKENSAK=$PistrADPKENSAK;
			SQL_CHK_ADP6190_ADCONTIDALLORDERADCONTIDSPDKUJIALLADP();
		}else{
		##該当なし
			$intRet = 0;
		}
		if ($intRet eq 0){
		#該当なし
		##アイネットマコト
			##デフォルトの広告を掲載します
			$PistrKENSAK=$PistrANMKENSAK;
			$AdpmembID = '';
			#スピードくじがつくもののみ！
			##SQL_CHK_6190_ADCONTIDALLORDERADCONTIDSPDKUJI();
			SQL_CHK_6190_ADCONTIDALLORDERADCONTID();


		}else{
		#該当あり
		##スピードプロモーション
		}

	}





	$sthkeisai = $sth;
	if ($intRet eq 0){
	#掲載するものがなかったら
	#広告なし

	}else{

		$sths = $sth;
		while($ref = $sths->fetchrow_hashref()) {

		       	$AdcontID = $ref->{'ADCONTID'};

			$IttiFlg=0;

			#配列の中を検索して該当するものがなければ、追加処理
			foreach $value ( @Oderrnd ){

				if ($value eq $AdcontID){
				##print "A→ $value: <BR>";
					$IttiFlg=1;
				}
			}

			if ($IttiFlg eq 0){
			#配列の中に同じものがないときのみ追加します。

				$sthkeisairr++;
					
				splice (@Oderrnd ,$sthkeisairr,1,$AdcontID);

			}
		}
	}



	$Keisairec=$sthkeisairr;
	$Magzrec=$sthkeisairr;


	#乱数
	$RndoderID= int(rand $sthkeisairr);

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
			$RndoderID= int(rand $sthkeisairr);

			$OderID=$Oderrnd[$RndoderID];

			last;

		}

		$AdcontID=$OderID;

		$Vmail='';


		if (sub_p16strlength($AdpmembID) eq 0){
		##アイネットマコト
			$PistrADCONTID=$AdcontID;
			SQL_CHK_6191_ADCONTID();
		}else{
		##スピードプロモーション
			$PistrMEMBID=$AdpmembID;
			$PistrADCONTID=$AdcontID;
			SQL_CHK_ADP6191_ADCONTIDMEMBID();
		}


		while($ref = $sth->fetchrow_hashref()) {

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx\n";
		}

		$Vtext .= "\n";

		if (sub_p16strlength($Vmail) eq 0){
			$Vmail .= "\n";
		}

	##アドレスをスピードくじにする
		if (sub_p16strlength($AdpmembID) eq 0){
		##アイネットマコト
			$PistrADCONTID=$AdcontID;
			SQL_CHK_6190_ADCONTID();
		}else{
		##スピードプロモーション
			$PistrADCONTID=$AdcontID;
			$PistrMEMBID=$AdpmembID;
			SQL_CHK_ADP6190_ADCONTIDMEMBID();
		}


		while($ref = $sth->fetchrow_hashref()) {

		       	$Url = $ref->{'URL'};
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
		$PistrNUMTOANGO=$VAMembID;
		COV_NUMTOANGO();
		$AMembID=$PistrNUMTOANGO;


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
		if (sub_p16strlength($AdpmembID) eq 0){
		##アイネットマコト
			$Vmail =~ s/$PCNOSEKAEURL2/ $Url /ig;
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
		$Vtext .= "〓〓ＰＲ〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓\n";
		$Vtext .= "$Vmail";
		$Vtext .= "〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓ＰＲ〓〓\n";


	##乗せない広告のＩＤをリストしておきます
		if (sub_p16strlength($AdpmembID) eq 0){
		##アイネットマコト

			$DSP_CMRNDOMMZ_AdcontID .= ",$AdcontID";
		}else{
		##スピードプロモーション
			$DSP_ADPCMRNDOMMZ_AdcontID .= ",$AdcontID";

			if ($Dsp_Cmrondom2_Basyo eq 1){
			##ヘッダ
			##スピードプロモーション
				$Dspcnt=1;
				$Dsphcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPHCNT();
			}elsif ($Dsp_Cmrondom2_Basyo eq 2){
			##記事中
			##スピードプロモーション
				$Dspcnt=1;
				$Dspkcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPKCNT();
			}elsif ($Dsp_Cmrondom2_Basyo eq 3){
			##フッタ
			##スピードプロモーション
				$Dspcnt=1;
				$Dspfcnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPFCNT();
			}elsif ($Dsp_Cmrondom2_Basyo eq 4){
			##スピードくじ
			##スピードプロモーション
				$Dspcnt=1;
				$Dspscnt=1;
				$PistrMEMBID=$AdpmembID;
				SQL_UPD_ADP6190_ADCONTIDMEMBIDADDDSPSCNT();
			}

		}



	}


}
1;

