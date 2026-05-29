#!/usr/local/bin/perl
##########################################
#  ネットコネクションルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBTRKROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	print "<center><img border=0 src=$PCIMAGFILE/netcon.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	print "<br>\n";
	print "\n";
	print "          <p><font size=\"2\" color=#FF0000>最新の状態にするためには、ブラウザの「更新」ボタン、もしくは「再読み込み」ボタンを押してください。<br>\n";
	print "            </font></p>\n";

	#print "<font size=2 color=#FF0000>出会い系サービスが、問題となっており</font><br>\n";
	#print "<font size=2 color=#FF0000>世論の影響を少なからず受けており、当サービスでは効果的なプロモーション等を行えないコーナーとなり、</font><br>\n";
	print "<font size=2 color=#FF0000>VCONのコンテンツには相応しくないという観点から、ネットコネクションのサービスは、2003/11/末日で終了する運びとなりました。</font><br>\n";
	print "<font size=2 color=#FF0000>大変申\し訳ありません。予\め御了承ください。</font><br>\n";

	#print "<center>\n";
	#print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBKENSAKROOM&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=3>メールのお友達を 検索する</font></a>\n";
	#print "    　</center>\n";

	print "<center>\n";
	print "<font size=3>メールのお友達を 検索する※停止</font>\n";
	print "    　</center>\n";



#過去のネットコネクション者のハンドル名一覧を表示します。
	$PistrMEMBID=$MembID;
	SQL_CHK_6082_ODERIDMEMBIDLINKFROM();
	$sthu = $sth;
	if ($intRet eq 0){
	#ユーザー該当なし


		print "            <p>あなたとネットコネクションしてる方はありません。</p>\n";

#		print "※ 初めての方へ・・・<br> \n";
#		print "人を探しておられる方の検索をしてみましょう。<br> \n";
#		print "検索は、上記の メールのお友達を 検索する から行うことが出来ます。<br> \n";
#		print "ネットコネクションでは、あなたのメールアカウントへメールを送信してきます。<br> \n";
#		print "ただし、相手に、あなたのメールアドレスが、わかることはありません。<br> \n";
#		print "メールアドレスを明かすことなく、人と人をオンラインでつなぐサービスです。<br> \n";
#		print "<br> \n";


	}else{

		print "            <p>あなたとのネットコネクションは以下の方です。</p>\n";
		print "            <p><font size=2>No.は、「募集登録No」です。<br>\n";
		print "            No.をクリックすると、ネットコネクション募集の詳細情報を確認できます。<br>\n";
		print "            メールを送りたい方のハンドル名をクリックすると、メール送信フォームが表\示されます。</font></p>\n";

		print "<table border=1  bgcolor=#FFFFFF bordercolor=#9966FF > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>No. </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>最終交換日付 </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>相手のハンドル名 </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>メール回数 </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>受信を拒否する</font>\n";
		print " </td> \n";
		print " </tr> \n";


		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			$KHNMembID = $ref->{'KHNMEMBID'};
			$TOSMembID = $ref->{'TOSMEMBID'};


			if ($KHNMembID eq $MembID){
			#本人の場合は、相手のメンバーＩＤを参照する
				$TOMembID = $TOSMembID;
			}else{
			#本人でない場合は、自分のメンバーＩＤを参照する
				$TOMembID = $KHNMembID;
			}

			

			##本人のアドレスを抜き取るためのID
	        	#$TOMembID = $ref->{'MEMBID'};

			$PistrMEMBID=$TOMembID;
			SQL_CHK_6010_MEMBIDALLSTS();
			if ($intRet eq 0){
			#ユーザー該当なし

			}else{
				$ref = $sth->fetchrow_hashref();

		        	$Email = $ref->{'EMAIL'};
		        	$Hname = $ref->{'HNAME'};
		        	$Membsts = $ref->{'MEMBSTS'};

			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hname;
			COV_TRIMSTR();
			$Hname=$PistrTRIMSTR;




			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;


			#ＶＣＯＮのメンバーＩＤをセット
			$ReqmembID = $TOMembID;

			#さらに、ＶＣＯＮのメンバーＩＤの先頭０をカットします。
			$ReqmembID=$ReqmembID+0;

			$PistrNUMTOANGO=$ReqmembID;
			COV_NUMTOANGO();
			$AReqmembID=$PistrNUMTOANGO;



			#ここで一旦、ログインできるか確認する
			#引数に値をセット
			$PistrMEMBID = $TOMembID;		  
			#メンバーＩＤのチェック
			SQL_CHK_6010_MEMBIDALLSTS();

			if ($intRet eq 0){
			#無視

		        	$TOEmail = '';
		        	$TOHname = '';
		        	$TOPass = '';
		        	$TOYbnno = '';
		        	$TOGp = '';
		        	$TOVp = '';
		        	$TOSexID = '';
		        	$TOHemail = '';
		        	$TOBirthdaynen = '';
		        	$TOMonthID = '';
		        	$TODayID = '';
		        	$TOSyokuID = '';
		        	$TOJyukyoID = '';
		        	$TOAdrkenID = '';
		        	$TOOyamembID = '';


			       	$TOImode = '';

			}else{
			#新規追加する

				$ref = $sth->fetchrow_hashref();
		        	$TOEmail = $ref->{'EMAIL'};
		        	$TOHname = $ref->{'HNAME'};
		        	$TOPass = $ref->{'PASS'};
		        	$TOYbnno = $ref->{'YBNNO'};
		        	$TOGp = $ref->{'GP'};
		        	$TOVp = $ref->{'VP'};
		        	$TOSexID = $ref->{'SEXID'};
		        	$TOHemail = $ref->{'HEMAIL'};
		        	$TOBirthdaynen = $ref->{'BIRTHDAYNEN'};
		        	$TOMonthID = $ref->{'MONTHID'};
		        	$TODayID = $ref->{'DAYID'};
		        	$TOSyokuID = $ref->{'SYOKUID'};
		        	$TOJyukyoID = $ref->{'JYUKYOID'};
		        	$TOAdrkenID = $ref->{'ADRKENID'};
		        	$TOOyamembID = $ref->{'OYAMEMBID'};


			       	$TOImode = $ref->{'IMODE'};

			}


			print " <tr> \n";
			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKDTL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$OderID</a>\n";
			print " </td> \n";
			print " <td> \n";
			print " $Nkyymd $Nkytim \n";
			print " </td> \n";
			print " <td> \n";

			if ($TOImode eq $PCKANKYO_10){
			#i-mode
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTOISDEMAIL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&AC=$AReqmembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$THname </a>\n";
			}else{
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTOEMAIL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&AC=$AReqmembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$THname </a>\n";
			}

			print " </td> \n";
			print " <td> \n";
			print " $Dmcount 回 \n";
			print " </td> \n";
			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKDEL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&AC=$AReqmembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font color=#FF0000>この人からのメールを拒否 </font></a>\n";
			print " </td> \n";
			print " </tr> \n";


		}

		print "</table> \n";

	}






	#print "<hr>\n";




