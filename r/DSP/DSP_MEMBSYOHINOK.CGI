#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBSYOHINOK {

$SeqID=$in{'SEQID'};

#	if ($Kiyakuok eq 'SINAI'){
#
#		$Urlnam = $PCHOME_10;
#		#print "Location: $Urlnam\n\n";
#
#		print "Content-type: text/html\n\n";
#		print "<HTML>\n";
#		print "<HEAD>\n";
#		print "<TITLE>メインメニュー</TITLE>\n";
#		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
#		#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Urlnam>\n";
#		print "	<SCRIPT language=JavaScript>\n";
#		print " <!--\n";
#		print "		document.location.href = '$Urlnam';\n";
#		print "	//-->\n";
#		print "	</SCRIPT>\n";
#		print "</HEAD>\n";
#		print "<body >\n";
#		#print "<a href=\"$Urlnam\">１０秒たっても 表\示されない場合、ここをクリックして下さい。</a><br>\n";
#
#		print "</body>\n";
#		print "</HTML>\n";
#		exit;
#	}


COV_LRTRIM_S();
$ChkMelmagx=$Melmagx;
$ChkMelmagx  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$ChkMelmagx  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$ChkMelmagx  =~ s/\n//ig;

	if ( sub_p16strlength($ChkMelmagx) eq 0 ){

		$InputErrMsg1 = "当選のコメントを入力してください。";
		DSP_INPUTERRMSG();
	}


	$PistrMEMBID = $MembID;		  
	SQL_UPD_6010_MEMBIDADR();

	$PistrODERID = $OderID;		  
	$PistrSEQID = $SeqID;		  
	SQL_DEL_6972_ODERIDSEQID();


			if ( sub_p16strlength($Melmagx) eq 0 ){
			}else{
			##選択肢の登録があったので、選択肢を登録します
				$Melmagseq++;

				##$Melmagseq=1;

				#広告明細をインサート
				##SQL_INS_6531_GPCDBMGZIDBMGZKATIDMGZSEQ();

########

				#情報メッセージ
				$Msitxt=$Melmagx;

				
				#広告を改行で分解取得する
				$Msitxtseq=0;
				$Kseq=0;
				$Spoint=0;

#				$Msitxt = $Msitxt."\n";

				if ($Msitxt =~ /\n/)  {
				}else{
					$Msitxt = $Msitxt."\n";
				}

				$PistrDQKSTR2=$Msitxt;
				COV_DQKSTR2();
				$Msitxtz=$PistrDQKSTR2;

				$PistrSINGQSTR2 = $Msitxtz;
				COV_SINGQSTR2();
				$Msitxtz=$PistrSINGQSTR2;

				$TLength=sub_p16strlength($Msitxtz);

				$Msitxt="";
				$EFlg=0;
				while(1) {
					$Kseq++;
					$SStr=substr($Msitxtz,$Spoint,1);
					$SStr2=substr($Msitxtz,$Spoint,16);
					$SLength=sub_p16strlength($SStr);

					if ($Spoint >= $TLength  ){

						#最期に改行がなければ、改行とみなしレコード追加をする
						if ($Spoint >= 16){
							$SStr2=substr($Msitxtz,$Spoint-15,16);

							if ($SStr2 eq "<MAKORIN_KAIGYO>" ){
							}else{
								$Msitxtseq++;

								$Melmagseq=$Msitxtseq;
								$Melmagx=$Msitxt;

								#if (sub_p16strlength($Melmagx) eq 0){
								#}else{
									#広告明細をインサート
									SQL_INS_6972_ODERIDSEQID();
								#}



								$Msitxt="";
								$EFlg=1;
								$Spoint=$Spoint+15;

							}

						}

						last;
					}
					$Spoint=$Spoint+$SLength;


					if ($SStr2 eq "<MAKORIN_KAIGYO>" ){

						$Msitxtseq++;

						$Melmagseq=$Msitxtseq;
						$Melmagx=$Msitxt."\n";

						#if (sub_p16strlength($Melmagx) eq 0){
						#}else{

							#明細をインサート
							SQL_INS_6972_ODERIDSEQID();
						#}


						$Msitxt="";
						$EFlg=1;
						$Spoint=$Spoint+15;

					}

					if ($EFlg eq 0){

						$Msitxt=$Msitxt.$SStr;

					}
					$EFlg=0;	
				
				}	




##########


			}

	$Mosts=$PCMOFLG_02;
	SQL_UPD_6970_ODERIDSEQIDMEMBID();

	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();



	#メインメニューを表示する
	require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
	DSP_RGMMAINMENU();


exit;

}
1;

