#!/usr/local/bin/perl
##########################################
#  メールマガジン購読チェック  2000.02.15
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZEMAIL {


COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str が SJIS の場合
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str が SJIS の場合
$Email =lc($Email);


	$UserEmail=$Email;


	#$PistrMGZID=$MgzID;
	#SQL_CHK_6037_MGZIDEMAILHNAME();

	$PistrMGZID=$MgzID;
	$PistrEMAIL=$Email;
	SQL_CHK_6037_EMAILMGZID();
	if ($intRet eq 0){

		if ($AC eq 'MGZAD'){
		#マガジン購読希望


			##さらに、ユーザー登録されていれば
			$PistrEMAIL=$Email;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
				SQL_INS_6037_EMAIL();
			}else{
				$ref = $sth->fetchrow_hashref();
	        		$MembID = $ref->{'MEMBID'};
				SQL_INS_6017_MEMBID();

			}




			print "Content-type: text/html\n\n";

			#ヘッダ表示
			DSP_HEAD();


			$PistrMGZID=$MgzID;
			SQL_CHK_6910_MGZID();

			$ref = $sth->fetchrow_hashref();

	        	$MgzID = $ref->{'MGZID'};
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


			#イメージの取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6914_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzimg = $ref->{'MGZIMG'};
				$Vmail .= "$Mgzimg";

			}

			$Mgzimg=$Vmail;



			#説明の取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6915_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzset = $ref->{'MGZSET'};
				$Vmail .= "$Mgzset";

			}

			$Mgzset=$Vmail;







			$PistrTRIMSTR = $Melmagnam;
			COV_TRIMSTR();
			$Melmagnam=$PistrTRIMSTR;

			$PistrTRIMSTR = $Bigmsg;
			COV_TRIMSTR();
			$Bigmsg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Url;
			COV_TRIMSTR();
			$Url=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzimg;
			COV_TRIMSTR();
			$Mgzimg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzset;
			COV_TRIMSTR();
			$Mgzset=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hksyuki;
			COV_TRIMSTR();
			$Hksyuki=$PistrTRIMSTR;



			$MSyuki='';
			if ($Hkmon eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '月曜日';
				}else{
					$MSyuki = $MSyuki.',月曜日';
				}
				$CHkmon=1;
			}else{
				$CHkmon=0;
			}
			if ($Hktue eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '火曜日';
				}else{
					$MSyuki = $MSyuki.',火曜日';
				}
				$CHktue=1;
			}else{
				$CHktue=0;
			}
			if ($Hkweb eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '水曜日';
				}else{
					$MSyuki = $MSyuki.',水曜日';
				}
				$CHkweb=1;
			}else{
				$CHkweb=0;
			}
			if ($Hkthu eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '木曜日';
				}else{
					$MSyuki = $MSyuki.',木曜日';
				}
				$CHkthu=1;
			}else{
				$CHkthu=0;
			}
			if ($Hkfri eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '金曜日';
				}else{
					$MSyuki = $MSyuki.',金曜日';
				}
				$CHkfri=1;
			}else{
				$CHkfri=0;
			}
			if ($Hksat eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '土曜日';
				}else{
					$MSyuki = $MSyuki.',土曜日';
				}
				$CHksat=1;
			}else{
				$CHksat=0;
			}
			if ($Hksun eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '日曜日';
				}else{
					$MSyuki = $MSyuki.',日曜日';
				}
				$CHksun=1;
			}else{
				$CHksun=0;
			}



			$PistrTAGSTR = $Melmagnam;
			COV_TAGSTR();
			$TMelmagnam=$PistrTAGSTR;

			$PistrTAGSTR = $Bigmsg;
			COV_TAGSTR();
			$TBigmsg=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Url;
			COV_TAGSTR();
			$TUrl=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzimg;
			COV_TAGSTR();
			$TMgzimg=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzset;
			COV_TAGSTR();
			$TMgzset=$PistrTAGSTR;

			$PistrTAGSTR = $Hksyuki;
			COV_TAGSTR();
			$THksyuki=$PistrTAGSTR;


			$MgzIDChk="";
			#ユーザーがこのマガジンを購読しているかをチェックします。
			$PistrMEMBID=$MembID;
			$PistrMGZID=$MgzID;
			SQL_CHK_6017_MEMBIDMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし
			
			}else{
				$MgzIDChk='checked';
			}

			print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
			print "        <tr bgcolor=\"#FF66CC\"> \n";
			print "          <td colspan=\"2\"> \n";
			print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td height=\"198\" width=\"34%\"> \n";
			print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




			#イメージファイルを改行で分解取得する
			$Kseq=0;
			$Spoint=0;

			$PistrDQKSTR=$Mgzimg;
			COV_DQKSTR();
			$Mgzimg=$PistrDQKSTR;

			$TLength=sub_p16strlength($Mgzimg);

			$EFlg=0;

			while(1) {
				$Kseq++;
				$SStr=substr($Mgzimg,$Spoint,1);
				$SStr2=substr($Mgzimg,$Spoint,16);
				$SLength=sub_p16strlength($SStr);

				if ($Spoint >= $TLength  ){
					last;
				}
				$Spoint=$Spoint+$SLength;


				if ($SStr2 eq "<MAKORIN_KAIGYO>"){


					#$PistrTAGSTR = $Mgzimgs;
					#COV_TAGSTR();
					#$TMgzimg=$PistrTAGSTR;

					$EFlg=1;


					$PistrTRIMSTR = $Mgzimgs;
					COV_TRIMSTR();
					$Mgzimgs=$PistrTRIMSTR;

					if (sub_p16strlength($Mgzimgs) eq 0){
					#イメージなし				
					}else{
						print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

					}

					$Mgzimgs="";
					$Spoint=$Spoint+15;

				}

				if ($EFlg eq 0){

					$Mgzimgs=$Mgzimgs.$SStr;
				}
				$EFlg=0;	
			
			}	


			print "            </a></div>\n";
			print "          </td>\n";
			print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
			print "            <div align=\"center\"> \n";
			print "              <p><br>\n";
			print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
			print "              <p><font size=\"2\">\n";

			print "$TMgzset\n";

			print "               </font></p>\n";
			print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
			print "                <tr> \n";
			print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
			print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
			print "                </tr>\n";
			print "              </table>\n";
			print "              </div>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "      </table>\n";

			print "        <blockquote> \n";

			print "            <p>\n";
			print "              <b>E-mailアドレス</b>： \n";
			print "              <a href=mailto:$Email\">$Email</a>\n";
			print "              <br>\n";
			print "              <b>URL</b>：\n";
			print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
			print "              <br>\n";
			print "            </p>\n";


			print "            </blockquote> \n";

			print "      <font size=5>\n";

			print "      <p>　</p>\n";
			print "      <p> メールマガジンのご購読ありがとうございます。</p>\n";
			print "      <p> 次回から、 $UserEmail 宛てに配送させていただきます。</p>\n";
			print "      <p>　</p>\n";

			print "      </font>\n";

			print "      <p>　</p>\n";

			#フッタ表示
			DSP_FUTTA();


		}else{
		#マガジン解除希望


			##さらに、ユーザー登録されていれば
			$PistrEMAIL=$Email;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
			}else{
				$ref = $sth->fetchrow_hashref();
	        		$MembID = $ref->{'MEMBID'};
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_DEL_6017_MEMBIDMGZID();

			}


			print "Content-type: text/html\n\n";

			#ヘッダ表示
			DSP_HEAD();


			$PistrMGZID=$MgzID;
			SQL_CHK_6910_MGZID();

			$ref = $sth->fetchrow_hashref();

	        	$MgzID = $ref->{'MGZID'};
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


			#イメージの取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6914_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzimg = $ref->{'MGZIMG'};
				$Vmail .= "$Mgzimg";

			}

			$Mgzimg=$Vmail;



			#説明の取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6915_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzset = $ref->{'MGZSET'};
				$Vmail .= "$Mgzset";

			}

			$Mgzset=$Vmail;







			$PistrTRIMSTR = $Melmagnam;
			COV_TRIMSTR();
			$Melmagnam=$PistrTRIMSTR;

			$PistrTRIMSTR = $Bigmsg;
			COV_TRIMSTR();
			$Bigmsg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Url;
			COV_TRIMSTR();
			$Url=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzimg;
			COV_TRIMSTR();
			$Mgzimg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzset;
			COV_TRIMSTR();
			$Mgzset=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hksyuki;
			COV_TRIMSTR();
			$Hksyuki=$PistrTRIMSTR;



			$MSyuki='';
			if ($Hkmon eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '月曜日';
				}else{
					$MSyuki = $MSyuki.',月曜日';
				}
				$CHkmon=1;
			}else{
				$CHkmon=0;
			}
			if ($Hktue eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '火曜日';
				}else{
					$MSyuki = $MSyuki.',火曜日';
				}
				$CHktue=1;
			}else{
				$CHktue=0;
			}
			if ($Hkweb eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '水曜日';
				}else{
					$MSyuki = $MSyuki.',水曜日';
				}
				$CHkweb=1;
			}else{
				$CHkweb=0;
			}
			if ($Hkthu eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '木曜日';
				}else{
					$MSyuki = $MSyuki.',木曜日';
				}
				$CHkthu=1;
			}else{
				$CHkthu=0;
			}
			if ($Hkfri eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '金曜日';
				}else{
					$MSyuki = $MSyuki.',金曜日';
				}
				$CHkfri=1;
			}else{
				$CHkfri=0;
			}
			if ($Hksat eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '土曜日';
				}else{
					$MSyuki = $MSyuki.',土曜日';
				}
				$CHksat=1;
			}else{
				$CHksat=0;
			}
			if ($Hksun eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '日曜日';
				}else{
					$MSyuki = $MSyuki.',日曜日';
				}
				$CHksun=1;
			}else{
				$CHksun=0;
			}



			$PistrTAGSTR = $Melmagnam;
			COV_TAGSTR();
			$TMelmagnam=$PistrTAGSTR;

			$PistrTAGSTR = $Bigmsg;
			COV_TAGSTR();
			$TBigmsg=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Url;
			COV_TAGSTR();
			$TUrl=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzimg;
			COV_TAGSTR();
			$TMgzimg=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzset;
			COV_TAGSTR();
			$TMgzset=$PistrTAGSTR;

			$PistrTAGSTR = $Hksyuki;
			COV_TAGSTR();
			$THksyuki=$PistrTAGSTR;


			$MgzIDChk="";
			#ユーザーがこのマガジンを購読しているかをチェックします。
			$PistrMEMBID=$MembID;
			$PistrMGZID=$MgzID;
			SQL_CHK_6017_MEMBIDMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし
			
			}else{
				$MgzIDChk='checked';
			}

			print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
			print "        <tr bgcolor=\"#FF66CC\"> \n";
			print "          <td colspan=\"2\"> \n";
			print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td height=\"198\" width=\"34%\"> \n";
			print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




			#イメージファイルを改行で分解取得する
			$Kseq=0;
			$Spoint=0;

			$PistrDQKSTR=$Mgzimg;
			COV_DQKSTR();
			$Mgzimg=$PistrDQKSTR;

			$TLength=sub_p16strlength($Mgzimg);

			$EFlg=0;

			while(1) {
				$Kseq++;
				$SStr=substr($Mgzimg,$Spoint,1);
				$SStr2=substr($Mgzimg,$Spoint,16);
				$SLength=sub_p16strlength($SStr);

				if ($Spoint >= $TLength  ){
					last;
				}
				$Spoint=$Spoint+$SLength;


				if ($SStr2 eq "<MAKORIN_KAIGYO>"){


					#$PistrTAGSTR = $Mgzimgs;
					#COV_TAGSTR();
					#$TMgzimg=$PistrTAGSTR;

					$EFlg=1;


					$PistrTRIMSTR = $Mgzimgs;
					COV_TRIMSTR();
					$Mgzimgs=$PistrTRIMSTR;

					if (sub_p16strlength($Mgzimgs) eq 0){
					#イメージなし				
					}else{
						print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

					}

					$Mgzimgs="";
					$Spoint=$Spoint+15;

				}

				if ($EFlg eq 0){

					$Mgzimgs=$Mgzimgs.$SStr;
				}
				$EFlg=0;	
			
			}	


			print "            </a></div>\n";
			print "          </td>\n";
			print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
			print "            <div align=\"center\"> \n";
			print "              <p><br>\n";
			print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
			print "              <p><font size=\"2\">\n";

			print "$TMgzset\n";

			print "               </font></p>\n";
			print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
			print "                <tr> \n";
			print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
			print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
			print "                </tr>\n";
			print "              </table>\n";
			print "              </div>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "      </table>\n";

			print "        <blockquote> \n";

			print "            <p>\n";
			print "              <b>E-mailアドレス</b>： \n";
			print "              <a href=mailto:$Email\">$Email</a>\n";
			print "              <br>\n";
			print "              <b>URL</b>：\n";
			print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
			print "              <br>\n";
			print "            </p>\n";

			print "      <font size=5>\n";

			print "      <p>　</p>\n";
			print "      <p> メールマガジンの解除を行いました。</p>\n";
			print "      <p> すでに、 $UserEmail は解除されています。</p>\n";
			print "      <p>　</p>\n";

			print "      </font>\n";

			print "            </blockquote> \n";


			print "      <p>　</p>\n";

			#フッタ表示
			DSP_FUTTA();


		}



	}else{

		if ($AC eq 'MGZAD'){
		#マガジン購読希望



			##さらに、ユーザー登録されていれば
			$PistrEMAIL=$Email;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
				SQL_INS_6037_EMAIL();
			}else{
				$ref = $sth->fetchrow_hashref();
	        		$MembID = $ref->{'MEMBID'};

				SQL_DEL_6037_MGZIDEMAIL();

				SQL_INS_6017_MEMBID();

			}




			print "Content-type: text/html\n\n";

			#ヘッダ表示
			DSP_HEAD();


			$PistrMGZID=$MgzID;
			SQL_CHK_6910_MGZID();

			$ref = $sth->fetchrow_hashref();

	        	$MgzID = $ref->{'MGZID'};
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


			#イメージの取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6914_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzimg = $ref->{'MGZIMG'};
				$Vmail .= "$Mgzimg";

			}

			$Mgzimg=$Vmail;



			#説明の取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6915_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzset = $ref->{'MGZSET'};
				$Vmail .= "$Mgzset";

			}

			$Mgzset=$Vmail;







			$PistrTRIMSTR = $Melmagnam;
			COV_TRIMSTR();
			$Melmagnam=$PistrTRIMSTR;

			$PistrTRIMSTR = $Bigmsg;
			COV_TRIMSTR();
			$Bigmsg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Url;
			COV_TRIMSTR();
			$Url=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzimg;
			COV_TRIMSTR();
			$Mgzimg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzset;
			COV_TRIMSTR();
			$Mgzset=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hksyuki;
			COV_TRIMSTR();
			$Hksyuki=$PistrTRIMSTR;



			$MSyuki='';
			if ($Hkmon eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '月曜日';
				}else{
					$MSyuki = $MSyuki.',月曜日';
				}
				$CHkmon=1;
			}else{
				$CHkmon=0;
			}
			if ($Hktue eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '火曜日';
				}else{
					$MSyuki = $MSyuki.',火曜日';
				}
				$CHktue=1;
			}else{
				$CHktue=0;
			}
			if ($Hkweb eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '水曜日';
				}else{
					$MSyuki = $MSyuki.',水曜日';
				}
				$CHkweb=1;
			}else{
				$CHkweb=0;
			}
			if ($Hkthu eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '木曜日';
				}else{
					$MSyuki = $MSyuki.',木曜日';
				}
				$CHkthu=1;
			}else{
				$CHkthu=0;
			}
			if ($Hkfri eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '金曜日';
				}else{
					$MSyuki = $MSyuki.',金曜日';
				}
				$CHkfri=1;
			}else{
				$CHkfri=0;
			}
			if ($Hksat eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '土曜日';
				}else{
					$MSyuki = $MSyuki.',土曜日';
				}
				$CHksat=1;
			}else{
				$CHksat=0;
			}
			if ($Hksun eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '日曜日';
				}else{
					$MSyuki = $MSyuki.',日曜日';
				}
				$CHksun=1;
			}else{
				$CHksun=0;
			}



			$PistrTAGSTR = $Melmagnam;
			COV_TAGSTR();
			$TMelmagnam=$PistrTAGSTR;

			$PistrTAGSTR = $Bigmsg;
			COV_TAGSTR();
			$TBigmsg=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Url;
			COV_TAGSTR();
			$TUrl=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzimg;
			COV_TAGSTR();
			$TMgzimg=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzset;
			COV_TAGSTR();
			$TMgzset=$PistrTAGSTR;

			$PistrTAGSTR = $Hksyuki;
			COV_TAGSTR();
			$THksyuki=$PistrTAGSTR;


			$MgzIDChk="";
			#ユーザーがこのマガジンを購読しているかをチェックします。
			$PistrMEMBID=$MembID;
			$PistrMGZID=$MgzID;
			SQL_CHK_6017_MEMBIDMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし
			
			}else{
				$MgzIDChk='checked';
			}

			print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
			print "        <tr bgcolor=\"#FF66CC\"> \n";
			print "          <td colspan=\"2\"> \n";
			print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td height=\"198\" width=\"34%\"> \n";
			print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




			#イメージファイルを改行で分解取得する
			$Kseq=0;
			$Spoint=0;

			$PistrDQKSTR=$Mgzimg;
			COV_DQKSTR();
			$Mgzimg=$PistrDQKSTR;

			$TLength=sub_p16strlength($Mgzimg);

			$EFlg=0;

			while(1) {
				$Kseq++;
				$SStr=substr($Mgzimg,$Spoint,1);
				$SStr2=substr($Mgzimg,$Spoint,16);
				$SLength=sub_p16strlength($SStr);

				if ($Spoint >= $TLength  ){
					last;
				}
				$Spoint=$Spoint+$SLength;


				if ($SStr2 eq "<MAKORIN_KAIGYO>"){


					#$PistrTAGSTR = $Mgzimgs;
					#COV_TAGSTR();
					#$TMgzimg=$PistrTAGSTR;

					$EFlg=1;


					$PistrTRIMSTR = $Mgzimgs;
					COV_TRIMSTR();
					$Mgzimgs=$PistrTRIMSTR;

					if (sub_p16strlength($Mgzimgs) eq 0){
					#イメージなし				
					}else{
						print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

					}

					$Mgzimgs="";
					$Spoint=$Spoint+15;

				}

				if ($EFlg eq 0){

					$Mgzimgs=$Mgzimgs.$SStr;
				}
				$EFlg=0;	
			
			}	


			print "            </a></div>\n";
			print "          </td>\n";
			print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
			print "            <div align=\"center\"> \n";
			print "              <p><br>\n";
			print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
			print "              <p><font size=\"2\">\n";

			print "$TMgzset\n";

			print "               </font></p>\n";
			print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
			print "                <tr> \n";
			print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
			print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
			print "                </tr>\n";
			print "              </table>\n";
			print "              </div>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "      </table>\n";

			print "        <blockquote> \n";

			print "            <p>\n";
			print "              <b>E-mailアドレス</b>： \n";
			print "              <a href=mailto:$Email\">$Email</a>\n";
			print "              <br>\n";
			print "              <b>URL</b>：\n";
			print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
			print "              <br>\n";
			print "            </p>\n";

			print "      <font size=5>\n";

			print "      <p>　</p>\n";
			print "      <p> メールマガジンのご購読ありがとうございます。</p>\n";
			print "      <p> すでに、 $UserEmail は登録されております。</p>\n";
			print "      <p>　</p>\n";

			print "      </font>\n";

			print "            </blockquote> \n";


			print "      <p>　</p>\n";

			#フッタ表示
			DSP_FUTTA();

		}else{
		#マガジン解除希望

			SQL_DEL_6037_MGZIDEMAIL();

			##さらに、ユーザー登録されていれば
			$PistrEMAIL=$Email;
			SQL_CHK_6010_EMAIL();
			if ($intRet eq 0){
			}else{
				$ref = $sth->fetchrow_hashref();
	        		$MembID = $ref->{'MEMBID'};
				$PistrMEMBID=$MembID;
				$PistrMGZID=$MgzID;
				SQL_DEL_6017_MEMBIDMGZID();

			}

			print "Content-type: text/html\n\n";

			#ヘッダ表示
			DSP_HEAD();


			$PistrMGZID=$MgzID;
			SQL_CHK_6910_MGZID();

			$ref = $sth->fetchrow_hashref();

	        	$MgzID = $ref->{'MGZID'};
	        	$Email = $ref->{'EMAIL'};
	        	$Melmagnam = $ref->{'MELMAGNAM'};
	        	$Bigmsg = $ref->{'BIGMSG'};
	        	$Simei = $ref->{'SIMEI'};
	        	$Url = $ref->{'URL'};
		       	$Hksyuki = $ref->{'HKSYUKI'};
		       	$Hkmon = $ref->{'HKMON'};
		       	$Hktue = $ref->{'HKTUE'};
		       	$Hkweb = $ref->{'HKWEB'};
		       	$Hkthu = $ref->{'HKTHU'};
		       	$Hkfri = $ref->{'HKFRI'};
		       	$Hksat = $ref->{'HKSAT'};
		       	$Hksun = $ref->{'HKSUN'};
		       	$Nkyymd = $ref->{'NKYYMD'};
		       	$Nkytim = $ref->{'NKYTIM'};


			#イメージの取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6914_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzimg = $ref->{'MGZIMG'};
				$Vmail .= "$Mgzimg";

			}

			$Mgzimg=$Vmail;



			#説明の取得

			$Vmail = '';

			$PistrMGZID=$MgzID;
			SQL_CHK_6915_MGZID();
			$Kair=0;
			while($ref = $sth->fetchrow_hashref()) {

				$Kair++;
				if ($Kair eq 1){
				}else{
					$Vmail .= "\n";
				}

			       	$Mgzset = $ref->{'MGZSET'};
				$Vmail .= "$Mgzset";

			}

			$Mgzset=$Vmail;







			$PistrTRIMSTR = $Melmagnam;
			COV_TRIMSTR();
			$Melmagnam=$PistrTRIMSTR;

			$PistrTRIMSTR = $Bigmsg;
			COV_TRIMSTR();
			$Bigmsg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Url;
			COV_TRIMSTR();
			$Url=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzimg;
			COV_TRIMSTR();
			$Mgzimg=$PistrTRIMSTR;

			$PistrTRIMSTR = $Mgzset;
			COV_TRIMSTR();
			$Mgzset=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hksyuki;
			COV_TRIMSTR();
			$Hksyuki=$PistrTRIMSTR;



			$MSyuki='';
			if ($Hkmon eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '月曜日';
				}else{
					$MSyuki = $MSyuki.',月曜日';
				}
				$CHkmon=1;
			}else{
				$CHkmon=0;
			}
			if ($Hktue eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '火曜日';
				}else{
					$MSyuki = $MSyuki.',火曜日';
				}
				$CHktue=1;
			}else{
				$CHktue=0;
			}
			if ($Hkweb eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '水曜日';
				}else{
					$MSyuki = $MSyuki.',水曜日';
				}
				$CHkweb=1;
			}else{
				$CHkweb=0;
			}
			if ($Hkthu eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '木曜日';
				}else{
					$MSyuki = $MSyuki.',木曜日';
				}
				$CHkthu=1;
			}else{
				$CHkthu=0;
			}
			if ($Hkfri eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '金曜日';
				}else{
					$MSyuki = $MSyuki.',金曜日';
				}
				$CHkfri=1;
			}else{
				$CHkfri=0;
			}
			if ($Hksat eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '土曜日';
				}else{
					$MSyuki = $MSyuki.',土曜日';
				}
				$CHksat=1;
			}else{
				$CHksat=0;
			}
			if ($Hksun eq '1' ) {
				if (sub_p16strlength($MSyuki) eq 0){
					$MSyuki = '日曜日';
				}else{
					$MSyuki = $MSyuki.',日曜日';
				}
				$CHksun=1;
			}else{
				$CHksun=0;
			}



			$PistrTAGSTR = $Melmagnam;
			COV_TAGSTR();
			$TMelmagnam=$PistrTAGSTR;

			$PistrTAGSTR = $Bigmsg;
			COV_TAGSTR();
			$TBigmsg=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Url;
			COV_TAGSTR();
			$TUrl=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzimg;
			COV_TAGSTR();
			$TMgzimg=$PistrTAGSTR;

			$PistrTAGSTR = $Mgzset;
			COV_TAGSTR();
			$TMgzset=$PistrTAGSTR;

			$PistrTAGSTR = $Hksyuki;
			COV_TAGSTR();
			$THksyuki=$PistrTAGSTR;


			$MgzIDChk="";
			#ユーザーがこのマガジンを購読しているかをチェックします。
			$PistrMEMBID=$MembID;
			$PistrMGZID=$MgzID;
			SQL_CHK_6017_MEMBIDMGZID();
			if ($intRet eq 0){
			#ユーザー該当なし
			
			}else{
				$MgzIDChk='checked';
			}

			print "      <table width=\"70%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" align=\"center\">\n";
			print "        <tr bgcolor=\"#FF66CC\"> \n";
			print "          <td colspan=\"2\"> \n";
			print "            <p align=\"center\"><font size=\"2\"><b><font color=\"#FFFFFF\">$TMelmagnam</font></b></font></p>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "        <tr> \n";
			print "          <td height=\"198\" width=\"34%\"> \n";
			print "            <div align=\"center\"><a href=\"$TUrl\" target=\"_blank\">\n";




			#イメージファイルを改行で分解取得する
			$Kseq=0;
			$Spoint=0;

			$PistrDQKSTR=$Mgzimg;
			COV_DQKSTR();
			$Mgzimg=$PistrDQKSTR;

			$TLength=sub_p16strlength($Mgzimg);

			$EFlg=0;

			while(1) {
				$Kseq++;
				$SStr=substr($Mgzimg,$Spoint,1);
				$SStr2=substr($Mgzimg,$Spoint,16);
				$SLength=sub_p16strlength($SStr);

				if ($Spoint >= $TLength  ){
					last;
				}
				$Spoint=$Spoint+$SLength;


				if ($SStr2 eq "<MAKORIN_KAIGYO>"){


					#$PistrTAGSTR = $Mgzimgs;
					#COV_TAGSTR();
					#$TMgzimg=$PistrTAGSTR;

					$EFlg=1;


					$PistrTRIMSTR = $Mgzimgs;
					COV_TRIMSTR();
					$Mgzimgs=$PistrTRIMSTR;

					if (sub_p16strlength($Mgzimgs) eq 0){
					#イメージなし				
					}else{
						print "            <img src=\"$PCIMAGFILE/$Mgzimgs\"  border=\"0\">\n";

					}

					$Mgzimgs="";
					$Spoint=$Spoint+15;

				}

				if ($EFlg eq 0){

					$Mgzimgs=$Mgzimgs.$SStr;
				}
				$EFlg=0;	
			
			}	


			print "            </a></div>\n";
			print "          </td>\n";
			print "          <td height=\"198\" width=\"66%\" valign=\"top\"> \n";
			print "            <div align=\"center\"> \n";
			print "              <p><br>\n";
			print "                <b><font size=\"2\">$TBigmsg</font></b></p>\n";
			print "              <p><font size=\"2\">\n";

			print "$TMgzset\n";

			print "               </font></p>\n";
			print "              <table width=\"90%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#FF66CC\">\n";
			print "                <tr> \n";
			print "                  <td width=\"20%\"><font size=\"2\">配信日</font></td>\n";
			print "                  <td width=\"80%\"><font size=\"2\"> $THksyuki $MSyuki</font></td>\n";
			print "                </tr>\n";
			print "              </table>\n";
			print "              </div>\n";
			print "          </td>\n";
			print "        </tr>\n";
			print "      </table>\n";

			print "        <blockquote> \n";

			print "            <p>\n";
			print "              <b>E-mailアドレス</b>： \n";
			print "              <a href=mailto:$Email\">$Email</a>\n";
			print "              <br>\n";
			print "              <b>URL</b>：\n";
			print "              <a href=\"$TUrl\" target=\"_blank\">$TUrl</a>\n";
			print "              <br>\n";
			print "            </p>\n";

			print "      <font size=5>\n";

			print "      <p>　</p>\n";
			print "      <p> メールマガジンの解除を行いました。</p>\n";
			print "      <p> 解除は、 $UserEmail です。</p>\n";
			print "      <p>　</p>\n";

			print "      </font>\n";

			print "            </blockquote> \n";


			print "      <p>　</p>\n";


			#フッタ表示
			DSP_FUTTA();

		}

	}




}
1;

