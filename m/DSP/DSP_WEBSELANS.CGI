#!/usr/local/bin/perl
##########################################
#  ＷＥＢテスト解答  1999.11.22
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_WEBSELANS {



	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	#問題データチェック
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_2020_MONSYUIDMAKMEMBID();


	#件数の獲得
	$reccount = $sth->rows;
	if ($reccount eq 0) {
	#登録されたユーザーでしか登録を許しません

		$InputErrMsg3 ="管理者にも警告を発行しました。";
		$InputErrMsg1 = "問題集が登録されていません。";
		$InputErrMsg2 = "不正なオペレーションが実行されています。";
		DSP_INPUTERRMSG();

	}


	$ref = $sth->fetchrow_hashref();
       	$Maxrec = $ref->{'MAXREC'};
       	$Monsyunam = $ref->{'MONSYUNAM'};
       	$MMAllpoint = $ref->{'ALLPOINT'};
       	$Gokakupoint = $ref->{'GOKAKUPOINT'};


	#解答問題集を取得する
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_2010_MONSYUIDMAKMEMBID();
	#件数の獲得
	$reccount = $sth->rows;

	if ($reccount eq 0) {
		#ここでは、新規追加のみです。
		#すでに存在している場合は、更新することになります
		#この場合は、ユーザＩＤを入力してもらう
		#メッセージ出力

		$InputErrMsg3 = "管理者にも警告を発行しました。";
		$InputErrMsg1 = "未登録の問題のようです。";
		$InputErrMsg2 = "不正なオペレーションが実行されています。";
		DSP_INPUTERRMSG();
	}



	#データチェック

	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	$PistrMEMBID=$MembID;
	SQL_CHK_2040_MONSYUIDMAKMEMBID();

	#件数の獲得
	$reccount = $sth->rows;

	if ($reccount eq 0) {
		$Trysu = 0;
	}
	else {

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
		
	}


	#解答メールを発信する
	require "$PCMOJPATH/MAIL/MAIL_WEBANS.CGI";
	MAIL_WEBANS();

	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_2030_MONSYUIDMAKMEMBID();


	#件数の獲得
	$reccount = $sth->rows;
	if ($reccount eq 0) {
	#新規追加


		SQL_INS_2030_WEBSELTKY();


	}
	else {
	#更新


		$ref = $sth->fetchrow_hashref();
		$WAllpoint = $ref->{'TTLPOINT'};
		$Hit = $ref->{'HIT'};

		$WAllpoint = $WAllpoint + $ALLPoint;
		$Hit = $Hit + 1;

		SQL_UPD_2030_WEBSELTKY();


	}


	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Monsyunam;
	COV_TAGSTR();
	$TMonsyunam=$PistrTAGSTR;

	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	#print "</center> \n";

	print "<br>\n";

	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<center >\n";


	print "$THname様宛に解答メールが配信されています。<br>\n";
	print "さあっどうでしょう・・・。<br>\n";

	print "<table width =450 border=1 bgcolor=#FFFFFF bordercolor=#FF6600 >\n";

	print "<tr>\n";
	print "<td bgcolor=#9966FF>\n";
	print "<font color=#FFFFFF>解答日付と時刻</font>\n";
	print "</td>\n";
	print "<td>\n";
	print "$year年 $mon月 $mday日 $hour時 $min分 $sec秒 <BR>\n";
	print "</td>\n";
	print "</tr>\n";

#	print "<tr>\n";
#	print "<td bgcolor=#9966FF>\n";
#	print "<font color=#FFFFFF>問題集ＩＤ</font>\n";
#	print "</td>\n";
#	print "<td>\n";
#	print "$MonsyuID <BR>\n";
#	print "</td>\n";
#	print "</tr>\n";

	print "<tr>\n";
	print "<td bgcolor=#9966FF>\n";
	print "<font color=#FFFFFF>問題集名</font>\n";
	print "</td>\n";
	print "<td>\n";
	print "$Monsyunam <BR>\n";
	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	#print "<font size=3>※注意</font><BR>\n";
	print "<font size=3>ありがとうございました。</font><BR>\n";
	print "<font size=3 color=#0000FF >解答情報は、$THname様の <br> $Email 宛てに <br> メール送信しています。</font><BR>\n";


	print "</center> \n";

	print "<center >\n";
	print " <p>　このページは、このまま閉じてください。</p>\n";
	print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); >\n";
	print "</center >\n";

	print "</FORM>\n";


	#フッタ表示
	DSP_FUTTA();

	exit;




}
1;
