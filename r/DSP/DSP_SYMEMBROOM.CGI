#!/usr/local/bin/perl
##########################################
#  解約表示  2000.07.26
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_SYMEMBROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	$PistrTAGSTR = $Simei;
	COV_TAGSTR();
	$TSimei=$PistrTAGSTR;

	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();


	print "<table width=\"700\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";
	print "  <tr> \n";
	print "    <td width=\"14\" align=\"left\" valign=\"top\">   </td>\n";
	print "    <td width=\"545\" align=\"left\" valign=\"top\"><!-- #BeginEditable \"body\" --> <b><font size=\"2\" color=\"#6666FF\">お友達を紹介してください。</font></b><br>\n";
	print "      <p align=\"center\"><font color=\"#FF0033\"><b>（重要）</b></font></p>\n";
	print "      <p align=\"center\"><font size=\"2\">お友達紹介は、ねずみ講ではありません。不特定多数（お友達でない方々）へ<br>\n";
	print "        無差別に送る（スパムメール）は絶対にしないでください。この様な行為をされた方は<br>\n";
	print "        即刻退会処理をさせて頂きます。それまでに獲得されたGPや賞品の当選権利等は全て無効となります。</font></p>\n";
	print "      <br>\n";



	#print "          ★「オーナープレゼント」を開始しました。2002/10 からスタートします。<br>\n";
	#print "          （今回は 10月 11月 12月 から抽選します。）<br>\n";
	print "          七福神のメールでビンゴ！へ紹介を受けた方がランキングで賞品を獲得されますと、<br>\n";
	print "          紹介していただいた方にも賞品（図書カード 2000円分）を抽選で1名様にプレゼントします。<br>\n";
	print "          (^^)/ 知らないうちに賞品が当たるかも！<br>\n";
	print "<br>\n";
	print "          年間(1/1～12/31)に一度です。<br>\n";
	print "          抽選方法「当選権を取得された<font color=#0000FF>オーナー最大36名の中で</font>累積BPの多い方」に当たります。（同順の場合は抽選です。）<br>\n";
	print "          今回の締め切り $year/12/31 発表\は ".($year+1)."/01/02 です。<br>\n";

	print "      <div align=\"center\">\n";
	print "        <p>お友達紹介<br>\n";
	print "          <br>\n";
	print "          <br>\n";
	#print "          クッキーを使用しております。７日間保存され、再度訪れた際にも紹介登録につながるようにしています。\n";
	#print "          <br>\n";
	print "        </p>\n";

	print "        <table width=\"650\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=\"#9999FF\" bgcolor=\"#FFFFFF\">\n";
	print "          <tr>\n";
	print "            <td><font color=\"#FFFFFF\"><b><font color=\"#6666FF\">お友達を紹介する広告です。貼\り付けてご使用ください。</font></b></font></td>\n";
	print "          </tr>\n";




	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";

	print "            レンタル式その１<br>\n";

	print "              <textarea name=\"MELMAGXb\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"5\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

	$Dm="";
	$Dm .= "<table  border=\"0\" cellpadding=\"0\" cellspacing=\"0\" >\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=rigth valign=bottom><img src=\"http://anetm.com/r/images/tablemaru_r1_c1.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "    <td height=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=left valign=bottom><img src=\"http://anetm.com/r/images/tablemaru_r1_c2.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td align=center valign=center >\n";
	$Dm .= "\n";
	$Dm .= "\n";
	$Dm .= "<table >\n";
	$Dm .= "<tr>\n";
	$Dm .= " <td width=200><center>\n";
	$Dm .= "<a href=\"http://anetm.com/r/i.cgi?a=$AReqmembID\" target=\"_blank\"><img src=\"http://anetm.com/r/images/rgmbnr16060_2.gif\" border=0 alt=\"(^^)/ビンゴゲームで賞品が当たる！プライベートを楽しみましょう！\"></a></center><br>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltk.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rental1.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltype2.js\" ></SCRIPT>\n";
	$Dm .= "<input type=hidden name=a value=\"$AReqmembID\">\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltype2end.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentalend.js\" ></SCRIPT>\n";
	$Dm .= "<br>七福神のメールでビンゴ！\n";
	$Dm .= " </td>\n";
	$Dm .= "</tr>\n";
	$Dm .= "</table >\n";
	$Dm .= "\n";
	$Dm .= "</td>\n";
	$Dm .= "    <td width=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=rigth valign=top><img src=\"http://anetm.com/r/images/tablemaru_r2_c1.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "    <td height=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=left valign=top><img src=\"http://anetm.com/r/images/tablemaru_r2_c2.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "</table>\n";


	print "$Dm\n";
	print "            </textarea><br>$Dm</td>\n";
	print "          </tr>\n";











	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";


	print "            レンタル式その２<br>\n";

	print "              <textarea name=\"MELMAGXb\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"5\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

	$Dm="";
	$Dm .= "<table  border=\"0\" cellpadding=\"0\" cellspacing=\"0\" >\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=rigth valign=bottom><img src=\"http://anetm.com/r/images/tablemaru_r1_c1.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "    <td height=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=left valign=bottom><img src=\"http://anetm.com/r/images/tablemaru_r1_c2.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td align=center valign=center >\n";
	$Dm .= "\n";
	$Dm .= "\n";
	$Dm .= "<table >\n";
	$Dm .= "<tr>\n";
	$Dm .= " <td width=200><center>\n";
	$Dm .= "<a href=\"http://anetm.com/r/i.cgi?a=$AReqmembID\" target=\"_blank\"><img src=\"http://anetm.com/r/images/rgmbnr16060_2.gif\" border=0 alt=\"(^^)/ビンゴゲームで賞品が当たる！プライベートを楽しみましょう！\"></a></center><br>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltk.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rental1_01.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltype2_01.js\" ></SCRIPT>\n";
	$Dm .= "<input type=hidden name=a value=\"$AReqmembID\">\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentaltype2end.js\" ></SCRIPT>\n";
	$Dm .= "<SCRIPT language=javascript src=\"http://anetm.com/r/rentalend_01.js\" ></SCRIPT>\n";
	$Dm .= "<br>七福神のメールでビンゴ！\n";
	$Dm .= " </td>\n";
	$Dm .= "</tr>\n";
	$Dm .= "</table >\n";
	$Dm .= "\n";
	$Dm .= "</td>\n";
	$Dm .= "    <td width=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "  <tr>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=rigth valign=top><img src=\"http://anetm.com/r/images/tablemaru_r2_c1.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "    <td height=\"10\" bgcolor=\"#009900\"></td>\n";
	$Dm .= "    <td width=\"10\" height=\"10\" bgcolor=\"#FFFFFF\" align=left valign=top><img src=\"http://anetm.com/r/images/tablemaru_r2_c2.gif\" width=\"10\" height=\"10\"></td>\n";
	$Dm .= "  </tr>\n";
	$Dm .= "</table>\n";


	print "$Dm\n";
	print "            </textarea><br>$Dm</td>\n";
	print "          </tr>\n";















	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";

	print "            バナー<br>\n";

	print "              <textarea name=\"MELMAGXb\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"5\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

