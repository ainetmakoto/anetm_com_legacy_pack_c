<?php

function sv_retxml($p_htmlbodylist,$p_tokenerr,$p_msg,$p_code){


	$xmltext='';
	


	//¬”Û
	if (strlen($p_htmlbodylist)>0){
		$xmltext .= "<data>";
		$xmltext .= "<ret>ok</ret>";
		$xmltext .= $htmlbodylist;
		$xmltext .= "<msg".$p_msg."</msg>";
		$xmltext .= "<code>".$p_code."</code>";
		$xmltext .= "</data>";
	}else if ($p_tokenerr){
		$xmltext = "<data>";
		$xmltext .= "<ret>tokenerr</ret>";
		$xmltext .= "<msg".$p_msg."</msg>";
		$xmltext .= "<code>".$p_code."</code>";
		$xmltext .= "</data>";
	}else{
		$xmltext .= "<data>";
		$xmltext .= "<ret>ng</ret>";
		$xmltext .= "<msg".$p_msg."</msg>";
		$xmltext .= "<code>".$p_code."</code>";
		$xmltext .= "</data>";
	}						
	

	return $xmltext;
}


?>

