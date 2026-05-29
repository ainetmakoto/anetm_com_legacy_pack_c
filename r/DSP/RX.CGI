#!/usr/local/bin/perl
##########################################
#  ＵＲＬの表示  2000.03.12
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################
sub RX {


	#スピードくじ抽選フラグ
	$Atarityusenflg=0;

##ここのUIDは、ADCONTIDにたどり着くためのODERIDを示します。

	#暗号化部分を数字にします。
	$PistrANGOTONUM=$UID;
	COV_ANGOTONUM();
	$AUID=$PistrANGOTONUM;

	#広告ＩＤを取得（メールオーダーＩＤを取得）
	$OderID=$AUID;

	#メンバーIDを広告ＩＤから取り出します。

	$MembID = substr($OderID,14,10);


#	$PistrTRIMSTR = $MembID;
#	COV_TRIMSTR();
#	$MembID = $PistrTRIMSTR;
#
#
#	if (sub_p16strlength($MembID) eq 0 and $MembID eq $PCSYSTEMUSER_99){
#	}else{
#
#
#		$PistrANGOTONUM=$MembID;
#		COV_ANGOTONUM();
#		$AMembID=$PistrANGOTONUM;
#
#
#		#さらに、RequestemメンバーIDの先頭に、０ずめして１０桁にします。
#		$MembID=$AMembID;
#		$MembID = substr($MembID + 10000000000,1,10);
#	}




##クリックしての付与は、１回のみ


	$PistrODERID=$OderID;
	SQL_CHK_6968_ODERID();
	if ($intRet eq 0){
		#存在しない場合は、表示しない
		$InputErrMsg1 = "指定したＵＲＬはありません。";
		DSP_INPUTERRMSG();
	}else{
		$ref = $sth->fetchrow_hashref();
		$Mosts = $ref->{'MOSTS'};
		$AdcontID = $ref->{'ADCONTID'};

		$Atariflg = $ref->{'ATARIFLG'};
		$Atarikitai = $ref->{'ATARIKITAI'};
		$Getgp = $ref->{'GP'};

		$ApdmembID = $ref->{'APDMEMBID'};

		if (sub_p16strlength($ApdmembID) eq 0 or $ApdmembID eq '00000000' ){

		##アイネットマコト
			#ＵＲＬマスタを検索
			$PistrADCONTID=$AdcontID;
			SQL_CHK_6190_ADCONTID();

		}else{
		##スピードプロモーションから
			$PistrADCONTID=$AdcontID;
			$PistrMEMBID=$ApdmembID;
			SQL_CHK_ADP6190_ADCONTIDMEMBID();
		}

		$sthm = $sth;

		if ($intRet eq 0){
			#存在しない場合は、表示しない
		#	$InputErrMsg1 = "指定したＵＲＬは存在しません。";
		#	DSP_INPUTERRMSG();

			$Url = 'http://anetm.com/m/index.htm';

		}else{

			while($ref = $sthm->fetchrow_hashref()) {
				#ＵＲＬ情報を取得
			       	$Url = $ref->{'URL'};
			}
		}


		if ($Mosts eq 0){



	##スピードくじここから

			$Gp=0;

			#スピードくじの抽選
			#交換済み
			$Mosts=$PCMOFLG_04;

			$Atarityusenflg=1;

			$rr=3;

			#乱数
			$RndmsgID = int(rand $rr);

			if ($RndmsgID eq 1){
			#あたり


				$rr=230;

				#乱数
				$RndmsgID = int(rand $rr);
				if ($RndmsgID eq 1 ){
				#１００％
					
					$Gp=70000000;


					$rr=16;

					#乱数
					$RndmsgID = int(rand $rr);

	##高額ＧＰ当選期待度
					if ($RndmsgID eq 1 ){
					#１００％
						$Atariflg=1;
						$Atarikitai=100;
						
					}elsif ($RndmsgID eq 0 or $RndmsgID eq 2 ){
					#７０％
						$Atariflg=1;
						$Atarikitai=70;

					}elsif ($RndmsgID eq 3 or $RndmsgID eq 4
						 or $RndmsgID eq 5 or $RndmsgID eq 6 or $RndmsgID eq 7 or $RndmsgID eq 8){
					#５０％
						$Atariflg=1;
						$Atarikitai=50;

					}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11  or $RndmsgID eq 12){
					#１０％
						$Atariflg=1;
						$Atarikitai=10;
					}elsif ($RndmsgID eq 13 or $RndmsgID eq 14 or $RndmsgID eq 15 ){

					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}else{
					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}

				}elsif ($RndmsgID eq 5 or $RndmsgID eq 55  ){

					$Gp=7000000;

					$rr=16;

					#乱数
					$RndmsgID = int(rand $rr);

	##高額ＧＰ当選期待度
					if ($RndmsgID eq 1 ){
					#１００％
						$Atariflg=1;
						$Atarikitai=100;
						
					}elsif ($RndmsgID eq 0 or $RndmsgID eq 2 ){
					#７０％
						$Atariflg=1;
						$Atarikitai=70;

					}elsif ($RndmsgID eq 3 or $RndmsgID eq 4
						 or $RndmsgID eq 5 or $RndmsgID eq 6 or $RndmsgID eq 7 or $RndmsgID eq 8){
					#５０％
						$Atariflg=1;
						$Atarikitai=50;

					}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11  or $RndmsgID eq 12){
					#１０％
						$Atariflg=1;
						$Atarikitai=10;
					}elsif ($RndmsgID eq 13 or $RndmsgID eq 14 or $RndmsgID eq 15 ){

					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}else{
					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}


				}elsif ($RndmsgID eq 3 or $RndmsgID eq 7 or $RndmsgID eq 111  ){

					$Gp=3000000;

					$rr=16;

					#乱数
					$RndmsgID = int(rand $rr);

	##高額ＧＰ当選期待度
					if ($RndmsgID eq 0 or $RndmsgID eq 2 ){
					#７０％
						$Atariflg=1;
						$Atarikitai=70;

					}elsif ($RndmsgID eq 3 or $RndmsgID eq 4
						 or $RndmsgID eq 5 or $RndmsgID eq 6 or $RndmsgID eq 7 or $RndmsgID eq 8){
					#５０％
						$Atariflg=1;
						$Atarikitai=50;

					}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11  or $RndmsgID eq 12){
					#１０％
						$Atariflg=1;
						$Atarikitai=10;
					}elsif ($RndmsgID eq 13 or $RndmsgID eq 14 or $RndmsgID eq 15 ){

					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}else{
					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}

				}elsif ($RndmsgID eq 33 or $RndmsgID eq 77 or $RndmsgID eq 122 or $RndmsgID eq 222 ){

					$Gp=1000000;

					$rr=16;

					#乱数
					$RndmsgID = int(rand $rr);

	##高額ＧＰ当選期待度
					if ($RndmsgID eq 0 or $RndmsgID eq 2 ){
					#７０％
						$Atariflg=1;
						$Atarikitai=70;

					}elsif ($RndmsgID eq 3 or $RndmsgID eq 4
						 or $RndmsgID eq 5 or $RndmsgID eq 6 or $RndmsgID eq 7 or $RndmsgID eq 8){
					#５０％
						$Atariflg=1;
						$Atarikitai=50;

					}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11  or $RndmsgID eq 12){
					#１０％
						$Atariflg=1;
						$Atarikitai=10;
					}elsif ($RndmsgID eq 13 or $RndmsgID eq 14 or $RndmsgID eq 15 ){

					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}else{
					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}

				}else{
					$Gp=100000;

					$rr=16;

					#乱数
					$RndmsgID = int(rand $rr);

	##高額ＧＰ当選期待度
					if ($RndmsgID eq 0 or $RndmsgID eq 2 or $RndmsgID eq 3 or $RndmsgID eq 4
						 or $RndmsgID eq 5 or $RndmsgID eq 6 or $RndmsgID eq 7 or $RndmsgID eq 8
						){
					#５０％
						$Atariflg=1;
						$Atarikitai=50;

					}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11  or $RndmsgID eq 12){
					#１０％
						$Atariflg=1;
						$Atarikitai=10;
					}elsif ($RndmsgID eq 13 or $RndmsgID eq 14 or $RndmsgID eq 15 ){

					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}else{
					#２％
						$Atariflg=1;
						$Atarikitai=2;
					}

				}


			}else{
			#はずれ
			#からくじはなし
			# 1 GP あたる

	##高額ＧＰ当選期待度

				$rr=16;

				#乱数
				$RndmsgID = int(rand $rr);


				if ($RndmsgID eq 1  ){
				#５０％
					$Atariflg=1;
					$Atarikitai=50;

				}elsif ($RndmsgID eq 9 or $RndmsgID eq 10 or $RndmsgID eq 11 ){
				#１０％
					$Atariflg=1;
					$Atarikitai=10;

				}else{
				#２％
					$Atariflg=1;
					$Atarikitai=2;

				}

				$Gp=1;


			}
			

	##スピードくじここまで

			$PistrMEMBID=$MembID;
			SQL_CHK_6010_MEMBIDALLSTS();
			$sthm = $sth;
			if ($intRet eq 0){

				#致命的なエラー
				#配信しません。

				print "$rrrr y:$MembID: → メンバー情報がありません。配信不可能\です。<br>\n";

				#存在しない場合は、表示しない
				$InputErrMsg1 = "メンバー情報がありません。";
				DSP_INPUTERRMSG();

			}else{

				$ref = $sthm->fetchrow_hashref();
				$Email = $ref->{'EMAIL'};
				$Hname = $ref->{'HNAME'};
				$Vp = $ref->{'VP'};
				$MembGP = $ref->{'GP'};
				$OyamembID = $ref->{'OYAMEMBID'};
				$SyID = $ref->{'SYID'};

			}


			$Getgp=$Gp;

			$MembGP=$MembGP+$Getgp;
			$Gp=$MembGP;
			SQL_UPD_6010_MEMBGP();
			$Getgpf=0+$Getgp;

			#ＧＰログ
			SQL_INS_6050_GETGP();


			#クリックした履歴を更新します。
			$Gp=$Getgp;
			$PistrODERID=$OderID;
			$PistrMOSTS=0;
			$Mosts=$PCMOFLG_04;
			SQL_UPD_6968_HASSOUZUMI();


		}else{
	##そのときの状況を再現する


		}


	}

