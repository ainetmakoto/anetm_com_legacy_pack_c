#!/usr/local/bin/perl
##########################################
#  ギャンブル大帝ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GN {

#暗号化されているＩＤを数値にします。
	$OderID=$OyamembID;


	$PistrTRIMSTR = $OderID;
	COV_TRIMSTR();
	$OderID = $PistrTRIMSTR;


#	if ( $OderID =~ /[^0-9]/ ) {
#	if ( length($OderID) eq 10 ) {
#	}else{
		#半角英数字でないとき

		if (length($OderID) eq 0){
		}else{


			$PistrANGOTONUM=$OderID;
			COV_ANGOTONUM();
			$AOderID=$PistrANGOTONUM;

			$OderID=$AOderID;

		}

#	}

	$KeibalaceID = $OderID;


#	$PistrKEIBALACEID = $KeibalaceID;
#	SQL_CHK_3050_KEIBALACEID();
#	if ($intRet eq 0){
#
#
#	}else{
#
#
#		#前回のデベロッパーツールの内容をい取得（デベロッパーツール配信予\約の内容）
#
#		$Vmail = '';
#		$Kair=0;
#		while($ref = $sth->fetchrow_hashref()) {
#
#			$Kair++;
#			if ($Kair eq 1){
#			}else{
#				$Vmail .= "\n";
#			}
#
#		       	$Melmagx = $ref->{'MELMAGX'};
#			$Vmail .= "$Melmagx";
#
#
#			#print "$Melmagx\n";
#
#		}
#
#		#$PistrTAGSTR = $Vmail;
#		#COV_TAGSTR();
#		#$Vmail=$PistrTAGSTR;
#
#		$Melmagx=$Vmail;
#
#		$ZMelmagx=$Melmagx;
#	}

##従来型

	#print "Content-type: text/html\n\n";
	##print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	#print "$ZMelmagx";
	##print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";

