#!/usr/local/bin/perl
##########################################
#  パスワード通知  2000.01.03
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_RETPASSOK {

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);


	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "メールアドレスを入力してください。";
		#$InputErrMsg2 = "入力されるようお願いします。";
		DSP_INPUTERRMSG();
	}




	#引数に値をセット
	$PistrEMAIL = $Email;		  
	#メンバーＩＤのチェック
	SQL_CHK_6010_EMAIL();
	if ($intRet eq 0){
	#メンバー該当なし

		$InputErrMsg1 = "メールアドレスが登録されていません。";
		DSP_INPUTERRMSG();

	}else{
	#検索ＯＫ

		#脱会後、同じメールアドレスと同じパスワードでやった場合を考慮していなかった。
		
		while($ref = $sth->fetchrow_hashref()) {

		       	$MembID = $ref->{'MEMBID'};
		       	$Email = $ref->{'EMAIL'};
		       	$Hname = $ref->{'HNAME'};
		       	$Login = $ref->{'LOGIN'};
		       	$Membsts = $ref->{'MEMBSTS'};
		       	$Ybnno = $ref->{'YBNNO'};
		       	$Pass = $ref->{'PASS'};

			if ($Membsts eq $PCMEMBSTS_10){

				#同時に、このユーザー宛てにパスワードメールを配信する
				require "$PCMOJPATH/MAIL/MAIL_RETPASS.CGI";
				MAIL_RETPASS();

				last;
			}

		}


	}


	if ($Membsts eq $PCMEMBSTS_30){
	#解約されています


		##メンバーｽﾃｰﾀｽチェック
		#$PistrMEMBSTS = $Membsts;
		#CHK_DUPMEMBSTSCHK();
		##開発中。本来なら、解約状態から復帰できるようにする


		$InputErrMsg1 = "メールアドレスまたはパスワード登録されていません。";
		#$InputErrMsg2 = "不正なオペレーションが実行されています。";
		#$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();

	

	}
	else{


	}








	print "Content-type: text/html\n\n";



	#ヘッダ表示
	DSP_HEAD();

	print "        <div align=\"center\"><br>\n";
	print "          <br>\n";
	print "          <font size=\"3\" color=\"#009966\"><b><font size=\"4\">ご利用ありがとうございました。</font></b></font><br>\n";
	print "          <br>\n";
	print "        <p><font color=\"#FF66CC\">確認メールを（$Email）宛てに送信いたしました。</font><br>\n";
	print "      <font size=\"2\">※登録完了メールが届かない場合は、メールアドレスが間違っている可能\性があります。</font><br>\n";
	print "      <font size=\"2\">お手数ですが、もう一度ご確認ください。（通常は、数分で届きます）</font>\n";
	print "      <br>\n";
	print "          <br>\n";
	print "          <br>\n";
	print "          <a href=\"index.htm\">戻る</a><br>\n";
	print "          <br>\n";
	print "        </div>\n";


	#フッタ表示
	DSP_FUTTA();


}
1;