#$Url="$PCSSL_20/";


	$PistrMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	$sthm = $sth;
	if ($intRet eq 0){

		#致命的なエラー
		#配信しません。
		print "$rrrr y:$MembID: → メンバー情報がありません。配信不可能\です。<br>\n";
		#存在しない場合は、表示しない
		$InputErrMsg1 = "メンバー情報がありません。";
		DSP_INPUTERRMSG();

	}else{
		$ref = $sthm->fetchrow_hashref();
		$Email = $ref->{'EMAIL'};
		$Hname = $ref->{'HNAME'};
		$Vp = $ref->{'VP'};
		$MembGP = $ref->{'GP'};
		$OyamembID = $ref->{'OYAMEMBID'};
		$SyID = $ref->{'SYID'};

	}

	#print "Location: $Url\n\n";

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;



	if ($Atarikitai eq 100){
		$Atarinam='大当たり';
	}else{
		$Atarinam='当たり';
	}



	#メッセージの一覧を取得
#	$PistrMEMBID=$MembID;
#	SQL_CHK_6150_MSGIDALL();
	SQL_CHK_6140_MSGIDALL();

	#レコード件数の乱数で、ループして決定する
	if ($intRet eq 0){
		#print "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$VMsgnam = "最近・・・";
		$Reccount=0;
		$rr=$intRet;
		#乱数
		$RndmsgID = int(rand $rr);

		while($ref = $sth->fetchrow_hashref()) {
			if ($RndmsgID eq $Reccount ){
		        	$VMsgnam = $ref->{'MSGNAM'};
			}
			$Reccount++;
		}

		$PistrTAGSTR = $VMsgnam;
		COV_TAGSTR();
		$TVMsgnam=$PistrTAGSTR;
	}


