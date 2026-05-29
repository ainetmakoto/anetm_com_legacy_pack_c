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
sub DSP_GYANROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

#$GpMax=500000;
$GpMax=1000000;
	if($Regkbn eq $PCREGKBNID_01){
		#$GpMax=5000;
		$GpMax=100000;
	}


	#if ( $Gp >  100000 * 5){
	#	$Gp = 100000 * 5;
	#}
	if ( $Gp >  $GpMax){
		$GpSeigen = $GpMax;
	}else{
		$GpSeigen=$Gp;
	}

	print "Content-type: text/html\n\n";

##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();


	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	print "<font size=\"3\" color=#FF6600><b>●さあ、今回のレースに参加してみよう！</b></font><br>\n";


	#現在行われているレースのＩＤを取得します。
	SQL_CHK_3010_KEIBALACEIDDESC1();
	if ($intRet eq 0){
	#レースは、行われていない
		print "<font size=\"3\"><b>レースは、行われていません。しばらくお待ちください。</b></font><br>\n";

	}else{
	#レースが行われていた。

		#レース結果の作成を行います。
		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
	       	$KeibalaceID = $ref->{'KEIBALACEID'};

	       	$WezID = $ref->{'WEZID'};
	       	$BabID = $ref->{'BABID'};
	       	$KyoriID = $ref->{'KYORIID'};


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

		$Keibanam = "第 $KeibalaceID 回レース。 ";

		print "      <center>\n";

		print "<table width=500 border=1  bgcolor=#FFFFFF bordercolor=#9966FF>\n";
		print "<tr>\n";
		print " <td bgcolor=#9966FF width=200 >\n";
		print "  <font color=#FFFFFF>レース</font>\n";
		print " </td>\n";
		print " <td bgcolor=#9966FF width=100 >\n";
		print "  <font color=#FFFFFF>お天気</font>\n";
		print " </td>\n";
		print " <td bgcolor=#9966FF width=100 >\n";
		print "  <font color=#FFFFFF>馬場</font>\n";
		print " </td>\n";
		print " <td bgcolor=#9966FF width=100 >\n";
		print "  <font color=#FFFFFF>全長</font>\n";
		print " </td>\n";
		print "</tr>\n";
		print "<tr>\n";
		print " <td   >\n";
		print "  <font size=\"3\" color=#9966FF><b> $Keibanam </b></font>\n";
		print " </td>\n";
		print " <td   >\n";
		print "  $Weznam \n";
		print " </td>\n";
		print " <td   >\n";
		print "  $Babnam \n";
		print " </td>\n";
		print " <td   >\n";
		print "  $Kyorinam \n";
		print " </td>\n";
		print "</tr>\n";
		print "</table>\n";


		print "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<font color=#0000FF> $GpSeigen ＧＰまで </font> かけることが出来ます。</b></font><br>\n";
		#print "<font size=\"2\"  color=#0000FF ><b>かけた合計が $GpSeigen ＧＰを超えなければ、ひとつの獣での制限はありません。</b></font><br>\n";

		print "<font size=\"2\"  color=#0000FF ><b>かけた合計のＧＰが $GpSeigen ＧＰを超えないようにしてください。</b></font><br>\n";

		print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form2>\n";
		print "	<INPUT TYPE=hidden NAME=AC >\n";
		print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_GYANKEIBA\">\n";
		print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$KeibalaceID\"  NAME=\"KEIBALACEID\" >\n";
		print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
		print "       <table border=1  bgcolor=#FFFFFF bordercolor=#9966FF width=\"100%\" >\n";
		print "        <tr> \n";
		print "          <td  bgcolor=#9966FF width=\"17%\" > \n";
		print "  <font color=#FFFFFF>獣名称</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"10%\" > \n";
		print "  <font color=#FFFFFF>実績勝ち数</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"10%\" > \n";
		print "  <font color=#FFFFFF>獣タイプ</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"7%\" > \n";
		print "  <font color=#FFFFFF>獣体調</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"12%\" > \n";
		print "  <font color=#FFFFFF>獣脚力</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"12%\" > \n";
		print "  <font color=#FFFFFF>獣オッズ</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9966FF width=\"32%\" > \n";
		print "  <font color=#FFFFFF>あなたのかけるＧＰは？</font>\n";
		print "          </td>\n";
		print "        </tr>\n";


		$PistrKEIBALACEID = $KeibalaceID;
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
		       	$Umakitaigp = $ref->{'UMAKITAIGP'};
		       	$Umasou = $ref->{'UMASOU'};
		       	$Umawin = $ref->{'UMAWIN'};
		       	$Umajyuni = $ref->{'UMAJYUNI'};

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

			#自分がかけているＧＰを取得
			$PistrKEIBALACEID = $KeibalaceID;
			$PistrUMAID = $UmaID;
			$PistrMEMBID = $MembID;
			SQL_CHK_3040_KEIBALACEIDMEMBIDUMAID();
			if ($intRet eq 0){
	       			$Umakitaigp = 0;
			}else{
				$ref = $sth->fetchrow_hashref();
	       			$Umakitaigp = $ref->{'UMAKITAIGP'};
			}

			print "        <tr> \n";
			print "          <td  > \n";
			print "  $Umanam \n";
			print "          </td>\n";
			print "          <td  align=right > \n";
			print "  $Umawin 勝\n";
			print "          </td>\n";
			print "          <td   > \n";
			print "  $Umatypenam \n";
			print "          </td>\n";
			print "          <td   > \n";
			print "  $Umaconnam \n";
			print "          </td>\n";
			print "          <td   > \n";
			print "  $Umalvnam \n";
			print "          </td>\n";
			print "          <td  align=right  > \n";
			print "  × $Umakitaioz 倍（現在）\n";
			print "          </td>\n";

			$UMAGP = 'UMAGP'.$r;

			print "          <td  > \n";
			print "  <input type=text name=$UMAGP size=8  value=\"$Umakitaigp\"\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #FF9900;\"\n";
			print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			#print " onMouseOver=\"this.focus()\" \n";
			print "  > ＧＰ かける。\n";




			$ChkSel0='';
			$ChkSel1='';
			$ChkSel10='';
			$ChkSel100='';
			$ChkSel1000='';
			$ChkSel5000='';
			$ChkSel10000='';
			$ChkSel100000='';
			$ChkSel200000='';
			$ChkSel300000='';
			$ChkSel400000='';
			$ChkSel500000='';
			$ChkSel1000000='';

			if ($Umakitaigp <=0  ){
				$ChkSel0='selected';
			}elsif ($Umakitaigp <=1 ){
				$ChkSel1='selected';
			}elsif ($Umakitaigp <=10 ){
				$ChkSel10='selected';
			}elsif ($Umakitaigp <=100 ){
				$ChkSel100='selected';
			}elsif ($Umakitaigp <=1000 ){
				$ChkSel1000='selected';
			}elsif ($Umakitaigp <=5000 ){
				$ChkSel5000='selected';
			}elsif ($Umakitaigp <=10000 ){
				$ChkSel10000='selected';
			}elsif ($Umakitaigp <=100000 ){
				$ChkSel100000='selected';
			}elsif ($Umakitaigp <=200000 ){
				$ChkSel200000='selected';
			}elsif ($Umakitaigp <=300000 ){
				$ChkSel300000='selected';
			}elsif ($Umakitaigp <=400000 ){
				$ChkSel400000='selected';
			}elsif ($Umakitaigp <=500000 ){
				$ChkSel500000='selected';
			}elsif ($Umakitaigp <=10000000 ){
				$ChkSel10000000='selected';
			}else{
				$ChkSel0='selected';
			}

			$UMAGPSEL=$UMAGP."sel";
			$UMAGPSELCH=$UMAGP."selch";
			print "<select name=\"$UMAGPSEL\" onChange=$UMAGPSELCH(this.value);\n";
			print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#000000;border:1 solid #FF9900;\"\n";
			print " onFocus=\"this.style.backgroundColor='#FFFFCC'\"\n";
			print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
			print "  >\n";

			print "<option value=0 $ChkSel0>0</option>\n";
			print "<option value=1 $ChkSel1>1</option>\n";
			print "<option value=10 $ChkSel10>10</option>\n";
			print "<option value=100 $ChkSel100>100</option>\n";
			print "<option value=1000 $ChkSel1000>1000</option>\n";
			print "<option value=5000 $ChkSel5000>5000</option>\n";
			print "<option value=10000 $ChkSel10000>10000</option>\n";
			print "<option value=100000 $ChkSel100000>100000</option>\n";
			print "<option value=200000 $ChkSel200000>200000</option>\n";
			print "<option value=300000 $ChkSel300000>300000</option>\n";
			print "<option value=400000 $ChkSel400000>400000</option>\n";
			print "<option value=500000 $ChkSel500000>500000</option>\n";
			print "<option value=1000000 $ChkSel1000000>1000000</option>\n";
			print "</select>\n";


			print "<SCRIPT language=JavaScript>\n";
			print "<!--\n";
			print "function $UMAGPSELCH(objdata)\n";
			print "{\n";
			print "	 if (objdata==\"\"){\n";
			print "  }else{\n";
			print "	 	document.Form2.$UMAGP.value = objdata;\n";
			print "  }\n";
			print "}\n";
			print "//-->\n";
			print "</SCRIPT>\n";


			$UMAID = 'UMAID'.$r;

			print "<INPUT TYPE=hidden VALUE =\"$UmaID\"  NAME=\"$UMAID\" >\n";

			print "          </td>\n";


		}

		print "        </tr>\n";
		print "      </table>\n";

		print "      </center>\n";

		print "      <br>\n";
		print "      <center>\n";
		print "                              <input type=\"submit\" name=\"Submitm\" value=\"これで参加する\" \n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		print ">\n";
		print "                              <input type=\"reset\" name=\"reset\" value=\"やり直し\" \n";
		print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
		print ">\n";
		#print "<br><font size=\"3\" color=#0000FF><b>アップグレード中です。しばらくお待ちください。</b></font><br><br>\n";
		print "      </center>\n";


		print "</FORM>\n";

	}

	#print "          </td>\n";
	#print "        </tr>\n";
	#print "       </table>\n";



