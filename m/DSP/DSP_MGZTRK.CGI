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


	if (length($MgzID) eq 0){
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
	print "<head>\n";

	print "<title>メールマガジン登録</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"Ｒｅｑつきのお得な情報をもらって商品が貰えます。登録するとゲームやあなただけのメールマガジン情報も届きますよ！\">\n";
	print "<meta name=\"keywords\" content=\"無料,オプトイン,オプトインメール,メールマガジン,プレゼント,ゲーム,アイモード,i-mode,Ｒｅｑ,お得,ランキング,ただ,\">\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#F0FDFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "	<INPUT TYPE=hidden NAME=MGZID value=\"$MgzID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆メールマガジン情報登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\">メールマガジン情報登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";

	print "        <hr>\n";
	print "        <blockquote> \n";

	print "            <p><b>メールマガジン名</b>： \n";
	print "              <input type=\"text\" name=\"MELMAGNAM\"  value=\"$Melmagnam\">\n";
	print "              <font size=\"2\">（例：厳選サンプルツール集）</font> <br>\n";
	print "              <br>\n";
	print "              <b>担当者名</b>： \n";
	print "              <input type=\"text\" name=\"SIMEI\" value=\"$Simei\">\n";
	print "              <br>\n";
	print "              <b>E-mailアドレス</b>： \n";
	print "              <input type=\"text\" name=\"EMAIL\"  value=\"$Email\" size=25>\n";
	print "              <font size=\"2\">（半角英数　例：$PCEMAIL_R100）</font>\n";
	print "              <br>\n";
	print "              <b>URL</b>：\n";
	print "              <input type=\"text\" name=\"URL\"  value=\"$Url\" size=\"50\">\n";
	print "              <br>\n";
	print "              <b>ヘッダコメント</b>：\n";
	print "              <input type=\"text\" name=\"BIGMSG\"  value=\"$Bigmsg\" size=\"80\">\n";
	print "              <br>\n";
	print "              <b>発行周期または備考</b>：\n";
	print "              <input type=\"text\" name=\"HKSYUKI\"  value=\"$Hksyuki\" size=\"50\">\n";
	print "              <br>\n";
	print "              <br>\n";
	print "            </p>\n";

	print "                      <blockquote> \n";
	print "                        <p>●<font size=\"3\"><b><font size=\"4\">メールマガジン</font></b></font>発行間隔</p>\n";
	print "                        <blockquote> \n";
	print "                          <p> <font size=\"2\"> \n";
	#月火水木金土日でチェック	
	print "              <table>\n";
	print "                <tr> \n";
	print "                <td>月</td> \n";
	print "                <td>火</td> \n";
	print "                <td>水</td> \n";
	print "                <td>木</td> \n";
	print "                <td>金</td> \n";
	print "                <td>土</td> \n";
	print "                <td>日</td> \n";
	print "                </tr> \n";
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
	print "                <td> \n";
	print "                </tr> \n";
	print "                </table> \n";

	print "                            </font> </p>\n";
	print "                        </blockquote>\n";
	print "                      </blockquote>\n";

	print "                      <p align=\"center\">　</p>\n";
	print "                      <p align=\"center\">　</p>\n";



	print "            <p><b>メールマガジンメールマガジンのイメージファイル</b>： <font size=\"2\" >（購読登録ページに表\示されます。）</font><br> \n";
	print "<font size=\"2\" color=#FF0000>イメージファイル名だけ</font><font size=\"2\" >でお願いします。<br>イメージは、$PCSSL_80/images に格納しなければなりません。）</font><br>\n";
	print "             <font size=\"2\">さらに、イメージは複数指定可能\です。イメージファイル名の最後は、<font size=\"2\" color=#FF0000>必ず改行</font>してください。</font>\n";
	print "               </p>\n";
	print "            <p> \n";
	print "              <textarea name=\"MGZIMG\" cols=\"35\" rows=\"5\">$Mgzimg</textarea>\n";
	print "            </p>\n";


	print "            <p><b>メールマガジンの説明・情報</b>： <font size=\"2\" >（購読登録ページに表\示されます。）</font><br> \n";
	print "             <font size=\"2\">改行は有効です。文字数に制限はありません。</font>\n";
	print "               </p>\n";
	print "            <p> \n";
	print "              <textarea name=\"MGZSET\" cols=\"35\" rows=\"8\">$Mgzset</textarea>\n";
	print "            </p>\n";


	print "            </blockquote>\n";
	print "            <p> \n";
	print "                        <input type=\"button\" name=\"Submitm\" value=\"登録\"  onClick=doIt('DSP_MGZTRKKAKU','')>\n";
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "            </p>\n";
	print "            <hr>\n";
	print "            <p>　</p>\n";


	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Copyright(c)2000Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <blockquote>\n";
	print "        <blockquote> \n";
	print "          <blockquote> \n";
	print "            <p>　</p>\n";
	print "          </blockquote>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";




}
1;

