<?php





	mt_srand( time() );





$UID=$_GET["u"];

$Maxseq17=$_GET["MAXSEQ17"];



	//スピードくじ抽選フラグ

	$Atarityusenflg=0;



////ここのUIDは、ADCONTIDにたどり着くためのODERIDを示します。



	//暗号化部分を数字にします。

//	$PistrANGOTONUM=$UID;

//	COV_ANGOTONUM();

//	$AUID=$PistrANGOTONUM;



	//暗号化部分を数字にします。

	$PistrANGOTONUM=$UID;

	$PistrANGOTONUM=COV_ANGOTONUM($PistrANGOTONUM);

	$AUID=$PistrANGOTONUM;



	//広告ＩＤを取得（メールオーダーＩＤを取得）

	$OderID=$AUID;



	//メンバーIDを広告ＩＤから取り出します。



	$MembID = substr($OderID,14,10);





//	$PistrTRIMSTR = $MembID;

//	COV_TRIMSTR();

//	$MembID = $PistrTRIMSTR;

//

//

//	if (strlen($MembID) == 0 && $MembID == $PCSYSTEMUSER_99){

//	}else{

//

//

//		$PistrANGOTONUM=$MembID;

//		COV_ANGOTONUM();

//		$AMembID=$PistrANGOTONUM;

//

//

//		//さらに、RequestemメンバーIDの先頭に、０ずめして１０桁にします。

//		$MembID=$AMembID;

//		$MembID = substr($MembID + 10000000000,1,10);

//	}