#	print "          </td>\n";
#	print "        </tr>\n";
#	print "       </table>\n";


#	print "</center>\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

#	print "<center>\n";
#	print "                        このページは、このまま閉じてください。\n";
##	print "<br>\n";
##	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
#	print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
#	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
#	print ">\n";
#	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

	print "<font size=\"2\"><b>１位をあてるゲームです。見事、当たれば、「あなたのかけたＧＰ × 獣オッズ」ＧＰを獲得できます。</b></font><br>\n";
	print "<font size=\"2\"><b>一度に、複数の獣に、ＧＰをかけることが出来ます。</b></font><br>\n";
	print "<font size=\"2\"><b>獣オッズは、変動しますのでご了承ください。（最低　×２）</b></font><br>\n";
	print "<font size=\"2\"><b>かけたＧＰは、レース締切まで変更することも出来ます。</b></font><br>\n";
	print "<font size=\"2\"  color=#0000FF ><b>取り消したい場合は、0 ＧＰで再度登録してください。</b></font><br>\n";
	#print "<font size=\"2\"  color=#0000FF ><b>１獣 あたり、 100000 ＧＰまでが上限です。</b></font><br>\n";

	print "<font size=\"3\" color=#FF6600><b>●過去５回分のレース結果を表\示しています</b></font><br>\n";
	print "結果ハイライト(IE 4.0以上)<br>\n";

	#現在行われているレースのＩＤを取得します。
	SQL_CHK_3010_KEIBALACEIDALLORDERKEIBALACEID();
	if ($intRet eq 0){
	#レースは、行われていない

	}else{
	#レースが行われていた。

		$sthm = $sth;
		$r=0;
		$ref = $sthm->fetchrow_hashref();
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

			if ($r > 5){
				last;
			}

			#最大シーケンス番号を取得します。
		       	$KeibalaceID = $ref->{'KEIBALACEID'};
		       	$Keibanam = $ref->{'KEIBANAM'};

			$PistrNUMTOANGO=$KeibalaceID;
			COV_NUMTOANGO();
			$AOderID=$PistrNUMTOANGO;

			print "<a href=\"$PCCGINAME_00?yID=$sec$mon&o=$AOderID&SC=GN&x=$sec\"  target=\"_blank\"><font size=2>\n";
			print "$Keibanam /\n";
			print "</font></a>\n";

		}
	}

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();


}
1;