$Dm="";
$Dm .="<a href=\"$PCSSL_20/i.cgi?o=$AReqmembID\" target=\"_blank\"><img src=\"$PCSSL_20/images/rgmbnr.gif\" alt=\"(^^)/ビンゴゲームで賞品が当たる！プライベートを楽しみましょう！ここをクリック!\" border=\"0\"></a>";
#$Dm .="$PCSSL_20/i.cgi?o=$AReqmembID";

	print "$Dm\n";
	print "            </textarea><br>$Dm</td>\n";
	print "          </tr>\n";



	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";

	print "            バナー<br>\n";

	print "              <textarea name=\"MELMAGXb\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"5\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

$Dm="";
$Dm .="<a href=\"$PCSSL_20/i.cgi?o=$AReqmembID\" target=\"_blank\"><img src=\"$PCSSL_20/images/rgmbnr12060.gif\" alt=\"(^^)/ビンゴゲームで賞品が当たる！ここをクリック!\" border=\"0\"></a>";
#$Dm .="$PCSSL_20/i.cgi?o=$AReqmembID";

	print "$Dm\n";
	print "            </textarea><br>$Dm</td>\n";
	print "          </tr>\n";



	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";

	print "            テキストリンク<br>\n";

	print "              <textarea name=\"MELMAGXt\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"5\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

