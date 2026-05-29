#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub ISDWA {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。
	DSP_IMODECHK();


#	$MonsyuID = substr($AC,0,14);
#	$MakmembID = substr($AC,14,8);



	#問題データチェック
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_8020_MONSYUIDMAKMEMBID();


	if ($intRet eq 0){

		$InputErrMsg1 = "問題集が登録されていません。";
		ISD_INPUTERRMSG();

	}


	$ref = $sth->fetchrow_hashref();
       	$Maxrec = $ref->{'MAXREC'};
       	$Monsyunam = $ref->{'MONSYUNAM'};
       	$MMAllpoint = $ref->{'ALLPOINT'};
       	$Gokakupoint = $ref->{'GOKAKUPOINT'};
       	$SecID = $ref->{'SECID'};



##この問題を解ける期間であるかどうかを調べます

##掲載開始日付で取得することとなりました。
	$StrymdsY=$year;
	$StrymdsM=$mon;
	$StrymdsM--;
	if ($StrymdsM<1){
		$StrymdsM=12;
		$StrymdsY--;
	}
	$StrymdsY=substr($StrymdsY+10000,1,4);
	$StrymdsM=substr($StrymdsM+100,1,2);

	$Strymds=$StrymdsY.$StrymdsM.'23';

	$PistrSTRYMDS=$Strymds;
	$PistrSTRYMD=$Trkymd;
	SQL_CHK_8020_STRYMDDESC20();
	$sthm = $sth;

	$r=0;
	$Errchk=0;
	if ($intRet eq 0){
	}else{
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;
			if ($r>5){
				##一致する問題が無かった
				$Errchk=1;

				last;
			}

	        	$ChkMonsyuID = $ref->{'MONSYUID'};
	        	$ChkMakmembID = $ref->{'MAKMEMBID'};

			##ひとつでも一致する問題があれば、許可

			if ($ChkMonsyuID eq $MonsyuID and $ChkMakmembID eq $MakmembID){
				last;
			}

		}
	}

	if ($Errchk eq 1){
		$InputErrMsg1 = "この問題はなくなりました。";
		ISD_INPUTERRMSG();
	}

	##月間３５問までが最大で解ける問題数
	#参加ポイントを加算する
	$PistrMEMBID=$MembID;
	SQL_CHK_8040_MEMBID();
	if ($intRet < 40){
	}else{

		$InputErrMsg1 = "すでに、月間で解ける問題数を超えています。翌月までお待ちください。";
		ISD_INPUTERRMSG();
	}





	#解答問題集を取得する
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_8010_MONSYUIDMAKMEMBID();



	if ($intRet eq 0){
		#ここでは、新規追加のみです。
		#すでに存在している場合は、更新することになります
		#この場合は、メンバＩＤを入力してもらう
		#メッセージ出力

		$InputErrMsg1 = "未登録の問題のようです。";
		ISD_INPUTERRMSG();
	}









	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_6010_MEMBIDALLSTS();

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;



	if ($intRet eq 0){
	#新規追加する


		#SQL_INS_6010_MEMBID();

		$InputErrMsg1 = "翌月までお待ちください。";
		ISD_INPUTERRMSG();

	}else{
	#すでに登録済みの場合は、無視


		$ref = $sth->fetchrow_hashref();

        	$Email = $ref->{'EMAIL'};
        	$Hname = $ref->{'HNAME'};
        	$Pass = $ref->{'PASS'};
        	$Ybnno = $ref->{'YBNNO'};
        	$AdrkenID = $ref->{'ADRKENID'};
        	$Gp = $ref->{'GP'};
        	$Vp = $ref->{'VP'};
        	$Birthdaynen = $ref->{'BIRTHDAYNEN'};
        	$MonthID = $ref->{'MONTHID'};
        	$DayID = $ref->{'DAYID'};
        	$SexID = $ref->{'SEXID'};
        	$SyokuID = $ref->{'SYOKUID'};
        	$JyusyoID = $ref->{'JYUSYOID'};
        	$SyID = $ref->{'SYID'};
        	$Imode = $ref->{'IMODE'};
        	$OyamembID = $ref->{'OYAMEMBID'};

	       	$Login = $ref->{'LOGIN'};
	       	$Nkyymd = $ref->{'NKYYMD'};
	       	$Nkytim = $ref->{'NKYTIM'};

	       	$Regkbn = $ref->{'REGKBN'};

	}



	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn eq $PCREGKBNID_01){

		#ウェブテスト
		$PCWEB_SAN = $PCWEB_SAN * 0.1;
		$PCWEB_SEI = $PCWEB_SEI * 0.1;

	}