////クリックしての付与は、１回のみ





	$PistrODERID=$OderID;



	$intRet = 1;

	$ls_sql1 = " select ";

	$ls_sql1 = $ls_sql1.$PCTABLE_6968.".ODERID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".GP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".MOSTS ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIFLG ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ATARIKITAI ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADCONTID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKYMD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6968.".ADPMEMBID ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6968;

	$ls_sql1 = $ls_sql1." where ";

	$ls_sql1 = $ls_sql1."  ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6968.".ODERID ";



	$result = mysql_query($ls_sql1);

	$reccount = mysql_num_rows($result);

	$intRet = $reccount;



	if ($intRet == 0){

		//存在しない場合は、表示しない



		$Urlnam = 'http://anetm.com/m/?ngc';

		#echo "Location: $Urlnam\n\n";



		//echo "Content-type: text/html\n\n";

		echo "<HTML>\n";

		echo "<HEAD>\n";

		echo "<TITLE>バーチャルコネクション</TITLE>\n";

		echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

		echo "</HEAD>\n";

		echo "<body >\n";

		echo "<a href=\"$Urlnam\">指定したＵＲＬはありません</a><br>\n";







		print $OderID;

		print $MembID;

		print $UID;



		echo "</body>\n";

		echo "</HTML>\n";

		exit;

	}else{

		$ref = mysql_fetch_array($result);

		$Mosts = $ref["MOSTS"];

		$AdcontID = $ref["ADCONTID"];



		$Atariflg = $ref["ATARIFLG"];

		$Atarikitai = $ref["ATARIKITAI"];

		$Getgp = $ref["GP"];



		$ApdmembID = $ref["APDMEMBID"];



		if (strlen($ApdmembID) == 0 || $ApdmembID == '00000000' ){



		////アイネットマコト

			//ＵＲＬマスタを検索

			$PistrADCONTID=$AdcontID;

			$intRet = 1;



			$ls_sql1 = " select ";

			$ls_sql1 = $ls_sql1.$PCTABLE_6190.".ADCONTID ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".ADJANRUID ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".URL ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".SPDKUJI ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".DMSUBJECT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKYMD ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_6190.".TRKTIM ";

			$ls_sql1 = $ls_sql1." from ".$PCTABLE_6190;

			$ls_sql1 = $ls_sql1." where ".$PCTABLE_6190.".ADCONTID = ".$PistrADCONTID."";

			$ls_sql1 = $ls_sql1." and ".$PCTABLE_6190.".DATAFLG <>30";

	

			$result = mysql_query($ls_sql1);



			//件数の獲得

			$reccount = mysql_num_rows($result);



			$intRet = $reccount;



		}else{

		////スピードプロモーションから

			$PistrADCONTID=$AdcontID;

			$PistrMEMBID=$ApdmembID;



			//初期化

			$intRet = 1;

		

			$ls_sql1 = " select ";

			$ls_sql1 = $ls_sql1.$PCTABLE_ADP6190.".MEMBID ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADCONTID ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ADJANRUID ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".URL ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".SPDKUJI ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DMSUBJECT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPP ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPHCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPFCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPKCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPSCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPDCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPYKKYMD ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNT ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".DSPMAXCNTM ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".INPTYPE ";



			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPTYPE ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".ATDSPCNT ";



			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKYMD ";

			$ls_sql1 = $ls_sql1.",".$PCTABLE_ADP6190.".TRKTIM ";

			$ls_sql1 = $ls_sql1." from ".$PCTABLE_ADP6190;

			$ls_sql1 = $ls_sql1." where ".$PCTABLE_ADP6190.".ADCONTID = '".$PistrADCONTID."'";

			$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".DATAFLG <>30";



			$ls_sql1 = $ls_sql1." and ".$PCTABLE_ADP6190.".MEMBID = '".$PistrMEMBID."'";



	

			$result = mysql_query($ls_sql1);



			//件数の獲得

			$reccount = mysql_num_rows($result);



			$intRet = $reccount;





		}





		$sthm = $result;



		if ($intRet == 0){

			//存在しない場合は、表示しない

		//	$InputErrMsg1 = "指定したＵＲＬは存在しません。";

		//	DSP_INPUTERRMSG();



			$Url = 'http://anetm.com/m/index.htm';



		}else{



			while($ref = mysql_fetch_array($sthm)) {

				//ＵＲＬ情報を取得

			       	$Url = $ref["URL"];

			}

		}





		if ($Mosts == 0){







	////スピードくじここから



			$Gp=0;



			//スピードくじの抽選

			//交換済み

			$Mosts=$PCMOFLG_04;



			$Atarityusenflg=1;



			$rr=2;



			//乱数

			$RndmsgID = mt_rand(0,$rr);

			



			if ($RndmsgID == 1){

			//あたり





				$rr=48;



				//乱数

				$RndmsgID = mt_rand(0,$rr);

				if ($RndmsgID == 1 ){

				//１００％





					$rr=256;



					//乱数

					$RndmsgID = mt_rand(0,$rr);

					if ($RndmsgID == 7 ){

					//70億

						$Gp=7000000000;

					}else if ($RndmsgID == 77 ){

					//7億

						$Gp=700000000;

					}else{

					//7000万

						$Gp=70000000;

					}





					$rr=16;



					//乱数

					$RndmsgID = mt_rand(0,$rr);



	////高額ＧＰ当選期待度

					if ($RndmsgID == 1 ){

					//１００％

						$Atariflg=1;

						$Atarikitai=100;

						

					}else if ($RndmsgID == 0 || $RndmsgID == 2 ){

					//７０％

						$Atariflg=1;

						$Atarikitai=70;



					}else if ($RndmsgID == 3 || $RndmsgID == 4

						 || $RndmsgID == 5 || $RndmsgID == 6 || $RndmsgID == 7 || $RndmsgID == 8){

					//５０％

						$Atariflg=1;

						$Atarikitai=50;



					}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11  || $RndmsgID == 12){

					//１０％

						$Atariflg=1;

						$Atarikitai=10;

					}else if ($RndmsgID == 13 || $RndmsgID == 14 || $RndmsgID == 15 ){



					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}else{

					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}



				}else if ($RndmsgID == 5 || $RndmsgID == 6  ){



					$Gp=7000000;



					$rr=16;



					//乱数

					$RndmsgID = mt_rand(0,$rr);



	////高額ＧＰ当選期待度

					if ($RndmsgID == 1 ){

					//１００％

						$Atariflg=1;

						$Atarikitai=100;

						

					}else if ($RndmsgID == 0 || $RndmsgID == 2 ){

					//７０％

						$Atariflg=1;

						$Atarikitai=70;



					}else if ($RndmsgID == 3 || $RndmsgID == 4

						 || $RndmsgID == 5 || $RndmsgID == 6 || $RndmsgID == 7 || $RndmsgID == 8){

					//５０％

						$Atariflg=1;

						$Atarikitai=50;



					}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11  || $RndmsgID == 12){

					//１０％

						$Atariflg=1;

						$Atarikitai=10;

					}else if ($RndmsgID == 13 || $RndmsgID == 14 || $RndmsgID == 15 ){



					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}else{

					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}





				}else if ($RndmsgID == 3 || $RndmsgID == 7 || $RndmsgID == 11  ){



					$Gp=3000000;



					$rr=16;



					//乱数

					$RndmsgID = mt_rand(0,$rr);



	////高額ＧＰ当選期待度

					if ($RndmsgID == 0 || $RndmsgID == 2 ){

					//７０％

						$Atariflg=1;

						$Atarikitai=70;



					}else if ($RndmsgID == 3 || $RndmsgID == 4

						 || $RndmsgID == 5 || $RndmsgID == 6 || $RndmsgID == 7 || $RndmsgID == 8){

					//５０％

						$Atariflg=1;

						$Atarikitai=50;



					}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11  || $RndmsgID == 12){

					//１０％

						$Atariflg=1;

						$Atarikitai=10;

					}else if ($RndmsgID == 13 || $RndmsgID == 14 || $RndmsgID == 15 ){



					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}else{

					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}



				}else if ($RndmsgID == 30 || $RndmsgID == 28 || $RndmsgID == 22 || $RndmsgID == 23 ){



					$Gp=1000000;



					$rr=16;



					//乱数

					$RndmsgID = mt_rand(0,$rr);



	////高額ＧＰ当選期待度

					if ($RndmsgID == 0 || $RndmsgID == 2 ){

					//７０％

						$Atariflg=1;

						$Atarikitai=70;



					}else if ($RndmsgID == 3 || $RndmsgID == 4

						 || $RndmsgID == 5 || $RndmsgID == 6 || $RndmsgID == 7 || $RndmsgID == 8){

					//５０％

						$Atariflg=1;

						$Atarikitai=50;



					}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11  || $RndmsgID == 12){

					//１０％

						$Atariflg=1;

						$Atarikitai=10;

					}else if ($RndmsgID == 13 || $RndmsgID == 14 || $RndmsgID == 15 ){



					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}else{

					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}



				}else{

					$Gp=100000;



					$rr=16;



					//乱数

					$RndmsgID = mt_rand(0,$rr);



	////高額ＧＰ当選期待度

					if ($RndmsgID == 0 || $RndmsgID == 2 || $RndmsgID == 3 || $RndmsgID == 4

						 || $RndmsgID == 5 || $RndmsgID == 6 || $RndmsgID == 7 || $RndmsgID == 8

						){

					//５０％

						$Atariflg=1;

						$Atarikitai=50;



					}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11  || $RndmsgID == 12){

					//１０％

						$Atariflg=1;

						$Atarikitai=10;

					}else if ($RndmsgID == 13 || $RndmsgID == 14 || $RndmsgID == 15 ){



					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}else{

					//２％

						$Atariflg=1;

						$Atarikitai=2;

					}



				}





			}else{

			//はずれ

			//からくじはなし

			// 1 GP あたる



	////高額ＧＰ当選期待度



				$rr=16;



				//乱数

				$RndmsgID = mt_rand(0,$rr);





				if ($RndmsgID == 1  ){

				//５０％

					$Atariflg=1;

					$Atarikitai=50;



				}else if ($RndmsgID == 9 || $RndmsgID == 10 || $RndmsgID == 11 ){

				//１０％

					$Atariflg=1;

					$Atarikitai=10;



				}else{

				//２％

					$Atariflg=1;

					$Atarikitai=2;



				}



				$Gp=1;





			}

			



	////スピードくじここまで



			$PistrMEMBID=$MembID;





			$Getgp=$Gp;

			$Addgp=$Getgp;



			$query = " update ".$PCTABLE_6010." set ";

			$query = $query."GP = GP + '".$Addgp."'";

			$query = $query.",DATAFLG = '"."10"."'";

			$query = $query.",TRKYMD = '".$Trkymd."'";

			$query = $query.",TRKTIM = '".$Trktim."'";

			$query = $query." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";

			$query = $query." and ".$PCTABLE_6010.".DATAFLG <>'30'";

			$result = mysql_query($query);





			$Getgpf=0+$Getgp;



			//ＧＰログ

			$query = " insert into ".$PCTABLE_6050."(";

			$query = $query."MEMBID";

			$query = $query.",GETGP";

			$query = $query.",DATAFLG";

			$query = $query.",TRKYMD";

			$query = $query.",TRKTIM";

			$query = $query.") VALUES (";

			$query = $query."'".$MembID."'";

			$query = $query.",".$Getgpf."";

			$query = $query.",'10'";

			$query = $query.",'".$Trkymd."'";

			$query = $query.",'".$Trktim."'";

			$query = $query." )";

			$result = mysql_query($query);





			//クリックした履歴を更新します。

			$Gp=$Getgp;

			$PistrODERID=$OderID;

			$PistrMOSTS=0;

			$Mosts=$PCMOFLG_04;

			$query = " update ".$PCTABLE_6968." set ";

			$query = $query." MOSTS = '".$Mosts."'";

			$query = $query." ,ATARIFLG = '".$Atariflg."'";

			$query = $query." ,ATARIKITAI = '".$Atarikitai."'";

			$query = $query." ,GP = '".$Gp."'";

			$query = $query." where ".$PCTABLE_6968.".ODERID = '".$PistrODERID."'";

			$query = $query." and ".$PCTABLE_6968.".MOSTS = '".$PistrMOSTS."'";

			$result = mysql_query($query);





		}else{

	////そのときの状況を再現する





		}





	}



