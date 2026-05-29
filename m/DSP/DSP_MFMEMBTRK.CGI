#!/usr/local/bin/perl
##########################################
#  ネットコネクション表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBTRK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();


	#前回のネットコネクションの内容初期化
	$ZMelmagx='';

	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';

		$AdrkenID = '';
		$NendaiID = '';
		$BrdID = '';
		$KoseiID = '';
		$SexID = '';


		$Sinkiflg=1;



	}else{
	#２回目の新規登録

	#ネットコネクションに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		#過去のネットコネクション者のハンドル名一覧を表示します。
		$PistrMEMBID=$MembID;
		SQL_CHK_6080_MEMBID();
		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;

	        	$OderID = '';
	        	$Odersts = '';
	        	$Dmsubject = '';
	        	$Dmcount = 0;

	        	$Nkyymd = '';
	        	$Nkytim = '';

			$AdrkenID = '';
			$NendaiID = '';
			$BrdID = '';
			$KoseiID = '';
			$SexID = '';

		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#本人のアドレスを抜き取るためのID
	        	$MembID = $ref->{'MEMBID'};

			$AdrkenID = $ref->{'ADRKENID'};
			$NendaiID = $ref->{'NENDAIID'};
			$BrdID = $ref->{'BRDID'};
			$KoseiID = $ref->{'KOSEIID'};
			$SexID = $ref->{'SEXID'};


		}


		$PistrTAGSTR = $Dmsubject;
		COV_TAGSTR();
		$TDmsubject=$PistrTAGSTR;


		#前回のネットコネクションの内容をい取得（ネットコネクション配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_6081_ODERID();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;



	}



	print "Content-type: text/html\n\n";



	#ヘッダ表示
	DSP_HEAD();



	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_MFMEMBTRKKAKU\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$JanruID\"  NAME=\"JANRUID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "        <p><font size=\"3\"><b>◆ ネットコネクション 募集登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "          <p><font size=\"2\">ネットコネクション 募集登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">また、メールアドレスを明かすことなく、メールの送受信が可能\です。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">お客様のプライバシーをお守りするシステムです。<br>\n";
	print "            </font></p>\n";
	print "          <p><font size=\"2\">このため、メール交換は、ネットコネクションメニューから行うようお願いいたします。<br>\n";
	print "            </font></p>\n";









	print "ネットコネクション 募集の内容を下記に入力お願いします  <br>\n";


#	print "          ネットコネクション 募集のジャンル は？<br>\n";
	#print "		 <hr>\n";

	print "              <table width=\"80%\" border=\"0\" > \n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" width=\"10%\" ><font size=\"2\" color=#FFFFFF>　ジャンル</font></td>\n";
	print "                  <td > \n";

	print "                    <select size=\"1\" name=\"JANRUID\">\n";
	SQL_CHK_6410_JANRUIDALLORDERJANRUID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SJanruID = $ref->{'JANRUID'};
        	$SJanrunam = $ref->{'JANRUNAM'};
		if ($SJanruID eq $AJanruID ) {
			print "        		<option value=$SJanruID selected>$SJanrunam</option>\n";
		}
		else {
			print "        		<option value=$SJanruID>$SJanrunam</option>\n";
		}
	}
	print "      </select>（求めている人は？・・・。）<br>\n";
	print "                  </td>\n";
	print "                </tr>\n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\" width=\"10%\" ><font size=\"2\" color=#FFFFFF>　件名</font></td>\n";
	print "                  <td > \n";


	print "                    <input type=\"text\" name=\"DMSUBJECT\" size=\"60\" value=\"$TDmsubject\"> \n";
	print "                      <font size=\"2\"> <br>ネットコネクション 募集のジャンル は？</font>\n";

	print "                  </td>\n";
	print "                </tr>\n";


	print "                <tr> \n";
	print "                  <td bgcolor=\"#9966FF\"  width=\"10%\" > \n";
	print "                    <p><font size=\"2\" color=#FFFFFF>   $Janrunam 募集の内容</font></p>\n";
	print "                  </td>\n";

	print "                  <td > <font size=\"2\"> \n";


	print "                    <textarea name=\"MELMAGX\" cols=\"80\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print "                      <font size=\"2\" color=#FFFFFF>（横全角35文字又は半角80文字で作成して下さい。１行ごとに改行してください。最後の行は改行しないで下さい。） </font><br>\n";
	print "             <font size=\"2\"><font size=\"2\" color=#FF0000>一行（８０文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";
	print "                     </font></td>\n";
	print "                </tr>\n";

	print "              </table> \n";

	#print "      <center>\n";
	#print "		 <hr>\n";
	#print "		 <font size=2>\n";
	#print "                        <b>以下は、あなたのプライバシーをお守りする設定です。<br><font color=#FF0000>（ $Janrunam 募集検索時に適用されます。）</font></b><br>  \n";
	#print "                        <b><font color=#0000FF>すべてのチェックに「いいえ」もしくは「未設定」を選択されると、<br> $Janrunam 募集検索の対象から外れますのでご注意ください。</font></b><br>  \n";
	#print "                        <b><font color=#0000FF>メールアドレスが公開されることは、ありませんのでご安心下さい。</font></b><br>  \n";
	#print "		 </font>\n";
	#print "      </center>\n";
	#print "		 <hr>\n";

##公開、非公開は変更できません。