#正解フラグ  0:間違い 1:正解
$SeikaiFlg=0;

$Hajmsg = "";
$Ansmsg = "";

	###################
	#先に結果を印字する

	$r=0;
		$r++;
		$rr = substr($r+10000,1,4);
		#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSELIDである

		#シーケンス問題
		@Fields = ('SEQQ'.$rr);
		foreach (@Fields) {
		$QuesID = $in{$_};
		}

		#シーケンス選択肢
		@Fields = ('SEQS'.$rr);
		foreach (@Fields) {
		$SelID = $in{$_};
		}


		$PistrMONSYUID = $MonsyuID;
		$PistrMAKMEMBID = $MakmembID;
		$PistrQUESID = $QuesID;
		SQL_CHK_8010_MONSYUIDMAKMEMBIDQUESID();


		if ($intRet eq 0){
			
			#問題が未登録
			$UsrSelID = 'ERR';
			$AnsSelID = 'ERR';
		
		}
		else {
			#存在すれば、判定チェックする
			$ref = $sth->fetchrow_hashref();
			$AnsSelID = $ref->{'SELID'};
			$AnsPoint = $ref->{'POINT'};
			$UsrSelID = $SelID;

			#判定
			if ($AnsSelID eq $UsrSelID ) {
			#正解

				$SeikaiFlg=1;
				#$Hajmsg .= "●●●●●●●●●●●●\n";
				#$Hajmsg .= "●●  　正解でした  ●●\n";
				#$Hajmsg .= "●●●●●●●●●●●●\n";
				$Hajmsg .= "正解\n";

			}else{
				#$Hajmsg .= "○○○○○○○○○○○○\n";
				#$Hajmsg .= "○○    残念でした  ○○\n";
				#$Hajmsg .= "○○○○○○○○○○○○\n";
				$Hajmsg .= "残念\n";
			}



			#データチェック
			#選択肢文を取得する（正解に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $AnsSelID;
			SQL_CHK_8090_MONSYUIDMAKMEMBIDQUESIDSELID();


			if ($intRet eq 0){

				$InputErrMsg3="管理者にも警告を発行しました。";
				$InputErrMsg1 = "システムエラーが発生しました。";
				$InputErrMsg2 = "管理者にご確認お願いします。";
				#$InputErrMsg1 = "選択肢を選んでねっ。";
				ISD_INPUTERRMSG();

			}
			else {
				$ref = $sth->fetchrow_hashref();
				$AnsSeltext = $ref->{'SELTEXT'};

			}


			#データチェック
			#選択肢文を取得する（ユーザー解答に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $UsrSelID;
			SQL_CHK_8090_MONSYUIDMAKMEMBIDQUESIDSELID();


			if ($intRet eq 0){
				#$InputErrMsg3="管理者にも警告を発行しました。";
				#$InputErrMsg1 = "システムエラーが発生しました。";
				#$InputErrMsg2 = "管理者にご確認お願いします。";
				$InputErrMsg1 = "選択肢を選んでねっ。";
				ISD_INPUTERRMSG();

			}
			else {
				$ref = $sth->fetchrow_hashref();
				$UsrSeltext = $ref->{'SELTEXT'};

			}

			#$Ansmsg .= " ●あなたの回答： $UsrSeltext \n";
			#$Ansmsg .= " ◎  正  解  は： $AnsSeltext \n";

			$Ansmsg .= "●あなたの回答： $UsrSeltext \n";
			$Ansmsg .= "◎  正  解  は： $AnsSeltext \n";

		}








