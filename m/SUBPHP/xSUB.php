<?php
function COV_NUMTOANGO($PistrNUMTOANGO){

	//‰üs‚ðŠÜ‚Þ•¶Žš—ñ‚Í‚¾‚ß‚Å‚·I
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($PistrNUMTOANGO);

	$Numtoango="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrNUMTOANGO,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//ˆÃ†‰»
		if ($SStr == '0'){
			$SStr=$PC_ANGO_00;
		}elseif ($SStr == '1'){
			$SStr=$PC_ANGO_01;
		}elseif ($SStr == '2'){
			$SStr=$PC_ANGO_02;
		}elseif ($SStr == '3'){
			$SStr=$PC_ANGO_03;
		}elseif ($SStr == '4'){
			$SStr=$PC_ANGO_04;
		}elseif ($SStr == '5'){
			$SStr=$PC_ANGO_05;
		}elseif ($SStr == '6'){
			$SStr=$PC_ANGO_06;
		}elseif ($SStr == '7'){
			$SStr=$PC_ANGO_07;
		}elseif ($SStr == '8'){
			$SStr=$PC_ANGO_08;
		}elseif ($SStr == '9'){
			$SStr=$PC_ANGO_09;
		}else {
		//Ž¸”s
			exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	

	$PistrNUMTOANGO=$Numtoango;

	return $PistrNUMTOANGO;

}

function COV_ANGOTONUM($PistrANGOTONUM){


	//‰üs‚ðŠÜ‚Þ•¶Žš—ñ‚Í‚¾‚ß‚Å‚·I
	$Spoint=0;
	$Kseq=0;

	$TLength=strlen($PistrANGOTONUM);

	$Angotonum="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrANGOTONUM,$Spoint,1);
		$SLength=strlen($SStr);

		if ($Spoint >= $TLength  ){

			break;
		}

		$Spoint=$Spoint+$SLength;

		//•¡‡‰»
		if ($SStr == $GLOBALS["PC_ANGO_00"]){
			$SStr='0';
		}elseif ($SStr == $GLOBALS["PC_ANGO_01"]){
			$SStr='1';
		}elseif ($SStr == $GLOBALS["PC_ANGO_02"]){
			$SStr='2';
		}elseif ($SStr == $GLOBALS["PC_ANGO_03"]){
			$SStr='3';
		}elseif ($SStr == $GLOBALS["PC_ANGO_04"] or $SStr == '%'){
			$SStr='4';
		}elseif ($SStr == $GLOBALS["PC_ANGO_05"]){
			$SStr='5';
		}elseif ($SStr == $GLOBALS["PC_ANGO_06"]){
			$SStr='6';
		}elseif ($SStr == $GLOBALS["PC_ANGO_07"]){
			$SStr='7';
		}elseif ($SStr == $GLOBALS["PC_ANGO_08"]){
			$SStr='8';
		}elseif ($SStr == $GLOBALS["PC_ANGO_09"]){
			$SStr='9';
		}else {
		//Ž¸”s
			exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	$PistrANGOTONUM=$Angotonum;

	return $PistrANGOTONUM;

}

?>
