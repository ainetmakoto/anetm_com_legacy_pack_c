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


splice (@Oderrnd,0);

$sthkeisairr=0;
##$sthkeisairr++;


#	$PistrJANRUID=500;
#	SQL_CHK_6190_JANRUID();

	SQL_CHK_6190_ADCONTIDALLORDERADCONTID();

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

		$PistrADCONTID=$AdcontID;
		SQL_CHK_6191_ADCONTID();
		while($ref = $sth->fetchrow_hashref()) {

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx\n";
		}

		$Vtext .= "\n";


	##アドレスをスピードくじにする
		$PistrADCONTID=$AdcontID;
		SQL_CHK_6190_ADCONTID();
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
		$Vmail =~ s/$PCNOSEKAEURL2/ $Url /ig;


		#復元
		$Mosts=$WMosts;
		$OderID=$WOderID;
		$Gp=$WGp;
		$Atariflg=$WAtariflg;
		$Atarikitai=$WAtarikitai;


		#$Vtext .= "$Vmail";
		$Vtext .= "-- ◇◇◇ ＰＲ ◇◇◇ ------------------------------------------\n";
		$Vtext .= "$Vmail\n";
		$Vtext .= "-------------------------------------- (^^)/ 【特選記事】-------\n";




	}


}
1;