$Quiz='';


	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_8080_MONSYUIDMAKMEMBID();


	$sthmon=$sth;
	if ($intRet eq 0){

	}else{

		$ref = $sthmon->fetchrow_hashref();

		$MonsyuID = $ref->{'MONSYUID'};
		$MakmembID = $ref->{'MAKMEMBID'};
		$QuesID = $ref->{'QUESID'};
		$Questext = $ref->{'QUESTEXT'};
		$SelID = $ref->{'SELID'};
		$Seltext = $ref->{'SELTEXT'};
		$Queskst = $ref->{'QUESKST'};




		$Quiz .= "$Questext\n";
#		$Quiz .= "選択肢： $Seltext\n";

		$OldQuesID = $QuesID;
		while($ref = $sthmon->fetchrow_hashref()) {

	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$QuesID = $ref->{'QUESID'};
	        	$Questext = $ref->{'QUESTEXT'};
	        	$SelID = $ref->{'SELID'};
	        	$Seltext = $ref->{'SELTEXT'};

			$PistrTAGSTR=$Questext;
			COV_TAGSTR();
			$TQuestext=$PistrTAGSTR;


			$PistrTAGSTR=$Seltext;
			COV_TAGSTR();
			$TSeltext=$PistrTAGSTR;


			if ($OldQuesID eq $QuesID){
			#同じ問題番号のとき

#				$Quiz .= "選択肢： $Seltext\n";
			}else{
			#新しい問題番号が出現した


#				$Quiz .= "問題です\n";
#				$Quiz .= "$Questext\n";
#				$Quiz .= "選択肢： $Seltext\n";

				$OldQuesID = $QuesID;
		
			}


		}


	}














$Ksanmsg='';


$Sinkiflg=0;




	#参加ポイントを加算する
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	$PistrMEMBID=$MembID;
	SQL_CHK_8040_MONSYUIDMAKMEMBID();


	#ポイントを加算するかどうか？  0:加算する 1:加算しない
	$Pntlog=0;

	if ($intRet eq 0){

		$Trysu = 0;

	}else {
		#すでに参加している状態である場合は、ポイントを加算しません。

		$Pntlog=1;

		#最大値をもとめる
		$MaxTrysu = 0;
		while($ref = $sth->fetchrow_hashref()) {
	        	$Trysu = $ref->{'TRYSU'};
			if ($MaxTrysu < $Trysu) {
				$MaxTrysu = $Trysu;
			}
		}

		$Trysu = $MaxTrysu ;
		$Trysu += 1;

		$InputErrMsg1 = "すでに、この問題に解答済みです。";
		ISD_INPUTERRMSG();
		
	}




$Sinkiflg=1;
			
			$Sangp=$PCWEB_SAN;
			$Getgp=$Sangp;

			$SangpFmt=$Sangp;
			$SangpFmt=COV_NUMCONMA($SangpFmt);

			$Ksanmsg .= "参加して $SangpFmt ＧＰ\n";

			if ($SeikaiFlg eq 1){
				$Seigp=$PCWEB_SEI;
				$Getgp=$Getgp+$Seigp;

				$SeigpFmt=$Seigp;
				$SeigpFmt=COV_NUMCONMA($SeigpFmt);

				$Ksanmsg .= "正解して $SeigpFmt ＧＰ\n";


			}else{
				$Seigp=0;
			}


			$GetgpFmt=$Getgp;
			$GetgpFmt=COV_NUMCONMA($GetgpFmt);

			$Ksanmsg .= "合計 $GetgpFmt ＧＰ獲得しました！\n";
			$Ksanmsg .= "※このメールと同時にＧＰ加算はされています。\n";

			$Getgpf=0+$Getgp;
			$Gpkbn=1;
			#ＧＰログ
			SQL_INS_6050_GETGPGPKBN();

			$Addgp=$Getgpf;
			SQL_UPD_6010_MEMBADDGP();

			$Gp=$Getgp;
			#$PistrODERID=$OderID;
			#$PistrMOSTS=0;
			#$Mosts=$PCMOFLG_04;
			#SQL_UPD_6975_HASSOUZUMI();

			$WWWUsrSelID=$UsrSelID;
			$SelID=$UsrSelID;
			$Point=$Gp;
			SQL_INS_8040_USRANSLOG();
			$UsrSelID=$WWWUsrSelID;

			$PistrMEMBID = $MembID;		  
			SQL_CHK_6010_MEMBIDALLSTS();
			if ($intRet eq 0){
			#新規追加する
		        	$NOWGp = 0;
		        	$NOWVp = 0;

			}else{
			#すでに登録済みの場合は、無視


				$ref = $sth->fetchrow_hashref();

		        	$NOWGp = $ref->{'GP'};
		        	$NOWVp = $ref->{'VP'};
			}


			$NOWGpFmt=$NOWGp;
			$NOWGpFmt=COV_NUMCONMA($NOWGpFmt);
			$Ksanmsg .= "\n";
			#$Ksanmsg .= "現在の獲得ＧＰは $NOWGpFmt ＧＰ です。\n";