//$Url="$PCSSL_20/";





	$PistrMEMBID=$MembID;

	//初期化

	$intRet = 1;



	$ls_sql1 = " select ";

	$ls_sql1 = $ls_sql1.$PCTABLE_6010.".MEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".EMAIL ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HNAME ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".PASS ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".YBNNO ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ADRKENID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".JYUSYOID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYOKUID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".GP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".VP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".BIRTHDAYNEN ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MONTHID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DAYID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SEXID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".ZENRANK ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OLDRANK ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWGP ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NOWRANK ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".OYAMEMBID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".SYID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".IMODE ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LOGIN ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINYMD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".LINTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".MEMBSTS ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYYMD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".NKYTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".DATAFLG ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKYMD ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".TRKTIM ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6010.".HEMAIL ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6010;

	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6010.".MEMBID = '".$PistrMEMBID."'";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_6010.".DATAFLG <>'30'";

	

	$result = mysql_query($ls_sql1);



	//件数の獲得

	$reccount = mysql_num_rows($result);



	$intRet = $reccount;

	if ($intRet == 0){



		//致命的なエラー

		//配信しません。

		echo "$rrrr y:$MembID: → メンバー情報がありません。配信不可能\です。<br>\n";

		//存在しない場合は、表示しない

		$InputErrMsg1 = "メンバー情報がありません。";

		DSP_INPUTERRMSG();



	}else{

		$ref = mysql_fetch_array($result);

		$Email = $ref["EMAIL"];

		$Hname = $ref["HNAME"];

		$Vp = $ref["VP"];

		$MembGP = $ref["GP"];

		$OyamembID = $ref["OYAMEMBID"];

		$SyID = $ref["SYID"];



	}



	//echo "Location: $Url\n\n";



	$PistrTAGSTR = $Hname;

	$PistrTAGSTR=COV_TAGSTR($PistrTAGSTR);

	$THname=$PistrTAGSTR;





	if ($Atarikitai == 100){

		$Atarinam='大当たり';

	}else{

		$Atarinam='当たり';

	}







	//初期化

	$intRet = 1;



	$ls_sql1 = " select ";

	$ls_sql1 = $ls_sql1.$PCTABLE_6140.".MSGID ";

	$ls_sql1 = $ls_sql1.",".$PCTABLE_6140.".MSGNAM ";

	$ls_sql1 = $ls_sql1." from ".$PCTABLE_6140;

	$ls_sql1 = $ls_sql1." where ".$PCTABLE_6140.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." order by ".$PCTABLE_6140.".MSGNAM ";

	

	$result = mysql_query($ls_sql1);



	//件数の獲得

	$reccount = mysql_num_rows($result);



	$intRet = $reccount;



	//レコード件数の乱数で、ループして決定する

	if ($intRet == 0){

		//echo "$Hname「最近・・・しけてんなー」<br>\n";

	}else{



		$VMsgnam = "最近・・・";

		$Reccount=0;

		$rr=$intRet;

		//乱数

		$RndmsgID = mt_rand(0,$rr);





		while($ref = mysql_fetch_array($result)) {

			if ($RndmsgID == $Reccount ){

		        	$VMsgnam = $ref["MSGNAM"];

			}

			$Reccount++;

		}





		$PistrTAGSTR = $VMsgnam;

		$PistrTAGSTR=COV_TAGSTR($PistrTAGSTR);

		$TVMsgnam=$PistrTAGSTR;



	}