##性別もそのつど変更できるようにテーブルに持ちます

	print "              <table width=\"80%\" border=\"0\" > \n";

	print "                <tr> \n";
	print "                  <td>\n";

	print "          あなたの性別は？\n";
	print "                  </td>\n";
	print "                  <td>\n";
	print "                    <select size=\"1\" name=\"SEXID\">\n";
	print "        		<option value=100 selected>未公開</option>\n";
	SQL_CHK_6310_SEXIDALLORDERSEXID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SSexID = $ref->{'SEXID'};
        	$SSexnam = $ref->{'SEXNAM'};
		if ($SSexID eq $SexID ) {
			print "        		<option value=$SSexID selected>$SSexnam</option>\n";
		}
		else {
			print "        		<option value=$SSexID>$SSexnam</option>\n";
		}
	}
	#print "      </select>（どうなんだろう・・・。）<br><font size=2 color=#FF0000>※公開したくない場合は「未公開」を選択。</font><br>\n";
	print "      </select>（どうなんだろう・・・。）<br>\n";
	#print "		 <hr>\n";

	print "                  </td>\n";
	print "                </tr> \n";
	print "                <tr> \n";
	print "                  <td>\n";

	print "          あなたのお住まいの地域は？\n";
	print "                  </td>\n";
	print "                  <td>\n";
	print "                    <select size=\"1\" name=\"ADRKENID\">\n";
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		if ($SAdrkenID eq $AdrkenID ) {
			print "        		<option value=$SAdrkenID selected>$SAdrkennam</option>\n";
		}
		else {
			print "        		<option value=$SAdrkenID>$SAdrkennam</option>\n";
		}
	}
	#print "      </select>（近くの人っているかな・・・。）<br><font size=2 color=#FF0000>※公開したくない場合は「未公開」を選択。</font><br>\n";
	print "      </select>（近くの人っているかな・・・。）<br>\n";
	#print "		 <hr>\n";

	print "                  </td>\n";
	print "                </tr> \n";
	print "                <tr> \n";
	print "                  <td>\n";

	print "          あなたの年代は？\n";
	print "                  </td>\n";
	print "                  <td>\n";
	print "                    <select size=\"1\" name=\"NENDAIID\">\n";
	SQL_CHK_6250_NENDAIIDALLORDERNENDAIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SNendaiID = $ref->{'NENDAIID'};
        	$SNendainam = $ref->{'NENDAINAM'};
		if ($SNendaiID eq $NendaiID ) {
			print "        		<option value=$SNendaiID selected>$SNendainam</option>\n";
		}
		else {
			print "        		<option value=$SNendaiID>$SNendainam</option>\n";
		}
	}
	#print "      </select>（同じ年代の人って話が合うよね・・・）<br><font size=2 color=#FF0000>※公開したくない場合は「未公開」を選択。</font><br>\n";
	print "      </select>（同じ年代の人って話が合うよね・・・）<br>\n";
	#print "		 <hr>\n";

	print "                  </td>\n";
	print "                </tr> \n";
	print "                <tr> \n";
	print "                  <td>\n";

	print "          あなたの血液型は？\n";
	print "                  </td>\n";
	print "                  <td>\n";
	print "                    <select size=\"1\" name=\"BRDID\">\n";
	SQL_CHK_6320_BRDIDALLORDERBRDID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SBrdID = $ref->{'BRDID'};
        	$SBrdnam = $ref->{'BRDNAM'};
		if ($SBrdID eq $BrdID ) {
			print "        		<option value=$SBrdID selected>$SBrdnam</option>\n";
		}
		else {
			print "        		<option value=$SBrdID>$SBrdnam</option>\n";
		}
	}
	#print "      </select>（血液型って不思議なもの秘めてるのかな・・・）<br><font size=2 color=#FF0000>※公開したくない場合は「未公開」を選択。</font><br>\n";
	print "      </select>（血液型って不思議なもの秘めてるのかな・・・）<br>\n";
	#print "		 <hr>\n";

	print "                  </td>\n";
	print "                </tr> \n";
	print "                <tr> \n";
	print "                  <td>\n";

	print "          あなたの性格のアピールポイントは？\n";
	print "                  </td>\n";
	print "                  <td>\n";
	print "                    <select size=\"1\" name=\"KOSEIID\">\n";
	SQL_CHK_6260_KOSEIIDALLORDERKOSEIID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SKoseiID = $ref->{'KOSEIID'};
        	$SKoseinam = $ref->{'KOSEINAM'};
		if ($SKoseiID eq $KoseiID ) {
			print "        		<option value=$SKoseiID selected>$SKoseinam</option>\n";
		}
		else {
			print "        		<option value=$SKoseiID>$SKoseinam</option>\n";
		}
	}
	#print "      </select>（あなたの相性にぴったりの人が見つかるといいな・・・）<br><font size=2 color=#FF0000>※公開したくない場合は「未公開」を選択。</font><br>\n";
	print "      </select>（あなたの相性にぴったりの人が見つかるといいな・・・）<br>\n";
	#print "		 <hr>\n";

	print "                  </td>\n";
	print "                </tr> \n";
	print "              </table> \n";

	print "              <center>\n";

	print "                        <input type=\"submit\" name=\"Submitm\" value=\"新規登録\" >\n";
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "              </center>\n";

	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