$Kaisetumsg = "";

	$Kaisetumsg .= "=■解説■==================================\n";

	#解説文を取り出す
	$PistrMONSYUID = $MonsyuID;
	$PistrMAKMEMBID = $MakmembID;
	$PistrQUESID = $QuesID;
	SQL_CHK_8100_MONSYUIDMAKMEMBIDQUESID();

	if ($intRet eq 0){
		$Kaisetumsg .= "該当するメルマガテストは登録されておりません。 \n";
	}
	else {

		while($ref = $sth->fetchrow_hashref()) {
	        	$MonsyuID = $ref->{'MONSYUID'};
	        	$MakmembID = $ref->{'MAKMEMBID'};
	        	$QuesID = $ref->{'QUESID'};
	        	$SeqID = $ref->{'SEQID'};
	        	$Queskst = $ref->{'QUESKST'};

			$Kaisetumsg .= "$Queskst\n";
		}
		$Kaisetumsg .= "\n";


	}





	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_8030_MONSYUIDMAKMEMBID();

	if ($intRet eq 0){
	#新規追加
		if ($SeikaiFlg eq 1){

			$Ttlpoint = 1;
			$Hit =1;
		}else{
			$Ttlpoint = 0;
			$Hit =1;
		}

		SQL_INS_8030_WEBSELTKY();
	}
	else {

		if ($SeikaiFlg eq 1){

			$Ttlpoint = 1;
			$Hit =1;
		}else{
			$Ttlpoint = 0;
			$Hit =1;
		}


		SQL_UPD_8030_WEBSELTKYADD();
	}
















###独り言取得ここから

	#ツクル君の独り言
	#配列全体を空のリストにする
	#@HITOROGOTOOderrnd = (); 
	splice (@HITOROGOTOOderrnd,0);

	$HITOROGOTOsthkeisairr=0;

	SQL_CHK_6140_MSGIDALL();
	$sthkeisai = $sth;


	while($ref = $sthkeisai->fetchrow_hashref()) {

	       	$VMsgnam = $ref->{'MSGNAM'};

		$HITOROGOTOsthkeisairr++;
		splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);


	}

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';



	##戻り先
	$Retmail=$PCEMAIL_S400;
	$Errmail=$PCEMAIL_S400;

	$SankamembCnt++;

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];


	$Melmagx ='';
#	if ($Sinkiflg eq 1){
#
#		$Melmagx .= "◆ ツクル君のカルトクイズのチャレンジ！果たして正解か・・・？\n";
#	}else{
#		$Melmagx .= "◆ ツクル君のカルトクイズのチャレンジ！果たして正解か・・・？\n";
#	}
	


#	$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam 」\n";


#	$Melmagx .= "\n";
	$Melmagx .= "$Hajmsg\n";
	#$Melmagx .= "★今回出題された問題\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Quiz\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Ansmsg\n";
	#$Melmagx .= "$Kaisetumsg\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Ksanmsg\n";
	$Melmagx .= "\n";
	$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";


	$Mailtitle="VCONツクル君のカルトクイズ（結果） $Monsyunam ";

	$Mailbody = "";

	$Mailbody .= "$Melmagx\n";
	$Mailbody .= "バーチャルコネクション\n";
	$Mailbody .= "http://anetm.com/m/i/ \n";

	##$Mailbody .= "$Spdcm\n";

	$Mailfrom=$PCEMAIL_R140;
	$MEmail=$Email;
	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
	MAIL_BATMAIL();


	##メールの記録
	$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
	$ISN_EMMAILOGEmsubject=$ISN_EMMAILOGEmsubject;
	$ISN_EMMAILOGEmmelmagseq=0;
	$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
	ISN_EMMAILOG();

	print "Content-type: text/html\n\n";
	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>クイズ</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body>\n";

	print "<font size=\"2\">正解はE-mailにてお送りします。</font><br />\n";

	print "<br />\n";
	print "ﾊﾞｰﾁｬﾙｺﾈｸｼｮﾝ(ｱｲﾈｯﾄﾏｺﾄ)<br />\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=ISD_ANMMAINMENU&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  accesskey=\"0\" >[0]ﾕｰｻﾞｰﾙｰﾑに戻る</a><br />\n";


	print "</body>\n";
	print "</html>\n";

exit;



}
1;
