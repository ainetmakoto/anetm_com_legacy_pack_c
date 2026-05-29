#!/usr/local/bin/perl
##########################################
#  デベロッパーツール表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_DTMEMBTRK {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();


	#前回のデベロッパーツールの内容初期化
	$ZMelmagx='';

	if (length($OderID) eq 0 ){
	#新規作成


        	$OderID = '';
        	$Odersts = '';
        	$Dmsubject = '';
        	$Dmcount = 0;

        	$Nkyymd = '';
        	$Nkytim = '';



		$Sinkiflg=1;



	}else{
	#２回目の新規登録

	#デベロッパーツールに、変更という概念はない。
	


		#デフォルトは前回の内容をセットする


		$Sinkiflg=2;


		#過去のデベロッパーツール者のハンドル名一覧を表示します。
		$PistrMEMBID=$MembID;
		SQL_CHK_6180_MEMBID();
		$sthu = $sth;
		if ($intRet eq 0){
		#ユーザー該当なし


			$Sinkiflg=1;

	        	$OderID = '';
	        	$Odersts = '';
	        	$Dmsubject = '';
	        	$Dmcount = 0;

	        	$Nkyymd = '';
	        	$Nkytim = '';


		}else{
		#ユーザー該当あり


			$ref = $sthu->fetchrow_hashref();

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#本人のアドレスを抜き取るためのID
	        	$MembID = $ref->{'MEMBID'};



		}


		$PistrTAGSTR = $Dmsubject;
		COV_TAGSTR();
		$TDmsubject=$PistrTAGSTR;


		#前回のデベロッパーツールの内容をい取得（デベロッパーツール配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_6181_ODERID();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				$Vmail .= "\n";
			}

		       	$Melmagx = $ref->{'MELMAGX'};
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;



	}



	print "Content-type: text/html\n\n";



	print "<html>\n";
	print "<head>\n";

	print "<title> デベロッパーツール 募集登録ページ</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<meta name=\"description\" content=\"お得な\">\n";
	print "<meta name=\"keywords\" content=\"開発,インターネット,懸賞,プレゼント,ゲーム,アイモード,i-mode,お得,ランキング,\">\n";

	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";

	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#CCCCFF\" leftmargin=\"0\" topmargin=\"0\" marginwidth=\"0\" marginheight=\"0\">\n";

	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_DTMEMBTRKKAKU\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$DtjanruID\"  NAME=\"DTJANRUID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td> <br>\n";


	print "      <blockquote> \n";
	print "        <p><font size=\"3\"><b>◆ デベロッパーツール登録ページ◆<br>\n";
	print "          </b></font></p>\n";
	print "        <hr>\n";
	print "        <blockquote> \n";
	print "          <p><font size=\"2\">デベロッパーツール 募集登録フォームは全項目必須となっております。必ず全項目ご記入頂きますようお願い致します。<br>\n";
	print "            </font></p>\n";
	print "        </blockquote>\n";



	print "        <hr>\n";
	print "        <blockquote> \n";



	print "              <table width=\"75%\" border=\"0\" height=\"50\"> \n";
	print "                <tr> \n";
	print "                  <td > デベロッパーツールの内容を下記に入力お願いします  </td>\n";
	print "                </tr>\n";
	print "              </table> \n";


	print "          デベロッパーツール ジャンル は？<br>\n";
	print "                    <select size=\"1\" name=\"DTJANRUID\">\n";
	SQL_CHK_6411_DTJANRUIDALLORDERDTJANRUID();
	#件数の獲得
	$reccount = $sth->rows;
	while($ref = $sth->fetchrow_hashref()) {
        	$SDtjanruID = $ref->{'DTJANRUID'};
        	$SDtjanrunam = $ref->{'DTJANRUNAM'};
		if ($SDtjanruID eq $ADtjanruID ) {
			print "        		<option value=$SDtjanruID selected>$SDtjanrunam</option>\n";
		}
		else {
			print "        		<option value=$SDtjanruID>$SDtjanrunam</option>\n";
		}
	}
	print "      </select>（どんなジャンル？・・・。）<br><font size=2 color=#FF0000>※必須項目です。</font><br>\n";
	print "		 <hr>\n";

	print "              <table width=\"600\" border=\"0\" > \n";

	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\"><font size=\"2\">　件名</font></td>\n";
	print "                  <td bgcolor=\"#00CCCC\"> \n";
	print "                    <input type=\"text\" name=\"DMSUBJECT\" size=\"60\" value=\"$TDmsubject\"> \n";
	print "                      <font size=\"2\"> <br>件名（ $Janrunam 募集のタイトルです。） </font>\n";
	print "                  </td>\n";
	print "                </tr>\n";


	print "                <tr> \n";
	print "                  <td bgcolor=\"#99FFFF\" height=\"20\"> \n";
	print "                    <p>   $Janrunam 募集の内容</p>\n";
	print "                    <p><br>\n";
	print "                      <font size=\"2\"> <br>（横全角35文字又は半角70文字で作成して下さい。１行ごとに改行してください。最後の行は改行しないで下さい。） </font></p>\n";
	print "                  </td>\n";

	print "                  <td bgcolor=\"#00CCCC\"> <font size=\"2\"> \n";


	#print "                    <textarea name=\"MELMAGX\" cols=\"71\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea><br>\n";
	print "                    <textarea name=\"MELMAGX\" cols=\"71\" rows=\"20\" >$ZMelmagx</textarea><br>\n";
	print "             <font size=\"2\"><font size=\"2\" color=#FF0000>一行（７１文字）ごと、改行</font>してください。文字数に制限はありません。<br>また、日本語(EUC)での入力はしないで下さい。</font>\n";
	print "                     </font></td>\n";
	print "                </tr>\n";

	print "              </table> \n";
	print "                </center> \n";

	print "            </blockquote>\n";
	print "            <p> \n";


	print "              <center>\n";

	print "                        <input type=\"submit\" name=\"Submitm\" value=\"新規登録\" >\n";
	print "                        <input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
	print "              </center>\n";

	print "            </p>\n";
	print "            <hr>\n";
	print "        </blockquote>\n";
	print "      </blockquote>\n";
	print "      <p><font size=\"2\"><br>\n";
	print "        </font></p>\n";


	print "      <p>　</p>\n";
	print "      <p><font size=\"2\">Copyright(c)2001 Ai Net Makoto 記事・情報の無断転載を禁止します。 </font></p>\n";
	print "      <p>　</p>\n";
	print "    </td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

