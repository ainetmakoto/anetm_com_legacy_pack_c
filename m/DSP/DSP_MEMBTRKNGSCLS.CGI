#!/usr/local/bin/perl
##########################################
#  ユーザー仮登録表示  2000.03.16
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBTRKNGSCLS {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	#宛名不明テーブルから削除します。
	SQL_DEL_6066_MEMBID();


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;



	print "Content-type: text/html\n\n";
	print "<html>\n";
	print "<head>\n";
	print "<title>バーチャルコネクション：お問い合わせありがとうございました。</title>\n";

	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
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
	print "<body bgcolor=\"#CCCCFF\">\n";
	print "<center>\n";
	print "	<img src=./images/tittle2.gif  border=0> <br><br>\n";
	print "</center>\n";
	print "<center>\n";
	print "<a href=\"./index.htm\">\n";
	print "      <script language=JavaScript>\n";
	print "<!--\n";
	print "myLine = 8;                               // 乱数の数\n";
	print "myMes = new Array(                        // 画像の設定\n";
	print "  \"<img src=./images/yoseia2.gif border=0 >\",\n";
	print "  \"<img src=./images/yoseiwaraua2.gif border=0 >\",\n";
	print "  \"<img src=./images/yoseisyocka2.gif border=0 >\",\n";
	print "  \"<img src=./images/yoseinerua2.gif border=0 >\",\n";
	print "  \"<img src=./images/seityoa1.gif border=0 >\",\n";
	print "  \"<img src=./images/seityoa2.gif border=0 >\",\n";
	print "  \"<img src=./images/seityoa3.gif border=0 >\",\n";
	print "  \"<img src=./images/seityoa4.gif border=0 >\"\n";
	print ");\n";
	print "myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める\n";
	print "document.write(myMes[myRnd]);             // タグを表示する\n";
	print "//-->\n";
	print "</script>\n";
	print "	<img src=./images/tittlesmal.gif  alt=\"バーチャルコネクション！はこちら！\" border=0>\n";
	print "		<font color=\"#FF00FF\" size=\"3\"><b>\n";
	print "		</b></font></a></font>\n";
	print "</a>\n";
	print "<center>\n";
	print "       <table border=\"1\" align=\"center\" height=\"10\" >\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">ハンドルネーム</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\" > <font size=\"1\">$THname </font></td>\n";
	print "        </tr>\n";
	print "        <tr> \n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">メールアドレス</font> </td>\n";
	print "          <td width=\"50%\" height=\"5\"> <font size=\"1\">$Email </font></td>\n";
	print "        </tr>\n";
	print "      </table>\n";
	print "<font size=4 color=#FF0000>\n";
	print "不達の状態は解除されました。<br>\n";
	print "</font >\n";
	print "              </center>\n";
	print "              <center>\n";
	print "                        このページは、このまま閉じてください。\n";
	print "              </center>\n";
	print "<center>\n";
	print "          <input type=\"button\" name=\"button\" value=\"閉じる\" onClick=javascript:window.close(); >\n";
	print "</center>\n";
	print "</body>\n";
	print "</html>\n";



exit;

}
1;

