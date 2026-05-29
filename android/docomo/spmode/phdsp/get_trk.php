<?php
//トークンを返します。
function get_trk($inpdata){

	$retstr=$inpdata;

	if ($inpdata>=0 && $inpdata<10){
	//0-9 10
	 	$retstr = chr(48+($inpdata-0));
	}
	if ($inpdata>=10 && $inpdata<35){
	//A-Z 25
	 	$retstr = chr(65+($inpdata-10));
	}
	if ($inpdata>=35 && $inpdata<60){
	//a-z 25
	 	$retstr = chr(97+($inpdata-35));
	}

	return $retstr;
}

?>
