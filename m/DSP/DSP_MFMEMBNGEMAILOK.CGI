#!/usr/local/bin/perl
##########################################
#  メール一斉発信  2000.04.17
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBNGEMAILOK {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();



	 $| = 1;

	$rr=8;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		$YImagefile='warau';
	}elsif ($RndmsgID eq 1 ){
	#ごきげんななめ
		$YImagefile='karuibyoki';
	}elsif ($RndmsgID eq 2 ){
	#超ごきげんななめ
		$YImagefile='omoibyoki';
	}elsif ($RndmsgID eq 3 ){
	#ショック
		$YImagefile='syock';
	}elsif ($RndmsgID eq 4 ){
	#永眠
		$YImagefile='eimin';

	}elsif ($RndmsgID eq 5 ){
	#えさ
		$YImagefile='syokujimati';
	}else{
	#しらふ
		$YImagefile='';
	}



	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	require "$PCMOJPATH/MAIL/MAIL_HTMLBATMAIL.CGI";





	$TOMembID='';


	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';


		$Sinkiflg=1;


	}else{
	#２回目の新規登録

	#ネットコネクションに、変更という概念はない。
	



		#過去のネットコネクション者のハンドル名一覧を表示します。
		$PistrODERID=$OderID;
		SQL_CHK_6080_ODERID();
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

			$TOMembID='';
		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#相手ののアドレスを抜き取るためのID
	        	$TOMembID = $ref->{'MEMBID'};

		}



		$Vmail = '';
		$ZNg='';
		$PistrODERID=$OderID;
		SQL_CHK_6081_ODERID();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Vmail = $ref->{'MELMAGX'};
			$ZNg .="$Vmail\n";
		}


	}


	#自分の情報の一部を添付します。
	#このとき、メンバーIDは暗号化します。
	#明かすのは、ハンドル名のみ
	$PistrMEMBID=$MembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ユーザー該当なし

	}else{


		$ref = $sth->fetchrow_hashref();

        	$FROMMEmail = $ref->{'EMAIL'};
        	$FROMMHname = $ref->{'HNAME'};

		#ここで、匿名希望の場合は、ハンドル名を明かしてはいけない。



	}




	$PistrMEMBID=$TOMembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ユーザー該当なし

	}else{


		$ref = $sth->fetchrow_hashref();

        	$MEmail = $ref->{'EMAIL'};
        	$MHname = $ref->{'HNAME'};

		#ここで、匿名希望の場合は、ハンドル名を明かしてはいけない。



	}


	#このオーダーのメール交換総数を更新します。
	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	SQL_CHK_6080_ODERID();
	if ($intRet eq 0){
	#ユーザー該当なし

		#致命的なエラー
		$InputErrMsg1 = "このネットコネクション募集は削除されました。";
		DSP_INPUTERRMSG();


	}else{


	}





	$PistrTAGSTR = $MHname;
	COV_TAGSTR();
	$TMHname=$PistrTAGSTR;

	$PistrTAGSTR = $FROMMHname;
	COV_TAGSTR();
	$TFROMMHname=$PistrTAGSTR;


	#ＶＣＯＮのメンバーＩＤをセット
	$ReqmembID = $TOMembID;

	#さらに、ＶＣＯＮのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;


	#送信元ＶＣＯＮのメンバーＩＤをセット
	$AMembID = $MembID;

	#さらに、ＶＣＯＮのメンバーＩＤの先頭０をカットします。
	$AMembID=$AMembID+0;

	$PistrNUMTOANGO=$AMembID;
	COV_NUMTOANGO();
	$AMembID=$PistrNUMTOANGO;


	#オーダーＩＤをセット
	$AOderID = $OderID;

	#さらに、ＶＣＯＮのメンバーＩＤの先頭０をカットします。
	$AOderID=$AOderID+0;

	$PistrNUMTOANGO=$AOderID;
	COV_NUMTOANGO();
	$AOderID=$PistrNUMTOANGO;




	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.Action.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=Action >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	#print "$Mailtitle: $Mailfrom:  <br>\n";
	print "$Mailtitle:   <br>\n";
	##print "$MEmail,$MHname<br>\n";

#Fromアドレスを設定しなおします。
#そのまま変身してエラーにするため

$Mailfrom='VirtualConnection_NetConnection<>';

	#テキスト形式


#さらに、最後のフッターに、メッセージを付与します。
	$Mailbody .= "\n";
	$Mailbody .= "■■■■　ＶＣＯＮ・メールサービス　■■■■■■■■■■■■■■■■\n";
	$Mailbody .= " $now  「ルール違反通知」からのメールです・・・ \n";
	$Mailbody .= "\n";
	$Mailbody .= "$FROMMHname 様から 管理者へのメールです。\n";
	$Mailbody .= "\n";
	$Mailbody .= "「ルール違反」と思われる 登録者のハンドル名：\n";
	$Mailbody .= "$MHname\n";
	$Mailbody .= "「ルール違反」と思われる 登録者のメールアドレス：\n";
	$Mailbody .= "$MEmail\n";
	$Mailbody .= "\n";
	$Mailbody .= "「ルール違反」と思われる 募集No. $OderID\n";
	$Mailbody .= "「ルール違反」と思われる 募集件名：\n";
	$Mailbody .= "$Dmsubject\n";
	$Mailbody .= "\n";
	$Mailbody .= "「ルール違反」と思われる 募集内容：\n";
	$Mailbody .= "$ZNg\n";
	$Mailbody .= "\n";
	$Mailbody .= "■$FROMMHname 様からの、ルール違反の理由内容\n";
	$Mailbody .= "$Melmagx\n";
	$Mailbody .= "\n";
	$Mailbody .= "------------------------------------------------------------------------\n";
	$Mailbody .= "------------------------------------------------------------------------\n";
	$Mailbody .= "○「 $FROMMHname 様が通知しました。」\n";
	$Mailbody .= "発行元：Ai Net Makoto \n";
	$Mailbody .= "Home Pages： $PCHOME_10/  \n";
	$Mailbody .= "通知者のメールアドレス： mailto:$FROMMEmail\n";
	$Mailbody .= "\n";
	$Mailbody .= "■■■■■■■■■■■■■■■■■■■ Ai Net Makoto Mail Service ■■■■■■■\n";
	$Mailbody .= "\n";


	$MEmail=$PCEMAIL_R510;

	MAIL_BATMAIL();




	#print "$MEmail,$MHname<br>\n";
	#print "$MEmail,$MHname<br>\n";

	

	print "            <p align=\"center\"><font size=3 color=#0000FF><b>ご協力、大変ありがとうございます。</b></font></p>\n";
	print "            <p align=\"center\"><b><font size=\"3\">管理者へ「ルール違反」通知メール発信が、完了しました。</font></b></p>\n";
	print "            <p align=\"center\"><font size=3 color=#0000FF><b>管理者が、不適切であると認めた場合は、即座に削除されます。<b></font></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <div align=\"center\"></div>\n";
	print "              <center>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";
	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