##JavaScript用
$THname=~ s/\'/\\\'/ig;

	if ($Atarityusenflg eq 1){
	#スピードくじ抽選
	#フレームで表示する


		print "Content-type: text/html\n\n";
		print "<HTML>\n";
		print "<HEAD>\n";
		print "<TITLE>七福神のメールでビンゴ！</TITLE>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";

		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center>しばらくお待ちください・・・</center>\n";

		print "<SCRIPT language=JavaScript>\n";
		print "<!--\n";
		print "function doSaveCookie(strobjName,obj)\n";
		print "{\n";
		print "   objName = strobjName;\n";
		print "   objDay = 7;\n";
		print "\n";
		print "   objPATHName = \"/r/\";\n";
		#print "   objPATHName = \"/test/r/\";\n";
		print "   objDOMAINName = \"anetm.com\";\n";
		print "\n";
		print "   setDay = new Date();\n";
		print "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
		print "   strDay = setDay.toGMTString();\n";
		print "\n";
		print " \n";
		print "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
		print "\n";
		print "\n";
		print "}\n";
		print "\n";
		print "doSaveCookie('ud','$Maxseq17');\n";
		print "doSaveCookie('mp','tsukurukujired".$Getgp."gp.gif');\n";
		print "doSaveCookie('ad','$Url');\n";
		print "doSaveCookie('gy','$GyomembID');\n";
		print "doSaveCookie('oy','$AMcmmembID');\n";
		print "doSaveCookie('sy','$SyozaiID');\n";
		print "doSaveCookie('at','$Atarinam');\n";
		print "doSaveCookie('pc','$Atarikitai');\n";
		print "doSaveCookie('cn','0');\n";
		print "doSaveCookie('ke','$WWAUID');\n";
		print "doSaveCookie('nn','$AMseqID');\n";
		print "doSaveCookie('ki','$Cimg2');\n";
		print "doSaveCookie('pr','0');\n";
		print "doSaveCookie('hn','$THname');\n";
		print "doSaveCookie('ms','$TVMsgnam');\n";
		print "\n";
		print "\n";


##フレームを呼び出します。

		print "	setTimeout(\"doDSPPAGE()\", 3000);\n";

		print "function doDSPPAGE()\n";
		print "{\n";
		print "document.location.href = 'http://anetm.com/r/rf.htm';\n";
		print "}\n";

		print "document.location.href = 'http://anetm.com/r/rf.htm';\n";
		#print "document.location.href = 'http://anetm.com/test/r/rf.htm';\n";
		print "//-->\n";
		print "</script>\n";



	
		print "</body>\n";
		print "</HTML>\n";

		#アクティブ日付の更新
		#SQL_UPD_6010_ACTYMDACTTIM();


	}else{

	#再現する
		print "Content-type: text/html\n\n";
		print "<HTML>\n";
		print "<HEAD>\n";
		print "<TITLE>七福神のメールでビンゴ！</TITLE>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		#print "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";

		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center>しばらくお待ちください・・・</center>\n";

		print "<SCRIPT language=JavaScript>\n";
		print "<!--\n";
		print "function doSaveCookie(strobjName,obj)\n";
		print "{\n";
		print "   objName = strobjName;\n";
		print "   objDay = 7;\n";
		print "\n";
		print "   objPATHName = \"/r/\";\n";
		#print "   objPATHName = \"/test/r/\";\n";
		print "   objDOMAINName = \"anetm.com\";\n";
		print "\n";
		print "   setDay = new Date();\n";
		print "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
		print "   strDay = setDay.toGMTString();\n";
		print "\n";
		print " \n";
		print "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
		print "\n";
		print "\n";
		print "}\n";
		print "\n";
		print "doSaveCookie('ud','$Maxseq17');\n";
		print "doSaveCookie('mp','tsukurukujired".$Getgp."gp.gif');\n";
		print "doSaveCookie('ad','$Url');\n";
		print "doSaveCookie('gy','$GyomembID');\n";
		print "doSaveCookie('oy','$AMcmmembID');\n";
		print "doSaveCookie('sy','$SyozaiID');\n";
		print "doSaveCookie('at','$Atarinam');\n";
		print "doSaveCookie('pc','$Atarikitai');\n";
		print "doSaveCookie('cn','1');\n";
		print "doSaveCookie('ke','$WWAUID');\n";
		print "doSaveCookie('nn','$AMseqID');\n";
		print "doSaveCookie('ki','$Cimg2');\n";
		print "doSaveCookie('pr','0');\n";
		print "doSaveCookie('hn','$THname');\n";
		print "doSaveCookie('ms','$TVMsgnam');\n";
		print "\n";
		print "\n";


##フレームを呼び出します。

		print "	setTimeout(\"doDSPPAGE()\", 3000);\n";

		print "function doDSPPAGE()\n";
		print "{\n";
		print "document.location.href = 'http://anetm.com/r/rf.htm';\n";
		print "}\n";

		#print "document.location.href = 'http://anetm.com/test/r/rf.htm';\n";
		print "//-->\n";
		print "</script>\n";



	
		print "</body>\n";
		print "</HTML>\n";

		#アクティブ日付の更新
		#SQL_UPD_6010_ACTYMDACTTIM();

	}


	exit;

}
1;

