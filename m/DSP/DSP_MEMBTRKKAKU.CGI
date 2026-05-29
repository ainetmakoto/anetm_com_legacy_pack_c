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
sub DSP_MEMBTRKKAKU {

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);

$Pass  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Pass  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合

	$PistrTRIMSTR = $Ybnno;
	COV_TRIMSTR();
	$Ybnno=$PistrTRIMSTR;

	$PistrTRIMSTR = $AdrkenID;
	COV_TRIMSTR();
	$AdrkenID=$PistrTRIMSTR;

	$PistrTRIMSTR = $SyokuID;
	COV_TRIMSTR();
	$SyokuID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Birthdaynen;
	COV_TRIMSTR();
	$Birthdaynen=$PistrTRIMSTR;

	$PistrTRIMSTR = $MonthID;
	COV_TRIMSTR();
	$MonthID=$PistrTRIMSTR;

	$PistrTRIMSTR = $DayID;
	COV_TRIMSTR();
	$DayID=$PistrTRIMSTR;

	$PistrTRIMSTR = $SexID;
	COV_TRIMSTR();
	$SexID=$PistrTRIMSTR;

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;




#	if (length($Ybnno) eq 0 ) {
#		$InputErrMsg1 = "あなたのお住まいの郵便番号を入力してください。";
#		DSP_INPUTERRMSG();
#	}
#	if (substr($Ybnno,3,1) eq '-' ) {
#	}else{
#		$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
#		DSP_INPUTERRMSG();
#	}
#	if ($Ybnno =~ /(.[0-9]*)\-(.[0-9]*)/)  {
#	}else{
#		$InputErrMsg1 = "あなたのお住まいの郵便番号を正しく入力してください。";
#		DSP_INPUTERRMSG();
#	}

	if (length($AdrkenID) eq 0 ) {
		$InputErrMsg1 = "あなたのお住まいの都道府県を選択入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($SyokuID) eq 0 ) {
		$InputErrMsg1 = "あなたの職業を選択入力してください。";
		DSP_INPUTERRMSG();
	}
	
	if (length($Birthdaynen) eq 0 ) {
		$InputErrMsg1 = "あなたの生年月日（西暦）を入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Birthdaynen) eq 4 ) {
	}else{
		$InputErrMsg1 = "あなたの生年月日（西暦）を４桁で入力してください。";
		DSP_INPUTERRMSG();
	}
	if ( $Birthdaynen =~ /[^0-9]/ ) {
	#}else{
		$InputErrMsg1 = "あなたの生年月日（西暦）を半角数字で入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($MonthID) eq 0 ) {
		$InputErrMsg1 = "あなたの生年月日（月）を選択入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($DayID) eq 0 ) {
		$InputErrMsg1 = "あなたの生年月日（日）を選択入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($SexID) eq 0 ) {
		$InputErrMsg1 = "あなたの性別を選択入力してください。";
		DSP_INPUTERRMSG();
	}

	if (length($Hname) eq 0 ) {
		$InputErrMsg1 = "あなたのハンドル名を入力してください。";
		DSP_INPUTERRMSG();
	}

	$load_Melmagx=$Hname;
	$ld_Melmagx1='';
	$ld_Melmagx=0;


	#携帯番号またはメールアドレスを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=length($load_Melmagx);


	while(1) {
		$Kseq++;
		$SStr=substr($load_Melmagx,$Spoint,1);
		$SStr2=substr($load_Melmagx,$Spoint,8);
		#$SStr3=substr($load_Melmagx,$Spoint,1);
		$SStr3=substr($load_Melmagx,$Spoint,7);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 eq 'まこりん' 
			or $SStr3 eq 'makorin'
			or $SStr3 eq 'Makorin'
			){

			#$InputErrMsg1 = "$SStr3 メッセージを正しく入力してください。";
			#$InputErrMsg1 = "メッセージを正しく入力してください。";
			$InputErrMsg1 = "このハンドル名は利用できません。";
			DSP_INPUTERRMSG();

		}
	
	}	




	if (length($Email) eq 0 ) {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを入力してください。";
		DSP_INPUTERRMSG();
	}
	if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
	}else{
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}
	#if ($Email =~ /(.*)\,\@(.*)\,\.(.*)/)  {
	#if ($Email =~ /(.*)\,\@(.*)\,(.*)/)  {
	if ($Email =~ /\,/)  {
		$InputErrMsg1 = "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。";
		DSP_INPUTERRMSG();
	}else{
	}


	if (length($Pass) eq 0 ) {
		$InputErrMsg1 = "あなたのパスワードを入力してください。";
		DSP_INPUTERRMSG();

#		$Pass='1234';

	}