$Dm="";
$Dm .="<a href=\"$PCSSL_20/i.cgi?o=$AReqmembID\" target=\"_blank\">(^^)/ビンゴゲームで賞品が当たる！プライベートを楽しみましょう！</a>";
#$Dm .="$PCSSL_20/i.cgi?o=$AReqmembID";

	print "$Dm\n";
	print "            </textarea><br>$Dm</td>\n";
	print "          </tr>\n";

	print "          <tr>\n";
	print "            <td>\n";
	print "            <br>\n";


	print "            メール<br>\n";


	print "              <textarea name=\"MELMAGXm\" cols=\"84\" style=\"font-family:ＭＳ ゴシック, \n";
	print "Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\" onFocus=\"this.style.backgroundColor='#CCCCFF'\" \n";
	print "onBlur=\"this.style.backgroundColor='#FFFFFF'\"  rows=\"10\"  wrap=hard>\n";

	#リクエステムのメンバーＩＤをセット
	$ReqmembID = $MembID;

	#さらに、リクエステムのメンバーＩＤの先頭０をカットします。
	$ReqmembID=$ReqmembID+0;

	$PistrNUMTOANGO=$ReqmembID;
	COV_NUMTOANGO();
	$AReqmembID=$PistrNUMTOANGO;

$Dm="";
$Dm .= "";
$Dm .= "━━ (^^)/ 【特選記事】 ━━━━━━━━━━━━━━━━━━━━━━\n";
$Dm .= "┏━┓┏━┓┏━┓┏━┓┏━┓ビンゴゲームで賞品獲得できる！\n";
$Dm .= "┃図┃┃書┃┃カ┃┃ー┃┃ド┃無料のサービスです！息抜きにどうぞっ！\n";
$Dm .= "┗━┛┗━┛┗━┛┗━┛┗━┛参加は、下記URLまで \n";
$Dm .= " $PCSSL_20/i.cgi?o=$AReqmembID\n";
$Dm .= "月間ＢＰランキングで、図書カード 2,000円分 を３名様にプレゼント！\n";
$Dm .= "１位 , ２位 , ３３位 の方（同順の場合は抽選です。）\n";
$Dm .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

#$Dm .="$PCSSL_20/i.cgi?o=$AReqmembID";

	print "$Dm\n";
	print "</textarea></td>\n";
	print "          </tr>\n";


	print "        </table>\n";



	print "<br>\n";
	print "        <br>\n";
	print "        <br>\n";
	print "      </div>\n";


#	print "          ★「スピードプロモーション」で「オーナー収益」を開始しました。2003/10 からスタートしました。<br>\n";
#	print "          無料で参加できます。<br>\n";
#	print "<br>\n";
#	print "          「スピードプロモーション」で「オーナー収益」では、永続的な報酬が得られるチャンスが発生します。<br>\n";
#	print "           <a href=\"http://anetm.com/ad/\" target=\"_blank\">参加方法は、ここをクリックしてから、手続きをお願い致します。</a><br>\n";
#	print "           ※メールアドレスは、七福神のメールでビンゴ！でご使用のものと同じものをお使いください。<br>\n";
#	print "           すでに、七福神のメールでビンゴ！で、お友達紹介者がいた場合に、お客様のメリットが拡大します。<br>\n";
#	print "<br>\n";
#	print "<br>\n";
#	print "<br>\n";
#	print "          ★「スピードプロモーション」で「七福神のレンタル」を開始しました。2003/10 からスタートしました。<br>\n";
#	print "          無料で参加できます。<br>\n";
#	print "<br>\n";
#	print "          「スピードプロモーション」で「七福神のレンタル」では、懸賞つきエンタメサイトのオーナーとなる事ができ、<br>\n";
#	print "           七福神のメールでビンゴ！の一部の機能\を使用できます。<br>\n";
#	print "           この機能\を利用して頂けると、お客様の広告収益のチャンスが拡大します。<br>\n";
#	print "           お客様の広告収益の手助けを七福神メールでビンゴ！のシステムが行います。<br>\n";
#	print "           <a href=\"http://anetm.com/ad/\" target=\"_blank\">参加方法は、ここをクリックしてから、手続きをお願い致します。</a><br>\n";
#	print "           ※メールアドレスは、七福神メールでビンゴ！でご使用のものと同じものをお使いください。<br>\n";
#	print "           すでに、七福神メールでビンゴ！で、お友達紹介者がいた場合に、お客様のメリットが拡大します。<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	#print "※すでにバーチャルコネクションのオーナーである場合でも、お客様のメールアドレスで判別して、オーナーを認識していますのでご安心ください。<br>\n";
	print "<br>\n";

	print "      <!-- #EndEditable --></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "<p>  </p>\n";

	#フッタ表示
	DSP_FUTTA();




}
1;

