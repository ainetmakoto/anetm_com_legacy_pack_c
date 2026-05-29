<?php
function COV_NUMTOANGO($PistrNUMTOANGO){

	//改行を含む文字列はだめです！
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

		//暗号化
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
		//失敗
			exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	

	$PistrNUMTOANGO=$Numtoango;

	return $PistrNUMTOANGO;

}

function COV_ANGOTONUM($PistrANGOTONUM){


	//改行を含む文字列はだめです！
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

		//複合化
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
		//失敗
			exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	$PistrANGOTONUM=$Angotonum;

	return $PistrANGOTONUM;

}

function COV_TAGSTR($PistrTAGSTR){

$search = array ("'<script[^>]*?>.*?</script>'si",   
                                                // javascriptを削除
                 "'<[\/\!]*?[^<>]*?>'si",  // htmlタグを削除
                 "'([\r\n])[\s]+'",  // 空白文字を削除
                 "'&(quot|#34);'i",  // htmlエンティティを置換
                 "'&(amp|#38);'i",
                 "'&(lt|#60);'i",
                 "'&(gt|#62);'i",
                 "'&(nbsp|#160);'i",
                 "'&(iexcl|#161);'i",
                 "'&(cent|#162);'i",
                 "'&(pound|#163);'i",
                 "'&(copy|#169);'i",
                 "'&#(\d+);'e");  // phpとして評価

$replace = array ("",
                  "",
                  "\\1",
                  "\"",
                  "&",
                  "<",
                  ">",
                  " ",
                  chr(161),
                  chr(162),
                  chr(163),
                  chr(169),
                  "chr(\\1)");

$text = preg_replace ($search, $replace, $PistrTAGSTR);

//	$PistrTAGSTR = preg_replace("&","&amp;",$PistrTAGSTR);
//	$PistrTAGSTR = preg_replace("\"","&quot;",$PistrTAGSTR);
//	$PistrTAGSTR = preg_replace("<","&lt;",$PistrTAGSTR);
//	$PistrTAGSTR = preg_replace(">","&gt;",$PistrTAGSTR);
//	$PistrTAGSTR = preg_replace("\n","<br>",$PistrTAGSTR);

	$PistrTAGSTR = $text;

	return $PistrTAGSTR;
}

?>
