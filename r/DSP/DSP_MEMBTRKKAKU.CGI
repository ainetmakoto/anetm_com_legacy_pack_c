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

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;

	$PistrTRIMSTR = $Email;
	COV_TRIMSTR();
	$Email=$PistrTRIMSTR;

	$PistrTRIMSTR = $Pass;
	COV_TRIMSTR();
	$Pass=$PistrTRIMSTR;





	if (sub_p16strlength($Hname) eq 0 ) {
		$InputErrMsg1 = "あなたのハンドル名を入力してください。";
		DSP_INPUTERRMSG();
	}

	$load_Melmagx=$Hname;
	$ld_Melmagx1='';
	$ld_Melmagx=0;


	#携帯番号またはメールアドレスを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=sub_p16strlength($load_Melmagx);


	while(1) {
		$Kseq++;
		$SStr=substr($load_Melmagx,$Spoint,1);
		$SStr2=substr($load_Melmagx,$Spoint,8);
		#$SStr3=substr($load_Melmagx,$Spoint,1);
		$SStr3=substr($load_Melmagx,$Spoint,7);
		$SLength=sub_p16strlength($SStr);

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


	if (sub_p16strlength($Email) eq 0 ) {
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


	if (sub_p16strlength($Pass) eq 0 ) {
		$InputErrMsg1 = "あなたのパスワードを入力してください。";
		DSP_INPUTERRMSG();

#		$Pass='1234';

	}

##パスワードがアルファベットと数字だけであるかをチェックします
	if ($Pass =~ /[^a-zA-Z0-9]/)  {
		$InputErrMsg1 = "あなたのパスワードを正しく入力してください。（半角英数字にしてねっ）";
		DSP_INPUTERRMSG();
	}


	$YKOKUMGZChk=$in{'YKOKUMGZ'};
	if ($YKOKUMGZChk eq 'on' or $YKOKUMGZChk eq 1){
		$YKOKUMGZChk=1;
		$YKOKUMGZChknam='checked';
		$YKOKUMGZChknammgz="抽選番号予\告マガジン「【予\告】七福神のメールでビンゴ！」を購読する（無料）";
	}else{
		$YKOKUMGZChk=0;
		$YKOKUMGZChknam='';
		$YKOKUMGZChknammgz='';
	}


##########################



	$PistrSINGQSTR = $Hname;
	COV_SINGQSTR();
	$CHname=$PistrSINGQSTR;

	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$CEmail=$PistrSINGQSTR;

	$PistrSINGQSTR = $Pass;
	COV_SINGQSTR();
	$CPass=$PistrSINGQSTR;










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

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

##メンバー基本情報

#	print "	<INPUT TYPE=\"hidden\" NAME=\"YBNNO\" value=\"$CYbnno\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"ADRKENID\" value=\"$AdrkenID\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"SYOKUID\" value=\"$SyokuID\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"BIRTHDAYNEN\" value=\"$CBirthdaynen\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"MONTHID\" value=\"$MonthID\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"DAYID\" value=\"$DayID\" >\n";
#	print "	<INPUT TYPE=\"hidden\" NAME=\"SEXID\" value=\"$SexID\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"HNAME\" value=\"$CHname\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"EMAIL\" value=\"$CEmail\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"PASS\" value=\"$CPass\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"age\" value=\"$age\" >\n";
	print "	<INPUT TYPE=\"hidden\" NAME=\"adspd\" value=\"$adspd\" >\n";

	print "	<INPUT TYPE=\"hidden\" NAME=\"YKOKUMGZ\" value=\"$YKOKUMGZChk\" >\n";



#	print "		<img src=$PCIMAGFILE/tittle.gif  border=0>\n";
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
	print "                    <p align=\"center\"><br>\n";
	print "                      <font size=\"1\">(セキュリティで守られておりますのでご安心下さい・・・）</font> \n";
	print "                    </p>\n";
	print "                    <blockquote> \n";
	print "                      <table width=\"440\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
	print "                        <tr> \n";
	print "                          <td colspan=\"2\"> \n";
	print "                            <p>\n";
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

	print "                              <font size=\"2\"><b></b></font> \n";
	print "                              $YKOKUMGZChknammgz \n";
	print "                              <br>\n";
	print "                              <br>\n";
#規約の挿入
#	print "<SCRIPT language=JavaScript>\n";
#	print "<!--\n";
#	print "function doKiyakuOk()\n";
#	print "{\n";
#	print "	document.Form.ok1.value = 'これで 登録確定 します';\n";
#	print "}\n";
#	print "function doKiyakuCancel()\n";
#	print "{\n";
#	print "	document.Form.ok1.value = 'キャンセル';\n";
#	print "}\n";
#	print "//-->\n";
#	print "</SCRIPT>\n";
#
#	print "                      <p align=\"center\"><font size=\"2\">(以下の規約をお読みください）</font></p>\n";
#	print "                      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
#	print "                        <tr> \n";
#	print "                        <td> \n";
#
#	#print "                         <textarea name=\"SETUMEI\" cols=\"100\" rows=\"10\">\n";
#	print "                         <textarea name=\"SETUMEI\" cols=\"50\" rows=\"10\">\n";
#
#	$Template = "kiyakutext.htm";
#	open (FH,"<$Template");
#	#print "Content-type: text/html\n\n";
#	while (<FH>){
#		print;
#	}
#
#	#print "                           \n";
#	print "                         </textarea>\n";
#
#	print "                        </td> \n";
#	print "                        </tr>\n";
#	print "                      </table>\n";
#
#	print "                      <p align=\"center\">\n";
#	print "		 <input type=\"radio\" name=\"KIYAKUOK\" value=\"SURU\" onClick=doKiyakuOk() checked> 同意する\n";
#	print "		 <input type=\"radio\" name=\"KIYAKUOK\" value=\"SINAI\" onClick=doKiyakuCancel() > 同意しない\n";
#	print "                      </p>\n";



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
	print "<br />\n";
	print "携帯など、メールアドレスの受信設定で制限されている方は、「 \@anetm.com 」からのメールを許可してください。<br />\n";
	print "<br />\n";


	#フッタ表示
	DSP_FUTTA();


}
1;