#過去のネットコネクション者のハンドル名一覧を表示します。
	$PistrMEMBID=$MembID;
	SQL_CHK_6080_MEMBID();
	$sthu = $sth;
	$OderID='';
	if ($intRet eq 0){
	#ユーザー該当なし


		print "            <p>あなたが募集したネットコネクション登録はありません。</p>\n";


#		print "※ 初めての方へ・・・<br> \n";
#		print "まずは、ネットコネクションの募集をしてみましょう。<br> \n";
#		print "登録は、下記の 新しい件名で募集の登録をする から行うことが出来ます。<br> \n";

	}else{

		print "            <p>あなたが募集したネットコネクション登録は以下の内容です。</p>\n";
		print "            <p><font size=2 >この募集を完全削除とは、その件名に対するネットコネクション募集内容を削除いたします。<br>\n";
		print "            この募集を完全削除を行ったものは、ネットコネクション検索に表\示されなくなります。<br>\n";
		print "            この募集を完全削除を行うと、その<font color=#FF0000>件名に対する メールのお友達 も同時に削除</font>されます。</font></p>\n";
		print "            <p><font size=2 >募集のみクローズを行ったものは、ネットコネクション検索に表\示されなくなります。<br>\n";
		print "            募集のみクローズを行うと、その<font color=#FF0000>件名に対する メールのお友達 は保持</font>されますが、<br>\n";
		print "            <font color=#FF0000>「この人からのメールを拒否」にしている メールのお友達 は削除</font>されます。</font></p>\n";

		##print "<p><font size=3 ><font color=#0000FF><b>$THname</b></font>様のメールのお友達募集！！</font></p>\n";

		print "<table border=1  bgcolor=#FFFFFF bordercolor=#9966FF > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>No. </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>登録日付 </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>件名 </font>\n";
		print " </td> \n";
		#print " <td align=center bgcolor=#9966FF> \n";
		#print " <font color=#FFFFFF>ハンドル名 </font>\n";
		#print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>完全削除 </font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font color=#FFFFFF>募集削除 </font>\n";
		print " </td> \n";
		print " </tr> \n";


		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#本人のアドレスを抜き取るためのID
	        	$MembID = $ref->{'MEMBID'};

			$PistrMEMBID=$MembID;
			SQL_CHK_6010_MEMBIDALLSTS();
			if ($intRet eq 0){
			#ユーザー該当なし

			}else{
				$ref = $sth->fetchrow_hashref();

		        	$Email = $ref->{'EMAIL'};
		        	$Hname = $ref->{'HNAME'};
		        	$Membsts = $ref->{'MEMBSTS'};

			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hname;
			COV_TRIMSTR();
			$Hname=$PistrTRIMSTR;




			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;



			print " <tr> \n";
			print " <td> \n";
			print " <font size=2>$OderID </font>\n";
			print " </td> \n";
			print " <td> \n";
			print " <font size=2>$Nkyymd $Nkytim </font>\n";
			print " </td> \n";
			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKDTL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=2>$TDmsubject </font></a>\n";
			print " </td> \n";
			#print " <td> \n";
			#print " $THname \n";
			#print " </td> \n";
			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKFROMDEL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&AC=$AReqmembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=2 color=#FF0000>この募集を完全削除 </font></a>\n";
			print " </td> \n";
			print " <td> \n";
		
			if ($Odersts eq $PCODERSTS_60){
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKFROMKENDEL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&AC=$AReqmembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=2 color=#0000FF>募集のみクローズ </font></a>\n";
			}else{
				print " <font size=2 color=#0000FF>クローズ済み </font>\n";
			}
			print " </td> \n";
			print " </tr> \n";


		}

		print "</table> \n";

	}








	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";
	print "<p align=center>　</p>\n";
#	print "<center>\n";
#	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRK&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=3>新しい件名で募集の登録をする</font></a>\n";
#	print "</center>\n";

	print "<center>\n";
	print "<font size=3>新しい件名で募集の登録をする※停止</font>\n";
	print "</center>\n";

	print "              <center>\n";
	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";


	print "	</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