##パスワードがアルファベットと数字だけであるかをチェックします
	if ($Pass =~ /[^a-zA-Z0-9]/)  {
		$InputErrMsg1 = "あなたのパスワードを入力してください。";
		DSP_INPUTERRMSG();
	}




##########################


	$PistrSINGQSTR = $Ybnno;
	COV_SINGQSTR();
	$CYbnno=$PistrSINGQSTR;

	$PistrSINGQSTR = $AdrkenID;
	COV_SINGQSTR();
	$CAdrkenID=$PistrSINGQSTR;

	$PistrSINGQSTR = $SyokuID;
	COV_SINGQSTR();
	$CSyokuID=$PistrSINGQSTR;

	$PistrSINGQSTR = $Birthdaynen;
	COV_SINGQSTR();
	$CBirthdaynen=$PistrSINGQSTR;

	$PistrSINGQSTR = $MonthID;
	COV_SINGQSTR();
	$CMonthID=$PistrSINGQSTR;

	$PistrSINGQSTR = $DayID;
	COV_SINGQSTR();
	$CDayID=$PistrSINGQSTR;

	$PistrSINGQSTR = $SexID;
	COV_SINGQSTR();
	$CSexID=$PistrSINGQSTR;

	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$CHname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$CEmail=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$CPass=$PistrSINGQSTR;









	$PistrTAGSTR = $Ybnno;
	COV_TAGSTR();
	$TYbnno=$PistrTAGSTR;

	$PistrTAGSTR = $AdrkenID;
	COV_TAGSTR();
	$TAdrkenID=$PistrTAGSTR;

	$PistrTAGSTR = $SyokuID;
	COV_TAGSTR();
	$TSyokuID=$PistrTAGSTR;

	$PistrTAGSTR = $Birthdaynen;
	COV_TAGSTR();
	$TBirthdaynen=$PistrTAGSTR;

	$PistrTAGSTR = $MonthID;
	COV_TAGSTR();
	$TMonthID=$PistrTAGSTR;

	$PistrTAGSTR = $DayID;
	COV_TAGSTR();
	$TDayID=$PistrTAGSTR;

	$PistrTAGSTR = $SexID;
	COV_TAGSTR();
	$TSexID=$PistrTAGSTR;

	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;

	$PistrTAGSTR = $Email;
	COV_TAGSTR();
	$TEmail=$PistrTAGSTR;

	$PistrTAGSTR = $Pass;
	COV_TAGSTR();
	$TPass=$PistrTAGSTR;



	#ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$CEmail;
	SQL_CHK_6000_EMAIL();
	if ($intRet eq 0){
	#新規追加する
	
	}else{
	#メールアドレスがすでにある

		if ($intRet > 1){
		#２件以上の場合、変更できなくします。

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();
		}else{
			#１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			#変更できなくします。
			while($ref = $sth->fetchrow_hashref()) {
		        	$SMembID = $ref->{'MEMBID'};
				if ($SMembID eq $MembID ) {

				}else{

					$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
					$InputErrMsg2 = "重複の登録はできません。";
					DSP_INPUTERRMSG();
				}
			}

			#print "	<INPUT TYPE=hidden NAME=RET1 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}

	#ここで、メールアドレスの重複をチェックする
	$PistrEMAIL=$CEmail;
	SQL_CHK_6010_EMAIL();
	if ($intRet eq 0){
	#新規追加する
	
	}else{
	#メールアドレスがすでにある

		if ($intRet > 1){
		#２件以上の場合、変更できなくします。

			$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
			$InputErrMsg2 = "重複の登録はできません。";
			DSP_INPUTERRMSG();
		}else{
			#１件の場合のときは、メンバーＩＤによる照合を行い、違うＩＤが１件でもあれば、
			#変更できなくします。
			while($ref = $sth->fetchrow_hashref()) {
		        	$SMembID = $ref->{'MEMBID'};
				if ($SMembID eq $MembID ) {

				}else{

					$InputErrMsg1 = "すでにそのメールアドレスが登録されています。";
					$InputErrMsg2 = "重複の登録はできません。";
					DSP_INPUTERRMSG();
				}
			}

			#print "	<INPUT TYPE=hidden NAME=RET2 value=\"すでにそのメールアドレスが登録されています。\" >\n";
		}

	}




	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"DSP_NEWMEMBTRKOK\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";

##メンバー基本情報

	#print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"age\" value=\"$age\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"adspd\" value=\"$adspd\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";



	print "		<img src=$PCIMAGFILE/tittle.gif  border=0>\n";
	print "              <p align=\"center\">\n";
	print "\n";
	print "登録の確認画面です。<br>\n";
	print "この情報でよろしければ「これで 登録確定 します」ボタンをおしてねっ<br>\n";
	print "<br>\n";
	print "\n";
	print "　</p>\n";
	print "              <table width=\"500\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\" bordercolor=\"#FF66CC\">\n";
	print "                <tr valign=\"top\"> \n";
	print "                  <td> \n";
	print "                    <blockquote> \n";
	print "                      <table width=\"440\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	print "                        <tr> \n";
	print "                          <td colspan=\"2\"> \n";
	print "                            <p>\n";


#	print "				<b><font size=\"2\">あなたのお住まいの郵便番号：</font></b> \n";
#	print "                              $TYbnno \n";
#	print "                               <br>\n";

	print "                              <b><font size=\"2\">あなたのお住まいの都道府県は？：</font></b>\n";
	SQL_CHK_6330_ADRKENIDALLORDERADRKENID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SAdrkenID = $ref->{'ADRKENID'};
        	$SAdrkennam = $ref->{'ADRKENNAM'};
		if ($SAdrkenID eq $AdrkenID ) {
			print "        		$SAdrkennam\n";
		}
		else {
		}
	}
	print "                              <br>\n";
	print "                              <b><font size=\"2\">あなたの職業は？：</font></b>\n";
	SQL_CHK_6400_SYOKUIDALLORDERSYOKUID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SSyokuID = $ref->{'SYOKUID'};
        	$SSyokunam = $ref->{'SYOKUNAM'};
		if ($SSyokuID eq $SyokuID ) {
			print "        		$SSyokunam\n";
		}
		else {
		}
	}
	print "                              <br>\n";
	print "                              <b><font size=\"2\">あなたの生年月日は？：</font></b>\n";
	print "				<font size=\"2\">西暦 </font> \n";
	print "                              $TBirthdaynen \n";
	print "                              年 \n";
	SQL_CHK_6380_MONTHIDALLORDERMONTHID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SMonthID = $ref->{'MONTHID'};
        	$SMonthnam = $ref->{'MONTHNAM'};
		if ($SMonthID eq $MonthID ) {
			print "        		$SMonthnam\n";
		}
		else {
		}
	}
	print "                              <font size=\"2\"> 月</font> \n";
	SQL_CHK_6390_DAYIDALLORDERDAYID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SDayID = $ref->{'DAYID'};
        	$SDaynam = $ref->{'DAYNAM'};
		if ($SDayID eq $DayID ) {
			print "        		$SDaynam\n";
		}
		else {
		}
	}
	print "                              <font size=\"2\">日</font> <br>\n";
	print "                              <font size=\"2\"><b>あなたの性別は？：</b></font> \n";
	SQL_CHK_6310_SEXIDALLORDERSEXID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SSexID = $ref->{'SEXID'};
        	$SSexnam = $ref->{'SEXNAM'};
		if ($SSexID eq $SexID ) {
			print "		 $SSexnam\n";
		}
		else {
		}
	}
	print "                              <br>\n";
	print "                              <font size=\"2\"><b>あなたのハンドル名は？：</b></font>  \n";
	print "                              $THname \n";
	print "                              <br>\n";
	print "                              <font size=\"2\"><b>あなたのe-mailは？：</b></font> \n";
	print "                              $TEmail \n";
	print "                              <br>\n";
	#print "                              <font size=\"2\"><b>あなたのパスワードは？：</b></font>  \n";
	#print "                              $TPass \n";
	#print "                              <br>\n";
	#print "                              (ログイン時に使用します。半角英数字のみ。最大８文字まで。）<br>\n";
	print "                              <br>\n";

	#print "                      <p align=\"center\">\n";
	#print "                        <br>\n";
	#print "                        <input type=\"button\" name=\"Submit2\" value=\"戻る\" onClick=history.go(-1)>\n";
	#print "                        <br>\n";
	#print "                      </p>\n";
	#print "                              </font>\n";
	print "                            </p>\n";
	print "                            <p align=\"center\"><font size=\"2\"><br>\n";
	print "                              </font> \n";
	print "                              <input type=\"submit\" name=\"ok1\" value=\"これで 登録確定 します\" >\n";
	print "                              <input type=\"button\" name=\"reset\" value=\"やり直し　戻る\"  onClick=history.go(-1)>\n";
	print "                              <br>\n";
	print "                            </p>\n";
	print "                          </td>\n";
	print "                        </tr>\n";
	print "                      </table>\n";
	print "                    </blockquote>\n";
	print "                  </td>\n";
	print "                </tr>\n";
	print "              </table>\n";
	print "            </FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

