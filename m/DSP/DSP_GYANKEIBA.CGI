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
sub DSP_GYANKEIBA {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

#	if (($Trktim >= '11:59:00' and $Trktim <= '12:00:00') or ($Trktim >= '14:59:00' and $Trktim <= '15:00:00') or ($Trktim >= '17:59:00' and $Trktim <= '18:00:00') or ($Trktim >= '20:59:00' and $Trktim <= '21:00:00') or ($Trktim >= '22:59:00' and $Trktim <= '23:00:00') ){
#		$InputErrMsg1 = "出走１分前です。今回のレースは締め切られました。現在は、レースの準備をしています。<br>現在は、レースへの参加、または取り消しすることができません。";
#	}

#$GpMax=500000;
$GpMax=1000000;
	if($Regkbn eq $PCREGKBNID_01){
#		$GpMax=5000;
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



	#かけたＧＰの合計を計算する
	$r=0;
	$Umagpsum=0;
	while(1){
		$r++;

		if ($r > 16  ){
			last;
		}
		@Fields = ('UMAGP'.$r);
		foreach (@Fields) {
		$Umagp = $in{$_};
		}

		if ( $Umagp =~ /[^0-9]/ ) {
		#}else{
			$InputErrMsg1 = "あなたのかけるＧＰを半角数字で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}

		if ( $Umagp < 0 ) {
			$InputErrMsg1 = "あなたのかけるＧＰを 0 以上で入力してください。";
			DSP_INPUTERRMSG();
			exit;
		}


		#if ( $Umagp > 100000 ) {
		#	$InputErrMsg1 = "あなたのかけるＧＰを 100000 以下で入力してください。";
		#	DSP_INPUTERRMSG();
		#	exit;
		#}

		$Umagpsum = $Umagpsum + $Umagp;

	}

	if ( $Umagpsum > $GpSeigen ) {
		$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $GpSeigen を超えています。<br>";
		$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
		DSP_INPUTERRMSG();
	}


	if ( $Umagpsum > $GpMax ) {
		$InputErrMsg1 = "あなたのかけるＧＰの合計が、 $GpMax を超えています。<br>";
		$InputErrMsg2 = "あなたのかけるＧＰの確認をしてください。";
		DSP_INPUTERRMSG();
	}



	$r=0;
	$Umagpsum=0;
	while(1){
		$r++;

		if ($r > 16  ){
			last;
		}



		@Fields = ('UMAGP'.$r);
		foreach (@Fields) {
		$Umagp = $in{$_};
		}

		@Fields = ('UMAID'.$r);
		foreach (@Fields) {
		$UmaID = $in{$_};
		}

		if (length($UmaID) eq 0){
			$UmaID=0;
		}

		$Umagpsum = $Umagpsum + $Umagp;

		#一旦自分がかけたＧＰを初期化します。
		$PistrKEIBALACEID = $KeibalaceID;
		$PistrUMAID = $UmaID;
		$PistrMEMBID = $MembID;
		SQL_DEL_3040_KEIBALACEID();

##$Logsql=$query."* $UmaID *";

		#かけたＧＰが、1以上の場合のみ追加します。
		if ( $Umagp > 0 ) {

			$Umakitaigp = $Umagp;

			#追加します。
			SQL_INS_3040_KEIBALACEIDUMAID();

		}


	}


	#実際に、ＧＰの増減を行うのは、レース結果の作成時のみ
	#ここでは、まだＧＰの増減をしてはならない。
	#ＧＰをプールするという概念。



	print "Content-type: text/html\n\n";

##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();



#	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";

#	print "        <tr> \n";
#	print "          <td width=\"50%\">\n";

##今回分のレースを表示します。
#	print "<br>\n";
#	print "<br>\n";
#	print "       <table border=0  bgcolor=#FFFFFF bordercolor=#FF6600 align=\"center\" height=\"10\" >\n";

#	print "        <tr> \n";
#	print "          <td width=\"50%\" bgcolor=#FF6600>\n";
	print "<font size=\"3\" color=#FF6600><b>●今回のレースで、あなたのかけたＧＰは、次のとおりです。</b></font><br>\n";
#	print "          </td>\n";
#	print "        </tr> \n";
#	print "        <tr> \n";
#	print "          <td width=\"50%\">\n";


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


		#print "<font size=\"2\"  color=#0000FF ><b>１獣 あたり、 100000 ＧＰまでが上限です。</b></font><br>\n";

		print "<font size=\"3\"><b>$THname 様は、最大ＧＰ（合計）で、<br><font color=#0000FF> $GpSeigen ＧＰまで </font> かけることが出来ます。</b></font><br>\n";
		print "<font size=\"2\"  color=#0000FF ><b>かけた合計のＧＰが $GpSeigen ＧＰを超えないようにしてくださいね。</b></font><br>\n";



		print "       <table border=1  bgcolor=#FFFFFF bordercolor=#9999FF width=600 >\n";
		print "        <tr> \n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>獣名称</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>実績勝ち数</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>獣タイプ</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>獣体調</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>獣脚力</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
		print "  <font color=#FFFFFF>獣オッズ</font>\n";
		print "          </td>\n";
		print "          <td  bgcolor=#9999FF > \n";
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
			print "  $Umakitaigp \n";
			print "   ＧＰ かける。\n";
			print "          </td>\n";


		}

		print "        </tr>\n";
		print "      </table>\n";

		print "      </center>\n";

		print "      <br>\n";



	}

#	print "          </td>\n";
#	print "        </tr>\n";
#	print "       </table>\n";

	print "<font size=\"3\"><b>それでは、レース結果までお楽しみに・・・しばらくお待ちください。</b></font><br><br>\n";
	print "<font size=\"3\"><b>レース結果は、$THname 様の <br> $Email のアドレスへ通知されます。</b></font><br>\n";
	print "<font size=\"3\"><b>また、ユーザールームからも最大で過去５回までのレース結果を確認できます。</b></font><br>\n";


#	print "          </td>\n";
#	print "        </tr>\n";


#	print "       </table>\n";


#	print "</center>\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center>\n";
	print "                        このページは、このまま閉じてください。\n";
#	print "<br>\n";
#	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	print ">\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();


}
1;

