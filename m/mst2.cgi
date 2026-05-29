#!/usr/local/bin/perl
##########################################
#  Ｒｅｑｕｅｓｔｅｍ メイン　ＣＧＩ  2000.03.25
#  
#  			requestem
#  			Makoto.Tsurumaru
##########################################

##モジュールのパス
##Mod_Perl では、フルパスで指定したほうが無難であることが判明。
##相対パスでは、うまくいかない場合がある
##これは、Mod_Perl のバグです。 2001/01/18 鶴丸調査

#$PCMOJPATH='/home/homepage/public_html/l/o';
$PCMOJPATH='/home/homepage/public_html/m';

#push(@INC, "/home/homepage/public_html/l/o");


	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メッセージ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "$now <br>\n";
	print "$ld_ave<br> \n";
	print "$ld_ping<br> \n";
	print "$ShPing<br> \n";
	print "$ld_pingret<br> \n";
	print "$ld_last<br> \n";
	print "$ShLast<br> \n";
	print "</body>\n";
	print "</HTML>\n";


exit;
