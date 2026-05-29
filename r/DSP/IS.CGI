#!/usr/local/bin/perl
##########################################
#  メニュー表\\示  2000.04.10
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub IS {

	$MembID=$PCSYSTEMUSER_99;


	$PistrTRIMSTR = $OyamembID;
	COV_TRIMSTR();
	$OyamembID = $PistrTRIMSTR;


#	if ( $OyamembID =~ /[^0-9]/ ) {
	if ( sub_p16strlength($OyamembID) eq 10 ) {
	}else{
		#半角英数字でないとき

		if (sub_p16strlength($OyamembID) eq 0){
		}else{


			$PistrANGOTONUM=$OyamembID;
			COV_ANGOTONUM();
			$AOyamembID=$PistrANGOTONUM;


			#さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
			$OyamembID=$AOyamembID;
			$OyamembID = substr($OyamembID + 10000000000,1,10);

		}

	}



	$Template = "index.htm";
	open (FH,"<$Template");
	print "Content-type: text/html\n\n";
	while (<FH>){
		print;
	}

exit;

}
1;

