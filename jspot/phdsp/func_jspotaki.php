<?php

//ホテルプラン単位空きマーク変換
function get_jspotplanakimark($reserv,$suryo){

	$akir = $reserv / $suryo;

	$jspotplanakimark = "";
	if ($akir == 1){
		$jspotplanakimark = "";
	}else if ($akir > 0.9){
		$jspotplanakimark = "△";
	}else if ($akir > 0.7){
		$jspotplanakimark = "△";
	}else if ($akir > 0.5){
		$jspotplanakimark = "△";
	}else {
		$jspotplanakimark = "〇";
	}
	return $jspotplanakimark;
}

?>