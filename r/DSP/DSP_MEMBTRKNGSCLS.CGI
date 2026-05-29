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
	CHK_RGMMEMB();

	#宛名不明テーブルから削除します。
	SQL_DEL_6066_MEMBID();


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;



	print "Content-type: text/html\n\n";

	#ヘッダ表示
	DSP_HEAD();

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

	#フッタ表示
	DSP_FUTTA();



exit;

}
1;

