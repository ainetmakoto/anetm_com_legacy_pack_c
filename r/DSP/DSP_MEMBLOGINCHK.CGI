#!/usr/local/bin/perl
##########################################
#  メンバーログインチェック  2000.03.25
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBLOGINCHK {


COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);

$Pass  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Pass  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合

	if (sub_p16strlength($Email) eq 0 ) {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
		$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}
	if (sub_p16strlength($Pass) eq 0 ) {
		$InputErrMsg1 = "パスワードを入力してください。";
		DSP_INPUTERRMSG();

	}


	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$Pass=$PistrSINGQSTR;

	#引数に値をセット
	$PistrEMAIL = $Email;		  
	$PistrPASS = $Pass;		  
	#メールアドレスでも検索する
	SQL_CHK_6010_EMAILPASSALLSTS();


	if ($intRet eq 0){
	#メンバー該当なし



		#ユーザーＩＤのみで検索をします
		$PistrEMAIL=$Email;
		SQL_CHK_6010_EMAIL();
		if ($intRet eq 0){
		#メンバー該当なし


			$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスまたはパスワード登録されていません。";
			DSP_INPUTERRMSG();

		}else{

			$ref = $sth->fetchrow_hashref();
		       	$MembID = $ref->{'MEMBID'};
		       	$Pass = $ref->{'PASS'};
		       	$Email = $ref->{'EMAIL'};
			$Hname = $ref->{'HNAME'};
		       	$XNkyymd = $ref->{'NKYYMD'};
		       	$XNkytim = $ref->{'NKYTIM'};


			#同時に、このユーザー宛てにパスワードメールを配信する
			#require "$PCMOJPATH/MAIL/MAIL_MGMGPASS.CGI";
			#MAIL_MGMGPASS();


			$InputErrMsg1 = "ｅ‐ｍａｉｌアドレスまたはパスワード登録されていません。";
			DSP_INPUTERRMSG();

		}

	}else{
	#検索ＯＫ

		#$ref = $sth->fetchrow_hashref();

		#脱会後、同じメールアドレスと同じパスワードでやった場合を考慮していなかった。
		
		while($ref = $sth->fetchrow_hashref()) {

		       	$MembID = $ref->{'MEMBID'};
		       	$Email = $ref->{'EMAIL'};
		       	$Hname = $ref->{'HNAME'};
		       	$Login = $ref->{'LOGIN'};
		       	$Membsts = $ref->{'MEMBSTS'};
		       	$Ybnno = $ref->{'YBNNO'};
		       	$XNkyymd = $ref->{'NKYYMD'};
		       	$XNkytim = $ref->{'NKYTIM'};

			if ($Membsts eq $PCMEMBSTS_10){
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


		$InputErrMsg1 = "メンバーＩＤまたはパスワード登録されていません。";
		#$InputErrMsg2 = "不正なオペレーションが実行されています。";
		#$InputErrMsg3 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();

	}
	else{


	}

	#ログインカウンタの更新
	$Login = $Login + 1;

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;


	#ログインを更新します。
	
	SQL_UPD_6010_MEMBLOGIN();

$Remote_addr = $ENV{"REMOTE_ADDR"};
$Http_referer = $ENV{"HTTP_REFERER"};
$Http_user_agent = $ENV{"HTTP_USER_AGENT"};

	$PistrMEMBID=$MembID;
	SQL_CHK_6012_MEMBID();
	if ($intRet eq 0){
		SQL_INS_6012_MEMBID();
	}else{
		SQL_UPD_6012_MEMBID();
	}

	#メインメニューを表示する
	require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
	DSP_RGMMAINMENU();


}
1;