////////////////// 2014.02.07 start add

//ユーザーエージェントに Android か DoCoMo が含まれている必要がある
$ua=$_SERVER['HTTP_USER_AGENT'];  


$redpageurl='';

if(strpos($ua,'Android')>0) {  
}else if(strpos($ua,'iPhone')>0) {  
//    header("Location:iphone.php");  
//    header("Location:/r/m.php?SC=dsp_speead&");  
//    exit();  

	$redpageurl='http://anetm.com/m/ismfhmf.htm';


}else if(strpos($ua,'iPod')>0) {  
//    header("Location:iphone.php");  
//    header("Location:/r/m.php?SC=dsp_top");  
//    exit();  

	$redpageurl='http://anetm.com/m/ismfhmf.htm';

}else if(strpos($ua,'iPad')>0) {  
//    header("Location:iphone.php");  
//    header("Location:/r/m.php?SC=dsp_top");  
//    exit();  

	$redpageurl='http://anetm.com/m/ismfhmf.htm';

}else if(strpos($ua,'iOS')>0) {  
//    header("Location:iphone.php");  
//    header("Location:/r/m.php?SC=dsp_top");  
//    exit();  

	$redpageurl='http://anetm.com/m/ismfhmf.htm';

}else if(strpos($ua,'Tizen')>0) {  
//    header("Location:tizen.php");  
//    header("Location:/r/m.php?SC=dsp_top");  
//    exit();  

	$redpageurl='http://anetm.com/m/ismfhmf.htm';

}else{

//    header("Location:/r/index.htm");  

//    exit();  

	$redpageurl='http://anetm.com/m/mf.htm';

}  



