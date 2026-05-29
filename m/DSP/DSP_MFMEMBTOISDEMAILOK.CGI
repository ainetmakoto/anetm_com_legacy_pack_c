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
sub DSP_MFMEMBTOISDEMAILOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();


	$TOMembID=$AC;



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





	################$TOMembID='';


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

			########$TOMembID='';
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
	        	$ODRMembID = $ref->{'MEMBID'};

		}



	}


	$PistrTRIMSTR = $TOMembID;
	COV_TRIMSTR();
	$TOMembID = $PistrTRIMSTR;


#	if ( $TOMembID =~ /[^0-9]/ ) {
	if ( length($TOMembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (length($TOMembID) eq 0){
		}else{


			$PistrANGOTONUM=$TOMembID;
			COV_ANGOTONUM();
			$ATOMembID=$PistrANGOTONUM;


			#さらに、ＶＣＯＮユーザーIDの先頭に、０ずめして１０桁にします。
			$TOMembID=$ATOMembID;
			$TOMembID = substr($TOMembID + 10000000000,1,10);

		}

	}



	$PistrMEMBID=$TOMembID;
	SQL_CHK_6010_MEMBIDALLSTS();
	if ($intRet eq 0){
	#ユーザー該当なし

	}else{


		$ref = $sth->fetchrow_hashref();

        	$MEmail = $ref->{'EMAIL'};
        	$MHname = $ref->{'HNAME'};
        	$MImode = $ref->{'IMODE'};

		#ここで、匿名希望の場合は、ハンドル名を明かしてはいけない。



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

		$ref = $sth->fetchrow_hashref();

		#交換回数の総数を更新します。
        	$Dmcount = $ref->{'DMCOUNT'};
        	$Odersts = $ref->{'ODERSTS'};

		$AdrkenID = $ref->{'ADRKENID'};
		$NendaiID = $ref->{'NENDAIID'};
		$BrdID = $ref->{'BRDID'};
		$KoseiID = $ref->{'KOSEIID'};


        	$Dmcount = $Dmcount + 1 ;

		$PistrSINGQSTR2 = $Dmsubject;
		COV_SINGQSTR2();
		$Dmsubject=$PistrSINGQSTR2;

		
		SQL_UPD_6080_ODERID();

	}




	#ネットコネクションに登録します。
	$PistrODERID=$OderID;
	#$PistrMEMBID=$TOMembID;
	$PistrMEMBID=$MembID;


	if ($ODRMembID eq $TOMembID){
	#本人の場合は、相手のメンバーＩＤを参照する
		$PistrMEMBID=$MembID;
	}else{
	#本人でない場合は、自分のメンバーＩＤを参照する
		$PistrMEMBID=$TOMembID;
	}

	SQL_CHK_6082_ODERIDMEMBID();
	if ($intRet eq 0){
	#ユーザー該当なし


##		#退避
##		$WMembID=$MembID;
##
##		$MembID=$TOMembID;

		#ネットコネクションとして登録します。
		$Odersts=$PCMEMBSTS_10;
		$Dmcount=1;
		SQL_INS_6082_ODERIDMEMBID();

##		#復元
##		$MembID=$WMembID;


	}else{
		$ref = $sth->fetchrow_hashref();

        	$Dmcount = $ref->{'DMCOUNT'};
        	$Odersts = $ref->{'ODERSTS'};
        	$Dmcount = $Dmcount + 1 ;
		if ($Odersts eq $PCMEMBSTS_30){
##お断り状態です。
			$InputErrMsg1 = "このネットコネクション募集は削除されました。";
			DSP_INPUTERRMSG();


		}

##		#退避
##		$WMembID=$MembID;
##
##		$MembID=$TOMembID;
		
		SQL_UPD_6082_ODERIDMEMBID();

##		#復元
##		$MembID=$WMembID;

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


	print "<html>\n";
	print "<head>\n";
	print "<title>ネットコネクション 交換メール発信完了</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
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
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=Action >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=ODERID value=\"$OderID\" >\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif width=109 height=109 >\n";
	#print "$Mailtitle: $Mailfrom:  <br>\n";
	print "$Mailtitle:   <br>\n";
	##print "$MEmail,$MHname<br>\n";

#Fromアドレスを設定しなおします。
#そのまま変身してエラーにするため

$Mailfrom='VirtualConnection_NetConnection<>';


	#相手がＰＣ環境であれば、２通配送する必要なし
	if ($MImode eq $PCKANKYO_10){		

		$Mailbody = "\n";
		$Mailbody .= "============\n";
		$Mailbody .= "$FROMMHname 様から $MHname様へのメールです。\n";
		$Mailbody .= "$Melmagx\n";


		MAIL_BATMAIL();

	#さらに、２通目に、メッセージを付与します。
		$Mailbody = "\n";
		$Mailbody .= "先程のメールは\n";
		$Mailbody .= "$FROMMHname 様から $MHname様へのメールです。\n";
		$Mailbody .= "------------\n";
		$Mailbody .= "$FROMMHname 様へ返信する場合は、下記URLをクリック。\n";
		$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=ITET&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
		$Mailbody .= "「メールの返信ボタン」で返信されましても、相手にメールが配信できません。\n";
		$Mailbody .= "------------\n";
		$Mailbody .= "$FROMMHname 様からのメールを拒否したい場合は、下記URLをクリック。\n";
		$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=ITED&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
		$Mailbody .= "------------\n";
		$Mailbody .= "$MHname 様のネットコネクション\n";
		$Mailbody .= "発行元：Ai Net Makoto \n";
		$Mailbody .= "\n";

		MAIL_BATMAIL();


	}else{

		if ($MailtypeID eq $PCEMAILTYPEID_110){
		#テキスト形式

			$Mailbody .= "$Melmagx\n";

	#さらに、最後のフッターに、メッセージを付与します。
			$Mailbody .= "\n";
			$Mailbody .= "========================================================================\n";
			$Mailbody .= "========================================================================\n";
			$Mailbody .= "\n";
			$Mailbody .= "■■■■　ＶＣＯＮ・メールサービス　■■■■■■■■■■■■■■■■\n";
			$Mailbody .= " $now  あなたのお友達からのメールです・・・ \n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様から $MHname様へのメールです。\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "\n";
			$Mailbody .= "【返信する場合は・・・】\n";
			$Mailbody .= "\n";
			$Mailbody .= "お客様のメールアドレスを明かすことなく、送信できます。\n";
			$Mailbody .= "お客様のプライバシーを第一に、お守りすることをお約束します。\n";
			$Mailbody .= "また、メールの内容は、一切保持いたしませんのでご安心下さい。\n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様へ返信する場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=TET&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
			$Mailbody .= "\n";
			$Mailbody .= "「メールの返信ボタン」で返信されましても、相手にメールが配信できません。\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "\n";
			$Mailbody .= "【メールを拒否したい場合は・・・】\n";
			$Mailbody .= "\n";
			$Mailbody .= "この方からのメールを受け取りたくない場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "ストーカーおよびそれに伴う犯罪を防止し、お客様が安全で快適にサービスを\n";
			$Mailbody .= "ご利用していただける環境をサポートいたします。\n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様からのメールを拒否したい場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=TED&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
			$Mailbody .= "\n";
			$Mailbody .= "\n";
			#$Mailbody .= "------------------------------------------------------------------------\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "【お友達に紹介する・・・】\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "お友達を紹介すると、Ｒｅｑがさらにゲットできます。\n";
			#$Mailbody .= "ぜひ、この機会にあなたのお友達をご紹介してください。\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "お友達を紹介したい場合は、下記URLをクリックしてください。\n";
			#$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			#$Mailbody .= "※準備中です。\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "○「 $MHname 様のＶＣＯＮ  ネットコネクション」\n";
			$Mailbody .= "発行元：Ai Net Makoto \n";
			$Mailbody .= "Home Pages： $PCHOME_10/  \n";
			$Mailbody .= "お問い合わせは： mailto:$PCEMAIL_R510\n";
			$Mailbody .= "\n";
			$Mailbody .= "■■■■■■■■■■■■■■■■■■■ Ai Net Makoto Mail Service ■■■■■■■\n";
			$Mailbody .= "\n";


			MAIL_BATMAIL();

		}elsif ($MailtypeID eq $PCEMAILTYPEID_120){
		#ＨＴＭＬ形式

			$Mailbody .= "$Melmagx<br>\n";

	#さらに、最後のフッターに、メッセージを付与します。
			$Mailbody .= "<br>\n";
			$Mailbody .= "========================================================================<br>\n";
			$Mailbody .= "========================================================================<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "■■■■　ＶＣＯＮ・メールサービス　■■■■■■■■■■■■■■■■<br>\n";
			$Mailbody .= " $now  あなたのお友達からのメールです・・・ <br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "$TFROMMHname 様から $TMHname様へのメールです。<br>\n";
			$Mailbody .= "------------------------------------------------------------------------<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "【返信する場合は・・・】<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "お客様のメールアドレスを明かすことなく、送信できます。<br>\n";
			$Mailbody .= "お客様のプライバシーを第一に、お守りすることをお約束します。<br>\n";
			$Mailbody .= "また、メールの内容は、一切保持いたしませんのでご安心下さい。<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "$TFROMMHname 様へ返信する場合は、下記URLをクリックしてください。<br>\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓<br>\n";
			$Mailbody .= "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=TET&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\"  target=\"_blank\">返信する </a><br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "「メールの返信ボタン」で返信されましても、相手にメールが配信できません。<br>\n";
			$Mailbody .= "------------------------------------------------------------------------<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "【メールを拒否したい場合は・・・】<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "この方からのメールを受け取りたくない場合は、下記URLをクリックしてください。<br>\n";
			$Mailbody .= "ストーカーおよびそれに伴う犯罪を防止し、お客様が安全で快適にサービスを<br>\n";
			$Mailbody .= "ご利用していただける環境をサポートいたします。<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "$TFROMMHname 様からのメールを拒否したい場合は、下記URLをクリックしてください。<br>\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓<br>\n";
			$Mailbody .= "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=TED&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\"  target=\"_blank\">この人からのメールを拒否 </a><br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "<br>\n";
			#$Mailbody .= "------------------------------------------------------------------------<br>\n";
			#$Mailbody .= "<br>\n";
			#$Mailbody .= "【お友達に紹介する・・・】<br>\n";
			#$Mailbody .= "<br>\n";
			#$Mailbody .= "お友達を紹介すると、Ｒｅｑがさらにゲットできます。<br>\n";
			#$Mailbody .= "ぜひ、この機会にあなたのお友達をご紹介してください。<br>\n";
			#$Mailbody .= "<br>\n";
			#$Mailbody .= "お友達を紹介したい場合は、下記URLをクリックしてください。<br>\n";
			#$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓<br>\n";
			#$Mailbody .= "※準備中です。<br>\n";
			#$Mailbody .= "<br>\n";
			#$Mailbody .= "<br>\n";
			$Mailbody .= "------------------------------------------------------------------------<br>\n";
			$Mailbody .= "○「 $TMHname 様のＶＣＯＮ  ネットコネクション」<br>\n";
			$Mailbody .= "発行元：Ai Net Makoto <br>\n";
			$Mailbody .= "Home Pages： $PCHOME_10/  <br>\n";
			$Mailbody .= "お問い合わせは： mailto:$PCEMAIL_R510<br>\n";
			$Mailbody .= "<br>\n";
			$Mailbody .= "■■■■■■■■■■■■■■■■■■■ Ai Net Makoto Mail Service ■■■■■■■<br>\n";
			$Mailbody .= "<br>\n";

			MAIL_HTMLBATMAIL();


		}else{
		#テキスト形式にする
			$Mailbody .= "$Melmagx\n";


	#さらに、最後のフッターに、メッセージを付与します。
			$Mailbody .= "\n";
			$Mailbody .= "========================================================================\n";
			$Mailbody .= "========================================================================\n";
			$Mailbody .= "\n";
			$Mailbody .= "■■■■　ＶＣＯＮ・メールサービス　■■■■■■■■■■■■■■■■\n";
			$Mailbody .= " $now  あなたのお友達からのメールです・・・ \n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様から $MHname様へのメールです。\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "\n";
			$Mailbody .= "【返信する場合は・・・】\n";
			$Mailbody .= "\n";
			$Mailbody .= "お客様のメールアドレスを明かすことなく、送信できます。\n";
			$Mailbody .= "お客様のプライバシーを第一に、お守りすることをお約束します。\n";
			$Mailbody .= "また、メールの内容は、一切保持いたしませんのでご安心下さい。\n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様へ返信する場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=TET&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
			$Mailbody .= "\n";
			$Mailbody .= "「メールの返信ボタン」で返信されましても、相手にメールが配信できません。\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "\n";
			$Mailbody .= "【メールを拒否したい場合は・・・】\n";
			$Mailbody .= "\n";
			$Mailbody .= "この方からのメールを受け取りたくない場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "ストーカーおよびそれに伴う犯罪を防止し、お客様が安全で快適にサービスを\n";
			$Mailbody .= "ご利用していただける環境をサポートいたします。\n";
			$Mailbody .= "\n";
			$Mailbody .= "$FROMMHname 様からのメールを拒否したい場合は、下記URLをクリックしてください。\n";
			$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			$Mailbody .= "$PCSSL_20/$PCCGINAME_00?SC=TED&o=$AOderID&as=$AReqmembID&AC=$AMembID&x=$Dmcount\n";
			$Mailbody .= "\n";
			$Mailbody .= "\n";
			#$Mailbody .= "------------------------------------------------------------------------\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "【お友達に紹介する・・・】\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "お友達を紹介すると、Ｒｅｑがさらにゲットできます。\n";
			#$Mailbody .= "ぜひ、この機会にあなたのお友達をご紹介してください。\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "お友達を紹介したい場合は、下記URLをクリックしてください。\n";
			#$Mailbody .= "↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓\n";
			#$Mailbody .= "※準備中です。\n";
			#$Mailbody .= "\n";
			#$Mailbody .= "\n";
			$Mailbody .= "------------------------------------------------------------------------\n";
			$Mailbody .= "○「 $MHname 様のＶＣＯＮ  ネットコネクション」\n";
			$Mailbody .= "発行元：Ai Net Makoto \n";
			$Mailbody .= "Home Pages： $PCHOME_10/  \n";
			$Mailbody .= "お問い合わせは： mailto:$PCEMAIL_R510\n";
			$Mailbody .= "\n";
			$Mailbody .= "■■■■■■■■■■■■■■■■■■■ Ai Net Makoto Mail Service ■■■■■■■\n";
			$Mailbody .= "\n";

			MAIL_BATMAIL();

		}


	}






	#print "$MEmail,$MHname<br>\n";
	#print "$MEmail,$MHname<br>\n";

	

	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><b><font size=\"3\">ネットコネクション 交換メール発信が、完了しました。</font></b></p>\n";
	print "            <p align=\"center\"><font size=2 color=#0000FF>返事を楽しみに待っててね。</font></p>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <div align=\"center\"></div>\n";
	print "              <center>\n";

	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";
	print "            <p align=\"center\">　</p>\n";
	print "            <p align=\"center\"><font size=\"2\"><b>All rights reserved \@ Ai Net Makoto</b></font></p>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

