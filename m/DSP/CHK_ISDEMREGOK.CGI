#!/usr/local/bin/perl
##########################################
#  ƒ†[ƒU[‰¼“o˜^•\Ž¦  2000.03.16
#
#	ˆø” IN   ‚È‚µ
#	ˆø” OUT  $intRet
#	
#	”õl  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ISDEMREGOK {

COV_LRTRIM_S();

$Email  =~ s/^(?:\s|$Zspace_sjis)+//o; # $str ‚ª SJIS ‚Ìê‡
$Email  =~ s/^($character_sjis*?)(?:\s|$Zspace_sjis)+$/$1/o; # $str ‚ª SJIS ‚Ìê‡
$Email =lc($Email);

if (length($Email) eq 0){
	$InputErrMsg1 = "‚…]‚‚‚‰‚ŒƒAƒhƒŒƒX‚ª‹ó”’‚Å‚·B";
	##DSP_INPUTERRMSG();

}else{


	$PistrSINGQSTR = $Email;
	COV_SINGQSTR();
	$Email=$PistrSINGQSTR;

	##ƒtƒŠ[”Å‚Ìƒrƒ“ƒSƒQ[ƒ€ŽQ‰Á”Å
	$CmpID=1;
	$Tkrchk=4;



	$PistrCMPID=$CmpID;
	$PistrEMAIL=$Email;
	SQL_CHK_MR6037_EMAILCMPID();

	if ($intRet eq 0){

		$PistrSINGQSTR = $Hname;
		COV_SINGQSTR();
		$Hname=$PistrSINGQSTR;


		$Sinkiflg=1;
		#‚f‚oƒƒO
		SQL_INS_MR6037_EMAIL();

		$PistrCMPID=$CmpID;
		$PistrEMAIL=$Email;
		SQL_CHK_MR6037_EMAILCMPID();
		if ($intRet eq 0){
		}else{

			$ref = $sth->fetchrow_hashref();
	
        		$Email = $ref->{'EMAIL'};
        		$Hname = $ref->{'HNAME'};

			require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRKCMP.CGI";
			MAIL_ISDMEMBTRKCMP();
 
		}

	}else{
		$Sinkiflg=0;
	}

}



}
1;