////////////////// 2014.02.07 end add




////JavaScript用

//$THname=~ s/\'/\\\'/ig;



	##$THname = preg_replace("([\\\'])","\'",$THname);



	if ($Atarityusenflg == 1){

	//スピードくじ抽選

	//フレームで表示する





		//echo "Content-type: text/html\n\n";

		echo "<HTML>\n";

		echo "<HEAD>\n";

		echo "<TITLE>バーチャルコネクション</TITLE>\n";

		echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

		//echo "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";



		echo "<body bgcolor=\"#FFFFFF\">\n";

		echo "<center>しばらくお待ちください・・・</center>\n";



		echo "<SCRIPT language=JavaScript>\n";

		echo "<!--\n";

		echo "function doSaveCookie(strobjName,obj)\n";

		echo "{\n";

		echo "   objName = strobjName;\n";

		echo "   objDay = 7;\n";

		echo "\n";

		echo "   objPATHName = \"/m/\";\n";

		//echo "   objPATHName = \"/test/m/\";\n";

		echo "   objDOMAINName = \"anetm.com\";\n";

		echo "\n";

		echo "   setDay = new Date();\n";

		echo "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";

		echo "   strDay = setDay.toGMTString();\n";

		echo "\n";

		echo " \n";

		echo "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

		echo "\n";

		echo "\n";

		echo "}\n";

		echo "\n";

		echo "doSaveCookie('ud','$Maxseq17');\n";

		echo "doSaveCookie('mp','tsukurukujired".$Getgp."gp.gif');\n";

		echo "doSaveCookie('ad','$Url');\n";

		echo "doSaveCookie('gy','$GyomembID');\n";

		echo "doSaveCookie('oy','$AMcmmembID');\n";

		echo "doSaveCookie('sy','$SyozaiID');\n";

		echo "doSaveCookie('at','$Atarinam');\n";

		echo "doSaveCookie('pc','$Atarikitai');\n";

		echo "doSaveCookie('cn','0');\n";

		echo "doSaveCookie('ke','$WWAUID');\n";

		echo "doSaveCookie('nn','$AMseqID');\n";

		echo "doSaveCookie('ki','$Cimg2');\n";

		echo "doSaveCookie('pr','0');\n";

		echo "doSaveCookie('hn','$THname');\n";

		echo "doSaveCookie('ms','$TVMsgnam');\n";



		//echo "doSaveCookie('hn','$Hname');\n";

		//echo "doSaveCookie('ms','$VMsgnam');\n";



		echo "\n";

		echo "\n";





////フレームを呼び出します。



		echo "	setTimeout(\"doDSPPAGE()\", 3000);\n";



		echo "function doDSPPAGE()\n";

		echo "{\n";


		//echo "document.location.href = 'http://anetm.com/m/mf.htm';\n";


		echo "document.location.href = '".$redpageurl."';\n";


		echo "}\n";



		//echo "document.location.href = 'http://anetm.com/test/m/mf.htm';\n";

		echo "//-->\n";

		echo "</script>\n";







		echo "</body>\n";

	

		//echo "</body>\n";

		echo "</HTML>\n";



		//アクティブ日付の更新

		//SQL_UPD_6010_ACTYMDACTTIM();





	}else{



	//再現する

		//echo "Content-type: text/html\n\n";

		echo "<HTML>\n";

		echo "<HEAD>\n";

		echo "<TITLE>バーチャルコネクション</TITLE>\n";

		echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";

		//echo "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";



		echo "<body bgcolor=\"#FFFFFF\">\n";

		echo "<center>しばらくお待ちください・・・</center>\n";



		echo "<SCRIPT language=JavaScript>\n";

		echo "<!--\n";

		echo "function doSaveCookie(strobjName,obj)\n";

		echo "{\n";

		echo "   objName = strobjName;\n";

		echo "   objDay = 7;\n";

		echo "\n";

		echo "   objPATHName = \"/m/\";\n";

		//echo "   objPATHName = \"/test/m/\";\n";

		echo "   objDOMAINName = \"anetm.com\";\n";

		echo "\n";

		echo "   setDay = new Date();\n";

		echo "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";

		echo "   strDay = setDay.toGMTString();\n";

		echo "\n";

		echo " \n";

		echo "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

		echo "\n";

		echo "\n";

		echo "}\n";

		echo "\n";

		echo "doSaveCookie('ud','$Maxseq17');\n";

		echo "doSaveCookie('mp','tsukurukujired".$Getgp."gp.gif');\n";

		echo "doSaveCookie('ad','$Url');\n";

		echo "doSaveCookie('gy','$GyomembID');\n";

		echo "doSaveCookie('oy','$AMcmmembID');\n";

		echo "doSaveCookie('sy','$SyozaiID');\n";

		echo "doSaveCookie('at','$Atarinam');\n";

		echo "doSaveCookie('pc','$Atarikitai');\n";

		echo "doSaveCookie('cn','1');\n";

		echo "doSaveCookie('ke','$WWAUID');\n";

		echo "doSaveCookie('nn','$AMseqID');\n";

		echo "doSaveCookie('ki','$Cimg2');\n";

		echo "doSaveCookie('pr','0');\n";

		echo "doSaveCookie('hn','$THname');\n";

		echo "doSaveCookie('ms','$TVMsgnam');\n";



		//echo "doSaveCookie('hn','$Hname');\n";

		//echo "doSaveCookie('ms','$VMsgnam');\n";



		echo "\n";

		echo "\n";





////フレームを呼び出します。



		echo "	setTimeout(\"doDSPPAGE()\", 3000);\n";



		echo "function doDSPPAGE()\n";

		echo "{\n";


//		echo "document.location.href = 'http://anetm.com/m/mf.htm';\n";


		echo "document.location.href = '".$redpageurl."';\n";


		echo "}\n";



		//echo "document.location.href = 'http://anetm.com/test/m/mf.htm';\n";

		echo "//-->\n";

		echo "</script>\n";





		echo "</body>\n";



	

		//echo "</body>\n";

		echo "</HTML>\n";



		//アクティブ日付の更新

		//SQL_UPD_6010_ACTYMDACTTIM();



	}







?>

