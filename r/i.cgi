#!/usr/local/bin/perl
##########################################
#  メニュー表\示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################

#日本語
require 'jcode.pl';
require 'mimew.pl';
#ユーティリティ
require 'UTIL.PL';

require './SUB/SUB.CGI';

	#エンコード（シフトＪＩＳ）
	$Encoding = 'sjis';
	#キャラクタ（シフトＪＩＳ）
	$CharSet = 'Shift_JIS';
	#さらに、エンコードも行う
	#ここで、コールして処理
	parseInput($Encoding);
	#ここで処理の振り分けを行う

	#時刻を取得する
	($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) = gmtime(time + 9*60*60);
	#($sec, $min, $hour, $mday, $mon, $year,$wday,$yday,$isdst) = localtime(time);
	$year += 1900;
	$year = substr($year+10000,1,4);
	$mon = substr($mon+100+1,1,2);
	$mday = substr($mday+100,1,2);
	$hour = substr($hour+100,1,2);
	$min = substr($min+100,1,2);
	$sec = substr($sec+100,1,2);
    	$Trkymd = $year.$mon.$mday;
    	$Trktim = $hour.':'.$min.':'.$sec;

	$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";
	$week = ($y0,$y1,$y2,$y3,$y4,$y5,$y6) [$wday];
	$now = "$year/$month/$mday($week)$hour:$min";

	#フォームから値を取得する
	GET_RGMFORM();

	$UserID='';

	$Template = "index.htm";

	$Mcmcget = '<input type=hidden name=age value="">';
#	$Mcmcput = '<INPUT TYPE=hidden NAME=m value="'."$McmmembID".'">';



#クッキーに書き込みのスクリプトを記述します。
$Mcmcput='';

	$Mcmcput .= "<input type=hidden name=age value=\"\">\n";
	$Mcmcput .= "<input type=hidden name=adspd value=\"\">\n";
	$Mcmcput .= "<SCRIPT language=JavaScript>\n";
	$Mcmcput .= "<!--\n";
	$Mcmcput .= "   objDay = 30;\n";

	$Mcmcput .= "   objPATHName = \"/r/\";\n";
	$Mcmcput .= "   objDOMAINName = \"anetm.com\";\n";

	$Mcmcput .= "   \n";
	$Mcmcput .= "   setDay = new Date();\n";
	$Mcmcput .= "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	$Mcmcput .= "   strDay = setDay.toGMTString();\n";
	#$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$OyamembID');\n";

	$Mcmcput .= "   objName = \"age\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$OyamembID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "   objName = \"adspd\";\n";
	$Mcmcput .= "   document.cookie = objName + \"=\" + escape('$AdpmembID') + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";

	$Mcmcput .= "//-->\n";
	$Mcmcput .= "</SCRIPT>\n";

	





	open (FH,"<$Template");
	print "Content-type: text/html\n\n";
	while (<FH>){
		s/$Mcmcget/$Mcmcput/g;
		print;
	}




exit;

sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