##テーブル型

	#現在行われているレースのＩＤを取得します。
	$PistrKEIBALACEID = $KeibalaceID;
	SQL_CHK_3010_KEIBALACEID();
	if ($intRet eq 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref->{'KEIBALACEID'};
	       	$Keibanam = $ref->{'KEIBANAM'};

	       	$WezID = $ref->{'WEZID'};
	       	$BabID = $ref->{'BABID'};
	       	$KyoriID = $ref->{'KYORIID'};

		#そのレースＩＤで、出走した馬をすべて取り出し。
		#走力のポイントで、最終的な順位をつけます。
		#同順はありません。
		#前者とのポイントの差が、0 の場合は、「ハナ」写真判定
		#前者とのポイントの差が、1 の場合は、「クビ」写真判定
		#前者とのポイントの差が、2～3 の場合は、「アタマ」

		splice (@MAILUMANAMOderrnd,0);
		splice (@MAILUMATYPENAMOderrnd,0);
		splice (@MAILUMALVNAMOderrnd,0);
		splice (@MAILUMACONNAMOderrnd,0);
		splice (@MAILUMASUNAMOderrnd,0);
		splice (@MAILUMAKITAISUOderrnd,0);
		splice (@MAILUMAKITAIOZOderrnd,0);
		splice (@MAILUMAKITAIOZ2Oderrnd,0);
		splice (@MAILUMAKITAIOZ3Oderrnd,0);
		splice (@MAILUMAKITAIGPOderrnd,0);
		splice (@MAILUMASOUOderrnd,0);
		splice (@MAILUMAWINOderrnd,0);
		splice (@MAILUMARANDOderrnd,0);


		$PistrKEIBALACEID = $KeibalaceID;
		SQL_CHK_3030_KEIBALACEIDALL();
		$sthm = $sth;
		$r=0;
		$Umajyuni=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;
			$Umajyuni++;			

		       	$UmaID = $ref->{'UMAID'};
		       	$UmatypeID = $ref->{'UMATYPEID'};
		       	$UmalvID = $ref->{'UMALVID'};
		       	$UmaconID = $ref->{'UMACONID'};
		       	$Umakitaisu = $ref->{'UMAKITAISU'};
		       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
		       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umarand = $ref->{'UMARAND'};


			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			SQL_UPD_3030_KEIBALACEIDUMAID();


			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_3000_UMAID();
			if ($intRet eq 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaID = $ref->{'UMAID'};
	       			$Umanam = $ref->{'UMANAM'};
			}

			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			splice (@MAILUMANAMOderrnd ,$r,1,$Umanam);
			splice (@MAILUMATYPENAMOderrnd ,$r,1,$Umatypenam);
			splice (@MAILUMALVNAMOderrnd ,$r,1,$Umalvnam);
			splice (@MAILUMACONNAMOderrnd ,$r,1,$Umaconnam);
			splice (@MAILUMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			splice (@MAILUMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			splice (@MAILUMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			splice (@MAILUMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			splice (@MAILUMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			splice (@MAILUMASOUOderrnd ,$r,1,$Umasou);
			splice (@MAILUMAWINOderrnd ,$r,1,$Umawin);
			splice (@MAILUMARANDOderrnd ,$r,1,$Umarand);

		}


		$AllSyussouCount=$r;
		$AllSyussouCount1=$AllSyussouCount+1;


		#配列全体を空のリストにする
		#@UMANAMOderrnd = (); 
		splice (@UMANAMOderrnd,0);
		splice (@UMATYPENAMOderrnd,0);
		splice (@UMALVNAMOderrnd,0);
		splice (@UMACONNAMOderrnd,0);
		splice (@UMASUNAMOderrnd,0);
		splice (@UMAKITAISUOderrnd,0);
		splice (@UMAKITAIOZOderrnd,0);
		splice (@UMAKITAIOZ2Oderrnd,0);
		splice (@UMAKITAIOZ3Oderrnd,0);
		splice (@UMAKITAIGPOderrnd,0);
		splice (@UMASOUOderrnd,0);
		splice (@UMAWINOderrnd,0);
		splice (@UMASOU2Oderrnd,0);
		splice (@UMASOU3Oderrnd,0);
		splice (@UMARANDOderrnd,0);

		SQL_CHK_3030_KEIBALACEIDALLORDERKEIBALACEID();
		$sthm = $sth;
		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

		       	$UmaID = $ref->{'UMAID'};
		       	$UmatypeID = $ref->{'UMATYPEID'};
		       	$UmalvID = $ref->{'UMALVID'};
		       	$UmaconID = $ref->{'UMACONID'};
		       	$Umakitaisu = $ref->{'UMAKITAISU'};
		       	$Umakitaioz = $ref->{'UMAKITAIOZ'};
		       	$Umakitaioz2 = $ref->{'UMAKITAIOZ2'};
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umajyuni = $ref->{'UMAJYUNI'};
		       	$Umarand = $ref->{'UMARAND'};

			#出走場を取得します。
			$PistrUMAID = $UmaID;
			SQL_CHK_3000_UMAID();
			if ($intRet eq 0){
	       			$Umanam = '極悪人';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaID = $ref->{'UMAID'};
	       			$Umanam = $ref->{'UMANAM'};
			}


			#出走場をタイプ名取得します。
			$PistrUMATYPEID = $UmatypeID;
			SQL_CHK_3200_UMATYPEID();
			if ($intRet eq 0){
	       			$Umatypenam = 'くせもの';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmatypeID = $ref->{'UMATYPEID'};
	       			$Umatypenam = $ref->{'UMATYPENAM'};
			}

			#出走場を脚力レベル名取得します。
			$PistrUMALVID = $UmalvID;
			SQL_CHK_3210_UMALVID();
			if ($intRet eq 0){
	       			$Umalvnam = '0';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmalvID = $ref->{'UMALVID'};
	       			$Umalvnam = $ref->{'UMALVNAM'};
			}

			#出走場を体調名取得します。
			$PistrUMACONID = $UmaconID;
			SQL_CHK_3220_UMACONID();
			if ($intRet eq 0){
	       			$Umaconnam = '絶不調';
			}else{

				$ref = $sth->fetchrow_hashref();
	       			$UmaconID = $ref->{'UMACONID'};
	       			$Umaconnam = $ref->{'UMACONNAM'};
			}


			$Umakitaioz3=$Umakitaioz*$Umakitaioz2;

			splice (@UMANAMOderrnd ,$r,1,$Umanam);
			splice (@UMATYPENAMOderrnd ,$r,1,$Umatypenam);
			splice (@UMALVNAMOderrnd ,$r,1,$Umalvnam);
			splice (@UMACONNAMOderrnd ,$r,1,$Umaconnam);
			splice (@UMAKITAISUOderrnd ,$r,1,$Umakitaisu);
			splice (@UMAKITAIOZOderrnd ,$r,1,$Umakitaioz);
			splice (@UMAKITAIOZ2Oderrnd ,$r,1,$Umakitaioz2);
			splice (@UMAKITAIOZ3Oderrnd ,$r,1,$Umakitaioz3);
			splice (@UMAKITAIGPOderrnd ,$r,1,$Umakitaigp);
			splice (@UMASOUOderrnd ,$r,1,$Umasou);
			splice (@UMAWINOderrnd ,$r,1,$Umawin);

			#乱数
			$RndoderID= $Umarand;

			$Umasou3 = $AllSyussouCount1 - $Umajyuni ;
			if ($Umasou3 < 1){
				$Umasou3 = 1;
			}
			#$Umasou3 = $Umasou3 * 3;
			#$Umasou3 = $Umasou3 - $RndoderID;
			#if ($Umasou3 < 1){
			#	$Umasou3 = 1;
			#}

			splice (@UMASOU2Oderrnd ,$r,1, $RndoderID );
			splice (@UMASOU3Oderrnd ,$r,1, $Umasou3 );
			splice (@UMARANDOderrnd ,$r,1,$Umarand);

		}



		#天気名取得します。
		$PistrWEZID = $WezID;
		SQL_CHK_3100_WEZID();
		if ($intRet eq 0){
       			$Weznam = '大荒れ';
		}else{

			$ref = $sth->fetchrow_hashref();
       			$WezID = $ref->{'WEZID'};
       			$Weznam = $ref->{'WEZNAM'};
		}

		#馬場名取得します。
		$PistrBABID = $BabID;
		SQL_CHK_3110_BABID();
		if ($intRet eq 0){
       			$Babnam = 'アスファルト';

		}else{

			$ref = $sth->fetchrow_hashref();
       			$BabID = $ref->{'BABID'};
       			$Babnam = $ref->{'BABNAM'};
		}

		#距離名取得します。
		$PistrKYORIID = $KyoriID;
		SQL_CHK_3120_KYORIID();
		if ($intRet eq 0){

       			$Kyorinam = '1m';
		}else{
			$ref = $sth->fetchrow_hashref();
       			$KyoriID = $ref->{'KYORIID'};
       			$Kyorinam = $ref->{'KYORINAM'};
		}

		#画面上に、ビジュアルで表現するため、JavaScriptを作成します。
		#画面右から左方向へ、ツクル君が走ります。
		#イメージの移動ステップ数は、走力値となります。

		$Keibanam = "$Keibanam レース。 ";

	}


	print "Content-type: text/html\n\n";

##固定ヘッダ

	#ヘッダ表示
	DSP_HEAD();

	print "<table width=100%>\n";
	print "<tr align=left>\n";
	print " <td>\n";

	print "<table width=650>\n";
	print "<tr>\n";
	print " <td>\n";
	print "<center>\n";
	print "  <img src=$PCIMAGFILE/kakekko.gif  border=0>\n";
	print "</center>\n";
	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";
	print "\n";



##固定ヘッダ


	print "<FORM name=Form3>\n";
	print "<table width=650 border=1  bgcolor=#FFFFFF bordercolor=#9999FF>\n";
	print "<tr>\n";
	print " <td bgcolor=#9999FF width=100 >\n";
	print "  お天気\n";
	print " </td>\n";
	print " <td bgcolor=#9999FF width=100 >\n";
	print "  馬場\n";
	print " </td>\n";
	print " <td bgcolor=#9999FF width=100 >\n";
	print "  全長\n";
	print " </td>\n";
	print " <td bgcolor=#9999FF width=300 >\n";
	print "  レース状況\n";
	print " </td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print " <td width=100  >\n";
	print "  $Weznam \n";
	print " </td>\n";
	print " <td width=100  >\n";
	print "  $Babnam \n";
	print " </td>\n";
	print " <td width=100  >\n";
	print "  $Kyorinam \n";
	print " </td>\n";
	print " <td width=350  >\n";
	print "  <input type=text name=umalacejyokyo size=80\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
	print "  >\n";
	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";
	print "</FORM>\n";


$THeight=32*$AllSyussouCount;

	print "<table>\n";
	print "<tr>\n";
	print " <td width=\"710\" height=\"$THeight\">\n";


##馬の数だけループ

	print "<FORM name=Form1>\n";
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		print "\n";
		print "           <DIV ID=\"uma$r\" style=\"position:absolute;visibility:hidden\">\n";
		print "             <img src=\"$PCIMAGFILE/yoseia2.gif\" name=\"umaimg$r\" >$UMANAMOderrnd[$rd]<br>\n";
		print "           </DIV>\n";
		print " <br>\n";
		print " <img src=\"$PCIMAGFILE/sen1.gif\">\n";
		print " <br>\n";
	}
	print "</FORM>\n";


	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";


##馬の数だけループする

	print "      <SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "umastart_x = new Array($AllSyussouCount1);\n";
	print "umastatic_y = new Array($AllSyussouCount1);\n";
	print "umastep = new Array($AllSyussouCount1);\n";
	print "umalast_x = new Array($AllSyussouCount1);\n";
	print "umaposi_x = new Array($AllSyussouCount1);\n";
	print "umatimerID = new Array($AllSyussouCount1);\n";
	print "\n";
	print "umastep2 = new Array($AllSyussouCount1);\n";
	print "umastep3 = new Array($AllSyussouCount1);\n";

	print "umadspname = new Array($AllSyussouCount1);\n";

	print "\n";
	print "umlacemaxcount = $AllSyussouCount;\n";
	print "umlaceflg = new Array($AllSyussouCount1);\n";
	print "umlacecount =0;\n";
	print "umalacejyokyocount =0;\n";
	print "umalacejyokyostanbycount =0;\n";


	$umlaceflgif='';
	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		print " umastep2[$r]=$UMASOU2Oderrnd[$rd];\n";
		print " umastep3[$r]=$UMASOU3Oderrnd[$rd];\n";
		print " umadspname[$r]=\"$UMANAMOderrnd[$rd]\";\n";

		if (length($umlaceflgif) eq 0){
			$umlaceflgif .= "umlaceflg[$r] == 1 ";
		}else{
			$umlaceflgif .= " && umlaceflg[$r] == 1 ";
		}

	}





	print "function Init(){\n";
	print "\n";
	print " umastart_finish_Oldx =0;\n";
	print " umastart_finish_OldWrkx =0;\n";
	print "\n";


##馬の数でループ

	print " document.Form3.umalacejyokyo.value = \"まもなくレース開始です。！\";\n";

	print " for (i=1;i< $AllSyussouCount1 ;i++){\n";

	print " umastart_x[i] =620;\n";
	print " umastatic_y[i] = 60+32*i+180;\n";
	print " umastep[i]=2;\n";

	print " umaposi_x[i]= umastart_x[i];\n";
	print " umalast_x[i] = 0;\n";
	print " umlaceflg[i] = 0;\n";
	print " document.Form2.elements[\"uma\"+i+\"jyuni\"].value = \"-\";\n";
	print "   if(document.all){\n";
	print "    umalast_x[i] = 16;\n";
	print "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	print "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	print "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	print "   }\n";
	print "   if(document.layers){\n";
	print "    umalast_x[i] = 16;\n";
	print "    document.layers[\"uma\"+i].left = umastart_x[i];\n";
	print "    document.layers[\"uma\"+i].ltop = umastatic_y[i];\n";
	print "    document.layers[\"uma\"+i].visibility = 'visible';\n";
	print "   }\n";


	print "   if(document.getElementById){\n";
	print "    umalast_x[i] = 16;\n";
	print "    document.all[\"uma\"+i].style.pixelLeft = umastart_x[i];\n";
	print "    document.all[\"uma\"+i].style.pixelTop = umastatic_y[i];\n";
	print "    document.all[\"uma\"+i].style.visibility = 'visible';\n";
	print "   }\n";

	print " }\n";
	print " umaMainUmalaceStanby();\n";
	print "\n";
	print "}\n";









	print "function umaMainUmalaceStanby()\n";
	print "{\n";
	print "\n";
	print " umalacejyokyostanbycount++; \n";
	print "  if (umalacejyokyostanbycount == 20 ){\n";
	print "   document.Form3.umalacejyokyo.value = \"皆\様、こんにちは。実況の「ツクル君」です。\";\n";
	print "  }\n";
	print "  if (umalacejyokyostanbycount == 40 ){\n";
	print "   document.Form3.umalacejyokyo.value = \"いったい、どの獣が優勝を手にするのでしょうか・・・\";\n";
	print "  }\n";
	print "  if (umalacejyokyostanbycount == 60 ){\n";
	print "   document.Form3.umalacejyokyo.value = \"さあ、各獣スタンバイＯＫです。\";\n";
	print "  }\n";
	print "  if (umalacejyokyostanbycount == 100 ){\n";
	print "   document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	print "  }\n";
	print "  if (umalacejyokyostanbycount > 120 ){\n";
	print "                 document.Form3.umalacejyokyo.value = \"さあ、各獣一斉にスタートしました！\";\n";
	print "   umaMainUmalace();\n";
	print "  }else{\n";
	print "\n";
	print "                     setTimeout(\"umaMainUmalaceStanby()\", 30);\n";
	print "  }\n";
	print "}\n";
	print "\n";

	print "function umaMainUmalace()\n";
	print "{\n";
	print "\n";
	print " umalacejyokyocount++;\n";
	print " if (umalacejyokyocount == 20 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"\";\n";
	print " }\n";
	print " if (umalacejyokyocount == 40 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"まずは、順調なすべり出しです。\";\n";
	print " }\n";
	print " if (umalacejyokyocount == 60 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"はたして優勝を手にするのはどの獣か？\";\n";
	print " }\n";
	print " if (umalacejyokyocount == 90 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"さあ、一直線のライン上、ゴールめがけて\";\n";
	print " }\n";
	print " if (umalacejyokyocount == 110 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"各獣、賢明に突っ込んでくる！！\";\n";
	print " }\n";
	print " if (umalacejyokyocount == 140 ){\n";
	print "  document.Form3.umalacejyokyo.value = \"さあ、どうなる！！\";\n";
	print " }\n";
	print "\n";



	print " for (i=1;i< $AllSyussouCount1 ;i++){\n";
	print "\n";
	print "  if (umaposi_x[i] > 0 ){\n";
	print "   if( umaposi_x[i] < 401){\n";
	print "    umaposi_x[i] -= umastep3[i];\n";
	print "   }\n";
	print "  }\n";
	print "\n";
	print "  if (umaposi_x[i] > 400 ){\n";
	print "   if( umaposi_x[i] < 421){\n";
	print "    umaposi_x[i] -= umastep[i];\n";
	print "   }\n";
	print "  }\n";
	print "\n";
	print "  if (umaposi_x[i] > 420){\n";
	print "   if (umaposi_x[i] < 451){\n";
	print "    umaposi_x[i] -= umastep2[i];\n";
	print "   }\n";
	print "  }\n";
	print "\n";
	print "  if (umaposi_x[i] > 450){\n";
	print "   if( umaposi_x[i] < 621){\n";
	print "    umaposi_x[i] -= umastep[i];\n";
	print "   }\n";
	print "  }\n";
	print "\n";
	print "\n";
	print "   if( umaposi_x[i] < umalast_x[i]){\n";
	print "    if (umlaceflg[i] == 0){\n";
	print "     umlaceflg[i] = 1;\n";
	print "     umlacecount++;\n";
	print "     if (umlacecount == 1 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseisinkaa2.gif\";\n";
	print "                                  document.Form3.umalacejyokyo.value = \"１着は、\" + umadspname[i] + \" だ！\";\n";
	print "                                  document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"優勝！！\";\n";
	print "     }\n";
	print "     if (umlacecount == 2 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiwaraua2.gif\";\n";
	print "     }\n";
	print "     if (umlacecount == 3 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	print "     }\n";
	print "     if (umlacecount == 4 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseikaruibyokia2.gif\";\n";
	print "     }\n";
	print "     if (umlacecount == 5 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseiomoibyokia2.gif\";\n";
	print "     }\n";
	print "     if (umlacecount > 5 ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseinerua2.gif\";\n";
	print "     }\n";
	print "     if (umlacecount == $AllSyussouCount ){\n";
	print "      document.getElementsByName(\"umaimg\"+i)[0].src = \"$PCIMAGFILE/yoseieimina2.gif\";\n";
	print "     }\n";
	print "     document.getElementsByName(\"uma\"+i+\"jyuni\")[0].value = umlacecount + \"位\";\n";
	print "     if (umlacecount > 1 && umlacecount < 7){\n";
	print "      umastart_finish_OldWrkx = umastart_finish_Oldx + 9; \n";
	print "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	print "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"アタマ差\";\n";
	print "      }\n";
	print "      umastart_finish_OldWrkx = umastart_finish_Oldx + 6; \n";
	print "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	print "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"クビ差\";\n";
	print "      }\n";
	print "      umastart_finish_OldWrkx = umastart_finish_Oldx + 3; \n";
	print "      if (umastart_finish_OldWrkx >= umalacejyokyocount ){\n";
	print "                                   document.getElementsByName(\"uma\"+i+\"bikou\")[0].value = \"ハナ差\";\n";
	print "      }\n";
	print "     }\n";
	print "     umastart_finish_Oldx = umalacejyokyocount;\n";
	print "    }\n";
	print "\n";
	print "   }\n";
	print "   else{\n";
	print "\n";
	print "    if(document.all){\n";
	print "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";
	print "    }\n";
	print "\n";
	print "    if(document.layers){\n";
	print "     document.layers[\"uma\"+i].left = umaposi_x[i];\n";
	print "    }\n";
	print "\n";

	print "    if(document.getElementById){\n";
	print "     document.all[\"uma\"+i].style.pixelLeft = umaposi_x[i];\n";
	print "    }\n";

	print "\n";
	print "  }\n";
	print "\n";
	print " }\n";
	print "\n";

	print " if ($umlaceflgif){\n";
	print "\n";
	print "  document.Form3.umalacejyokyo.value = \"各獣すべてゴールイン！１着は、まばゆい輝きをみせて喜んでいる！\";\n";
	print "\n";
	print " }else{\n";
	print "\n";
	print "  setTimeout(\"umaMainUmalace()\", 30);\n";
	print " }\n";
	print "\n";
	print "\n";
	print "\n";
	print "}\n";
	print "\n";
	print "//-->\n";
	print "</SCRIPT>\n";















	print "<FORM name=Form2>\n";
	print "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF width=600 >\n";
	print "        <tr> \n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  順位\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣名称\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  実績勝ち数\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣タイプ\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣体調\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣脚力\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣オッズ\n";
	print "          </td>\n";
	print "          <td  bgcolor=#9999FF > \n";
	print "  獣備考\n";
	print "          </td>\n";
	print "        </tr>\n";

