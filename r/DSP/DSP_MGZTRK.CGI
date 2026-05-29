#!/usr/local/bin/perl
##########################################
#  メニュー表示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZTRK {


	$PistrTRIMSTR = $MgzID;
	COV_TRIMSTR();
	$MgzID=$PistrTRIMSTR;


	if (sub_p16strlength($MgzID) eq 0){
	#新規ユーザー
		$MgzID=$PCSYSTEMUSER_99;

        	$Email = '';
        	$Melmagnam = '';
        	$Bigmsg = '';
        	$Simei = '';
        	$Url = 'http://';
	       	$Hksyuki = '';
	       	$Hkmon = '0';
	       	$Hktue = '0';
	       	$Hkweb = '0';
	       	$Hkthu = '0';
	       	$Hkfri = '0';
	       	$Hksat = '0';
	       	$Hksun = '0';

		$Mgzimg='';
		$Mgzset='';


		$Sinkiflg=1;


	}else{
	#情報の変更
		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		$PistrMGZID=$MgzID;
		SQL_CHK_6910_MGZID();

		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし



	        	$Email = '';
	        	$Melmagnam = '';
	        	$Bigmsg = '';
	        	$Simei = '';
	        	$Url = 'http://';
		       	$Hksyuki = '';
		       	$Hkmon = '0';
		       	$Hktue = '0';
		       	$Hkweb = '0';
		       	$Hkthu = '0';
		       	$Hkfri = '0';
		       	$Hksat = '0';
		       	$Hksun = '0';

			$Mgzimg='';
			$Mgzset='';
		



		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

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



		}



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


		#####$MgzID=$PCSYSTEMUSER_99;

	}




	print "Content-type: text/html\n\n";


	print "<html>\n";
	print "<!-- #BeginTemplate \"/Templates/ytemp3.dwt\" --> \n";
	print "<head>\n";
	print "<!-- #BeginEditable \"doctitle\" --> \n";
	print "<title>メールでビンゴ</title>\n";
	print "<!-- #EndEditable --> \n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"keywords\" content=\"アフリエイトマジック,成果報酬,エンターテイメントツール,メールマガジン支援,発行者,広告主,\">\n";
	print "<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FFFF00; font-size: 12px; text-decoration: underline ;}\n";
	print "body {\n";
	print "    scrollbar-arrow-color: #FFFFFF;\n";
	print "    scrollbar-highlight-color: #FFFFFF;\n";
	print "    scrollbar-shadow-color: #FFFFFF;\n";
	print "    scrollbar-base-color: #6633FF;\n";
	print "    scrollbar-face-color: #6633FF;\n";
	print "     }\n";
	print "  -->\n";
	print "</style>\n";
	print "<style type=\"text/css\">\n";
	print "<!--\n";
	print ".unnamed1 {  font-family: \"ＭＳ Ｐゴシック\", \"Osaka\"; font-size: 12pt; font-style: normal; color: #9999FF; background-color: #FFFFFF}\n";
	print "-->\n";
	print "</style>\n";
	print "</head>\n";
	print "<body bgcolor=\"#FFFFFF\">\n";
	print "<img src=\"images/newtitle.gif\" width=\"710\" height=\"61\" alt=\"インターネットを楽しみましょう\"> \n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_MGZTRKKAKU\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "<p> <br>\n";
	print "  <!-- #BeginEditable \"body1\" --><!-- #EndEditable --> </p>\n";
	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td width=\"14\" align=\"left\" valign=\"top\">   </td>\n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --><b><font color=\"#3366FF\" size=\"2\">メールマガジン情報登録フォームは全項目必須となっております。<br>\n";
	print "      必ず全項目ご記入頂きますようお願い致します。</font></b><br>\n";
	print "      <p><b>メールマガジン名：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"MELMAGNAM\"  size=\"80\" value=\"$Melmagnam\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>担当者名：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"SIMEI\"  size=\"40\" value=\"$Simei\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>e-mailアドレス：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"EMAIL\"  size=\"40\" value=\"$Email\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>URL：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"URL\"  size=\"80\"  value=\"$Url\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>ヘッダコメント：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"BIGMSG\"  size=\"80\" value=\"$Bigmsg\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>発行周期または備考：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> \n";
	print "        <input type=\"text\" name=\"HKSYUKI\"  size=\"80\" value=\"$Hksyuki\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
	print " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
	print " onMouseOver=\"this.focus()\" \n";
	print ">\n";
	print "        <br>\n";
	print "        <b>メールマガジン発行間隔：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> </p>\n";
	print "      <table>\n";
	print "        <tr> \n";
	print "          <td>月</td>\n";
	print "          <td>火</td>\n";
	print "          <td>水</td>\n";
	print "          <td>木</td>\n";
	print "          <td>金</td>\n";
	print "          <td>土</td>\n";
	print "          <td>日</td>\n";
	print "        </tr>\n";


	print "                <tr> \n";
	print "                <td> \n";
	if($Hkmon eq '1'){
	#チェックをつける
		print "                    <input type=\"checkbox\" name=\"HKMON\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKMON\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hktue eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKTUE\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKTUE\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hkweb eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKWEB\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKWEB\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hkthu eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKTHU\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKTHU\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hkfri eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKFRI\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKFRI\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hksat eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKSAT\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKSAT\" >\n";
	}
	print "                </td> \n";
	print "                <td> \n";
	if($Hksun eq '1'){
		print "                    <input type=\"checkbox\" name=\"HKSUN\" checked>\n";
	}else{
		print "                    <input type=\"checkbox\" name=\"HKSUN\" >\n";
	}

	print "                </td> \n";
	print "                </tr> \n";
	print "      </table>\n";
	print "      <br>\n";
	print "      <p><b>メールマガジンメールマガジンのイメージファイル：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> （購読登録ページに表示されます。） イメージファイル名だけでお願いします。 <br>\n";
	print "        イメージは、/images に格納しなければなりません。） <br>\n";
	print "        さらに、イメージは複数指定可能\です。イメージファイル名の最後は、必ず改行してください。 <br>\n";
	print "        <b></b> \n";
	print "        <textarea name=\"MGZIMG\" cols=\"80\" style=\"font-family:ＭＳ Ｐゴシック, Osaka;\n";
	print "font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\" onMouseOver=\"this.focus()\">$Mgzimg</textarea>\n";
	print "        <br>\n";
	print "        <br>\n";
	print "        <b>メールマガジンの説明・情報：</b><br>\n";
	print "          <font color=\"#9999FF\">全角で入力してください。（必須） </font><font color=\"#9999FF\"><br>\n";
	print "        </font> （購読登録ページに表\示されます。） 改行は有効です。文字数に制限はありません。 <br>\n";
	print "        <b></b> \n";
	print "        <textarea name=\"MGZSET\" cols=\"80\" style=\"font-family:ＭＳ Ｐゴシック, Osaka;\n";
	print "font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
	print " onBlur=\"this.style.backgroundColor='#FFFFFF'\" onMouseOver=\"this.focus()\">$Mgzset</textarea>\n";
	print "        <br>\n";
	print "        <br>\n";
	print "        <br>\n";
	print "            <p align=\"center\"> \n";
	print "              <input type=\"submit\" name=\"Submit\" value=\"変更する\"\n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
	print ">\n";
	print "                              <input type=\"reset\" name=\"reset\" value=\"やり直し\" \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
	print ">\n";
	print "            <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1) \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF; background-color:#9999FF; color:#FFFFFF\"\n";
	print ">\n";
	print "            </p>\n";
	print "      </p>\n";
	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "<p>  </p>\n";
	print "<img src=\"images/futta.gif\" width=\"710\" height=\"61\" alt=\"このページは著作権によって守られています\"> \n";
	print "</body>\n";
	print "<!-- #EndTemplate -->\n";
	print "</html>\n";




}
1;

