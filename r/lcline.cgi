#!/usr/local/bin/perl
##########################################
#  メインルーチン  2001.06.01
#  
#  			AiNetMakoto
#  			Makoto.Tsurumaru
##########################################


	$Bingo1=0;
	$Bingo2=0;
	$Bingo3=0;

	$rrrrrrr=0;
	while(1){
		$rrrrrrr++;
		if ($rrrrrrr>5000){
			last;
		}

		$Lcline1= int(rand 12)+1;
		if ($Lcline1 < 1 or $Lcline1 >12){
			$Lcline1=7;
		}
		last;
	}


	$rrrrrrr=0;
	while(1){
		$rrrrrrr++;
		if ($rrrrrrr>5000){
			last;
		}

		$Lcline2= int(rand 12)+1;
		if ($Lcline2 < 1 or $Lcline2 >12){
			$Lcline2=8;
		}

		if ($Lcline1 eq $Lcline2 ){
		}else{
			last;
		}

	}

	$rrrrrrr=0;
	while(1){
		$rrrrrrr++;
		if ($rrrrrrr>5000){
			last;
		}

		$Lcline3= int(rand 12)+1;
		if ($Lcline3 < 1 or $Lcline3 >12){
			$Lcline3=9;
		}

		if ($Lcline1 eq $Lcline3 or $Lcline2 eq $Lcline3 ){
		}else{
			last;
		}

	}





	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>メッセージ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "サービスの状況配信　$now <br>\n";
	print "完了しました。<br> \n";

	print "1: $Lcline1<br> \n";
	print "2: $Lcline2<br> \n";
	print "3: $Lcline3<br> \n";

	print "</body>\n";
	print "</HTML>\n";


exit;

sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
