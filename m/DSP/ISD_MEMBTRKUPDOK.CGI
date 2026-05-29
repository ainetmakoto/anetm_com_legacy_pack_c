#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_MEMBTRKUPDOK {

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);

$Pass  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Pass  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合

	$PistrTRIMSTR = $Ybnno;
	COV_TRIMSTR();
	$Ybnno=$PistrTRIMSTR;

	$PistrTRIMSTR = $Birthdaynen;
	COV_TRIMSTR();
	$Birthdaynen=$PistrTRIMSTR;

	$PistrTRIMSTR = $MonthID;
	COV_TRIMSTR();
	$MonthID=$PistrTRIMSTR;

	$PistrTRIMSTR = $DayID;
	COV_TRIMSTR();
	$DayID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;


	$PistrTRIMSTR = $HaiguID;
	COV_TRIMSTR();
	$HaiguID=$PistrTRIMSTR;

	$PistrTRIMSTR = $KodomoID;
	COV_TRIMSTR();
	$KodomoID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $SexID;
	COV_TRIMSTR();
	$SexID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;




	if (length($Birthdaynen) eq 0 ) {
		$InputErrMsg1 = "生年月日（西暦）を入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($Birthdaynen) eq 4 ) {
	}else{
		$InputErrMsg1 = "生年月日（西暦）を４桁で入力してください。";
		ISD_INPUTERRMSG();
	}
	if ( $Birthdaynen =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "生年月日（西暦）を半角数字で入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($MonthID) eq 0 ) {
		$InputErrMsg1 = "生年月日（月）を選択入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($DayID) eq 0 ) {
		$InputErrMsg1 = "生年月日（日）を選択入力してください。";
		ISD_INPUTERRMSG();
	}






	if (length($Email) eq 0 ) {
		$InputErrMsg1 = "携帯メールアドレスを入力してください。";
		ISD_INPUTERRMSG();
	}


	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "携帯メールアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "携帯メールアドレスを正しく入力してください。";
		ISD_INPUTERRMSG();
	}else{
	}



	if (length($Hname) eq 0 ) {
		$InputErrMsg1 = "ハンドル名を入力してください。";
		ISD_INPUTERRMSG();
	}

	if (length($SexID) eq 0 ) {
		$InputErrMsg1 = "性別を選択入力してください。";
		ISD_INPUTERRMSG();
	}


	if (length($Pass) eq 0 ) {
		$InputErrMsg1 = "パスワードを入力してください。";
		ISD_INPUTERRMSG();
	}

	$PistrTAGSTR = $Ybnno;
	COV_TAGSTR();
	$TYbnno=$PistrTAGSTR;

	$PistrTAGSTR = $Birthdaynen;
	COV_TAGSTR();
	$TBirthdaynen=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;



	$PistrSINGQSTR = $Ybnno;
	COV_SINGQSTR();
	$Ybnno=$PistrSINGQSTR;

	$PistrSINGQSTR = $Birthdaynen;
	COV_SINGQSTR();
	$Birthdaynen=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;


	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$Hname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$Pass=$PistrSINGQSTR;


	#ＤＢ更新
	#メンバー基本情報
	require "$PCMOJPATH/DSP/CHK_MEMBDATAINS.CGI";
	CHK_MEMBDATAINS();

	##正常な登録へ更新します

	$Regkbn=$PCREGKBNID_00;
	SQL_UPD_6010_REGKBN();

###MAKOTOMAX

	#メインメニューを表示する
	require "$PCMOJPATH/DSP/ISD_ANMMAINMENU.CGI";
	ISD_ANMMAINMENU();


exit;

}
1;

