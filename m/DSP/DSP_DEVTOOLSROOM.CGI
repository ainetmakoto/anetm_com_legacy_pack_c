#!/usr/local/bin/perl
##########################################
#  デベロッパーツールルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_DEVTOOLSROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<title>デベロッパーツールルーム</title>\n";
	print "<meta content=text/html; charset=shift_jis http-equiv=Content-Type>\n";
	print "<meta content='Microsoft FrontPage 4.0' FrontPage 3.0 name=GENERATOR>\n";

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
	print "\n";
	print "\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	print "<center><img border=0 src=$PCIMAGFILE/devtoolstittle.gif><img border=0 src=$PCIMAGFILE/devtoolstittle2.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	print "</center> \n";

	print "<br>\n";
	print "\n";

	print "<center>\n";
	print "<a href=\"$PCCGINAME_00?SC=DSP_DTMEMBKENSAK&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">\n";
	print "<font size=5>\n";
	print "これがほしかった！<br>\n";
	print "厳選サンプルツール集<br>\n";
	print "厳選されたサンプルツール集をいますぐ検索！<br>\n";
	print "ここをクリックして、お役に立ててください！<br>\n";
	print "随時、更新中。<br>\n";
	print "</font>\n";
	print "</a>\n";
	print "</center>\n";

	print "<center>\n";
	print "<table><tr><td>\n";

	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "今後もどしどしリリースしていきマース<br>\n";
	print "<br>\n";
	#print "ただいま準備中、今しばらくお待ちください。<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "<br>\n";

	print "</td></tr></table>\n";
	print "</center>\n";


	print "<center>\n";
	print "<br>\n";
	print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";
	print "Copyright(c)2001 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

