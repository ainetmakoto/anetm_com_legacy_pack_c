#!/usr/local/bin/perl
##########################################
#  解約表示  2000.07.26
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBKAIYAKUOK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	$PistrMEMBID=$MembID;
	$PistrTRKYM=$year.$mon;
	SQL_CHK_6050_SUMMEMBIDMEMBIDTRKYM();
	if ($intRet eq 0){
		$GetMonGp = 0;
	}else{

		$ref = $sth->fetchrow_hashref();
		#最大シーケンス番号を取得します。
		$GetMonGp = $ref->{'SUMGETGP'};
	}


	$PistrMEMBID = $MembID;		  
	SQL_CHK_6010_MEMBID();
	if ($intRet eq 0){
	#メンバー該当なし

	}else{
	#検索ＯＫ

		$ref = $sth->fetchrow_hashref();
	       	$MembID = $ref->{'MEMBID'};
	       	$Email = $ref->{'EMAIL'};
	       	$Hname = $ref->{'HNAME'};
	       	$Login = $ref->{'LOGIN'};
	       	$Membsts = $ref->{'MEMBSTS'};
	       	$Ybnno = $ref->{'YBNNO'};
	       	$Gp = $ref->{'GP'};

	       	$Hemail = $ref->{'HEMAIL'};

		#オプションの入力項目チェック
        	$GyosyuID = $ref->{'GYOSYUID'};
        	$NensyuID = $ref->{'NENSYUID'};
        	$JyukyoID = $ref->{'JYUKYOID'};
        	$AdrkenID = $ref->{'ADRKENID'};

	}



	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	SQL_UPD_6010_MEMBSTS();


	#さらに、大項目削除
	#SQL_DEL_6011_MEMBID();

	#さらに、小項目削除
	#SQL_DEL_6012_MEMBID();

	#さらに、プレゼントバンクカテゴリ削除
	#SQL_DEL_6013_MEMBID();
	#SQL_DEL_6014_MEMBID();
	#さらに、メールマガジンを削除
	SQL_DEL_6017_MEMBID();

	#SQL_DEL_6025_MEMBID();

	#メールフレンド削除
	SQL_CHK_6080_MEMBIDYMDTIM();
	$sthm=$sth;
	if ($intRet eq 0){
	#メンバー該当なし
	}else{

		$WOderID=$OderID;

		while($ref = $sthm->fetchrow_hashref()) {


	        	$OderID = $ref->{'ODERID'};

			SQL_DEL_6080_ODERID();
			SQL_DEL_6081_ODERID();
			SQL_DEL_6082_ODERID();
			#SQL_DEL_6083_ODERID();

		}

		$OderID=$WOderID;

	}

	

	#さらに、ゲームも削除
	#クリアされます
	SQL_CHK_6100_MEMBID();
	if ($intRet eq 0){
	#メンバー該当なし

		$Sogsts =0;

	}else{
	#検索ＯＫ

		$ref = $sth->fetchrow_hashref();
	       	$SogID = $ref->{'SOGID'};
	       	$SeqID = $ref->{'SEQID'};
	       	$MembID = $ref->{'MEMBID'};
	       	$Hname = $ref->{'HNAME'};
	       	$Login = $ref->{'LOGIN'};
	       	$Sogsts = $ref->{'SOGSTS'};
	       	$Hp = $ref->{'HP'};
	       	$Sp = $ref->{'SP'};
	       	$Hpmax = $ref->{'HPMAX'};
	       	$Spmax = $ref->{'SPMAX'};
	       	$Exp = $ref->{'EXP'};
	       	$Acp = $ref->{'ACP'};
	       	$Dfp = $ref->{'DFP'};



	}
	SQL_DEL_6100_MEMBID();
	SQL_DEL_6120_SOGIDSEQID();


	#ここで、ＧＰを０にします。（初期化）

	$Getgp=$Gp;

	$Gp=$Gp-$Getgp;
	SQL_UPD_6010_MEMBGP();

#	$Getgpf=0-$Getgp;
#	
#	#ＧＰログ
#	SQL_INS_6050_GETGP();

	#宛名不明テーブルから削除します。
	#SQL_DEL_6066_MEMBID();



	print "Content-type: text/html\n\n";

	#ヘッダ表示
	require "$PCMOJPATH/DSP/DSP_HEAD.CGI";
	DSP_HEAD();

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=Action >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "	<INPUT TYPE=hidden NAME=MEMBID value=$MembID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";



	print "<font size=\"3\" color=#FF6600><b>正常に退会処理が完了しました。<br>\n";

	print "<br>\n";
	print "これまで、ご利用ありがとうございました。<br>\n";
	print "<br>\n";

	print "</b></font><br>\n";
	print "<br>\n";
	print "<br>\n";
	print "       <table border=1 width=\"500\" cellspacing=\"0\" cellpadding=\"2\" bgcolor=#FFFFFF bordercolor=#9999FF align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\" color=#FFFFFF>ハンドルネーム</font> </td>\n";
	print "          <td width=\"25%\" height=\"5\" > <font size=\"2\">$THname </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"25%\" height=\"5\" bgcolor=#9966FF> <font size=\"2\"color=#FFFFFF>メールアドレス</font> </td>\n";
	print "          <td width=\"25%\" height=\"5\"> <font size=\"2\">$Email </font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";



	print "<br>\n";
	print "<a href=\"./\">トップへ戻る</a><br>\n";
	print "<br>\n";
	print "<br>\n";

	print "</FORM>\n";

	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA.CGI";
	DSP_FUTTA();


}
1;

