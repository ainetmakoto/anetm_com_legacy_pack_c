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
sub ISD_MEMBKAIYAKUOK {

	DSP_IMODECHK();

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();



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

#	#メールフレンド削除
#	SQL_CHK_6080_MEMBIDYMDTIM();
#	$sthm=$sth;
#	if ($intRet eq 0){
#	#メンバー該当なし
#	}else{
#
#		$WOderID=$OderID;
#
#		while($ref = $sthm->fetchrow_hashref()) {
#
#
#	        	$OderID = $ref->{'ODERID'};
#
#			SQL_DEL_6080_ODERID();
#			SQL_DEL_6081_ODERID();
#			SQL_DEL_6082_ODERID();
#			#SQL_DEL_6083_ODERID();
#
#		}
#
#		$OderID=$WOderID;
#
#	}
#
#	
#
#	#さらに、ゲームも削除
#	#クリアされます
#	SQL_CHK_6100_MEMBID();
#	if ($intRet eq 0){
#	#メンバー該当なし
#
#		$Sogsts =0;
#
#	}else{
#	#検索ＯＫ
#
#		$ref = $sth->fetchrow_hashref();
#	       	$SogID = $ref->{'SOGID'};
#	       	$SeqID = $ref->{'SEQID'};
#	       	$MembID = $ref->{'MEMBID'};
#	       	$Hname = $ref->{'HNAME'};
#	       	$Login = $ref->{'LOGIN'};
#	       	$Sogsts = $ref->{'SOGSTS'};
#	       	$Hp = $ref->{'HP'};
#	       	$Sp = $ref->{'SP'};
#	       	$Hpmax = $ref->{'HPMAX'};
#	       	$Spmax = $ref->{'SPMAX'};
#	       	$Exp = $ref->{'EXP'};
#	       	$Acp = $ref->{'ACP'};
#	       	$Dfp = $ref->{'DFP'};
#
#
#
#	}
#	SQL_DEL_6100_MEMBID();
#	SQL_DEL_6120_SOGIDSEQID();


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

	print "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.01 Transitional//EN\">\n";
	print "<html lang=\"ja\">\n";
	print "<head>\n";
	print "<title>解約しました</title>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\" />\n";
	print "</head>\n";
	print "<body >\n";


	print "解約<br />\n";
	print "以下のＩＤで解約しました。<br />\n";
	print "<hr />\n";


	print "<b>ハンドルネーム</b><br />\n";
	print "$THname\n";
	print "<hr />\n";
	print "<b>ID</b><br />\n";
	print "$MembID</td>\n";
	print "<hr>\n";
	print "<b>メールアドレス</b><br />\n";
	print "$Email\n";
	print "<hr />\n";

	print "<a href=\"$PCHOME_10/i/\">おつかれさまです。</a>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

