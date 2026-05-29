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

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;







	if (sub_p16strlength($Email) eq 0 ) {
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



	if (sub_p16strlength($Hname) eq 0 ) {
		$InputErrMsg1 = "ハンドル名を入力してください。";
		ISD_INPUTERRMSG();
	}


	if (sub_p16strlength($Pass) eq 0 ) {
		$InputErrMsg1 = "パスワードを入力してください。";
		ISD_INPUTERRMSG();
	}

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;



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
	require "$PCMOJPATH/DSP/ISD_RGMMAINMENU.CGI";
	ISD_RGMMAINMENU();


exit;

}
1;

