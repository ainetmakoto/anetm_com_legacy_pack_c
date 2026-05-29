<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");



$htmlbody .= $Hname."様<br />\n";


$ChkMelmagx=$Melmagx;
//$ChkMelmagx  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
//$ChkMelmagx  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
//$ChkMelmagx  =~ s/\n//ig;

	$ChkMelmagx =  COV_TRIMSTR($ChkMelmagx);
	$ChkMelmagx =  str_replace("\n","",$ChkMelmagx);

	if ( strlen($ChkMelmagx) == 0 ){

		$InputErrMsg1 = "当選のコメントを入力してください。";
		DSP_INPUTERRMSG();
	}


	$PistrMEMBID = $MembID;		  
	SQL_UPD_ANM6010_MEMBIDADR($PiobjRDB_Database);

	$PistrODERID = $OderID;		  
	$PistrSEQID = $SeqID;		  
	//SQL_DEL_6972_ODERIDSEQID();
	SQL_DEL_ANM6972_ODERIDSEQID($PiobjRDB_Database);


			if ( strlen($Melmagx) == 0 ){
			}else{
			//##選択肢の登録があったので、選択肢を登録します
				$Melmagseq++;

				//##$Melmagseq=1;

				//#広告明細をインサート
				//##SQL_INS_6531_GPCDBMGZIDBMGZKATIDMGZSEQ();

//########

				//#情報メッセージ
				$Msitxt=$Melmagx;

				
				#広告を改行で分解取得する
				$Msitxtseq=0;
				$Kseq=0;
				$Spoint=0;

//#				$Msitxt = $Msitxt."\n";

			//	if ($Msitxt =~ /\n/)  {
			//	}else{
			//		$Msitxt = $Msitxt."\n";
			//	}

				$Msitxt = $Msitxt."\n";

				//$PistrDQKSTR2=$Msitxt;
				//COV_DQKSTR2();
				//$Msitxtz=$PistrDQKSTR2;
				$Msitxtz=COV_DQKSTR2($Msitxt);

				//$PistrSINGQSTR2 = $Msitxtz;
				//COV_SINGQSTR2();
				//$Msitxtz=$PistrSINGQSTR2;
				$Msitxtz=COV_SINGQSTR2($Msitxtz);

				$TLength=strlen($Msitxtz);

				$Msitxt="";
				$EFlg=0;
				while(1) {
					$Kseq++;
					$SStr=substr($Msitxtz,$Spoint,1);
					$SStr2=substr($Msitxtz,$Spoint,16);
					$SLength=strlen($SStr);

					if ($Spoint >= $TLength  ){

						//#最期に改行がなければ、改行とみなしレコード追加をする
						if ($Spoint >= 16){
							$SStr2=substr($Msitxtz,$Spoint-15,16);

							if ($SStr2 == "<MAKORIN_KAIGYO>" ){
							}else{
								$Msitxtseq++;

								$Melmagseq=$Msitxtseq;
								$Melmagx=$Msitxt;

								//#if (length($Melmagx) eq 0){
								//#}else{
									//#広告明細をインサート
									//SQL_INS_6972_ODERIDSEQID();
									SQL_INS_ANM6972_UNIQKEY($PiobjRDB_Database);
								//#}



								$Msitxt="";
								$EFlg=1;
								$Spoint=$Spoint+15;

							}

						}

						break;
					}
					$Spoint=$Spoint+$SLength;


					if ($SStr2 == "<MAKORIN_KAIGYO>" ){

						$Msitxtseq++;

						$Melmagseq=$Msitxtseq;
						$Melmagx=$Msitxt."\n";

						//#if (strlen($Melmagx) eq 0){
						//#}else{

							//#明細をインサート
							//SQL_INS_6972_ODERIDSEQID();
							SQL_INS_ANM6972_UNIQKEY($PiobjRDB_Database);
						//#}


						$Msitxt="";
						$EFlg=1;
						$Spoint=$Spoint+15;

					}

					if ($EFlg == 0){

						$Msitxt=$Msitxt.$SStr;

					}
					$EFlg=0;	
				
				}	




//##########


			}

	$Mosts=$PCMOFLG_02;
	SQL_UPD_ANM6970_ODERIDSEQIDMEMBID($PiobjRDB_Database);



$htmlbody .= "申請が完了しました。なお、賞品の発送は、毎月月末を予定しています。賞品の到着までしばらくお待ちください。<br />\n";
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