##馬の数でループ

	$r=0;
	while(1){

		$r++;
		$rd=$r-1;

		if ($r > $AllSyussouCount){
			last;
		}

		print "        <tr> \n";
		print "          <td  > \n";
		print "  <input type=text name=uma".$r."jyuni size=4\n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		print "  >\n";
		print "          </td>\n";
		print "          <td  > \n";
		print "  $UMANAMOderrnd[$rd]\n";
		print "          </td>\n";
		print "          <td  align=right > \n";
		print "  $UMAWINOderrnd[$rd] 勝\n";
		print "          </td>\n";
		print "          <td   > \n";
		print "  $UMATYPENAMOderrnd[$rd]\n";
		print "          </td>\n";
		print "          <td   > \n";
		print "  $UMACONNAMOderrnd[$rd]\n";
		print "          </td>\n";
		print "          <td   > \n";
		print "  $UMALVNAMOderrnd[$rd]\n";
		print "          </td>\n";
		print "          <td  align=right  > \n";
		print "  × $UMAKITAIOZ3Oderrnd[$rd] 倍\n";
		print "          </td>\n";
		print "          <td  > \n";
		print "  <input type=text name=\"uma".$r."bikou\" size=8\n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#6633FF;border:0 solid #3300FF;\"\n";
		print "  >\n";
		print "          </td>\n";
		print "        </tr>\n";
	}


	print "      </table>\n";
	print "</FORM>\n";



	print "\n";
	print "<br>\n";
	#print "<hr color=#6633FF>\n";
	print "<a href=\"http://anetm.com/m/\">参加されたい場合は、ユーザールームからログインされて、次のレースへお申\し込みください。</a><br>\n";
	print "<a href=\"http://anetm.com/m/kakekko.htm\">詳しくは、こちらをご覧ください。</a><br>\n";
	#print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "<br>\n";


	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print " Init();\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	print "<font size=2 color=#0000FF><b>ツクル君の獣競争レース結果のハイライトです。</b></font>\n";
	print "<font size=2 color=#0000FF><b> $Keibanam </b></font><br>\n";
	print "<font size=1 color=#FF0000>※ハイライトのアニメーションは、IE 4.0以上に対応しています。</font><br>\n";

	print " </td>\n";
	print "</tr>\n";
	print "</table>\n";

	#フッタ表示
	DSP_FUTTA();





}
1;

