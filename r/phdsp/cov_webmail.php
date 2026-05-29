<?php

function cov_webmail($p_text){

	///////メールの内容は、改行\n などのコードを交えた情報も当然可能###


	//以下は、ワーク変数に取り込み、処理

	$TMelmagx=$p_text;

	$WStrMelmagx=$TMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=strlen($WStrMelmagx);


	while(1) {
	    $Kseq++;
	    $SStr=substr($WStrMelmagx,$Spoint,1);
	    $SStr2=substr($WStrMelmagx,$Spoint,7);
	    $SLength=strlen($SStr);

	    if ($Spoint >= $TLength  ){
	        break;
	    }
	    $Spoint=$Spoint+$SLength;


	    $WStrMelmagx1='';

	    if ($SStr2 == 'http://' ){

	        //$Spoint=$Spoint+11;
	        $Spoint=$Spoint-2;
	        while(1) {
	            $Kseq++;
	            if ($Spoint >= $TLength  ){
	                break;
	            }

	            $Spoint=$Spoint+$SLength;
	            $SStr=substr($WStrMelmagx,$Spoint,1);

	            $SStr2=substr($WStrMelmagx,$Spoint,4);
	            $SStr3=substr($WStrMelmagx,$Spoint,2);
	            if ($SStr == ' ' || $SStr3 == '　' || $SStr2 == '<br>'){
	                break;
	            }

	            $WStrMelmagx1.= $SStr;

	        }

		$WStrMelmagx3 = $WStrMelmagx1;

//		$WStrMelmagx1=~ s/&/&amp;/ig;
//		$WStrMelmagx1=~ s/"/&quot;/ig;
//		$WStrMelmagx1=~ s/</&lt;/ig;
//		$WStrMelmagx1=~ s/>/&gt;/ig;
//		$WStrMelmagx1=~ s/ /&nbsp;/ig;
//		$WStrMelmagx1=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
//		$WStrMelmagx1=~ s/\n/<br>/ig;

		$WStrMelmagx1 = str_replace("&", "&amp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace('"', "&quot;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("<", "&lt;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace(">", "&gt;", $WStrMelmagx1);
//		$WStrMelmagx1 = str_replace(" ", "&nbsp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("\t", "&nbsp;&nbsp;&nbsp;&nbsp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("\n", "<br>", $WStrMelmagx1);


	        //$WStrMelmagx1 = "<a href=\"".$WStrMelmagx3."\" target=_blank> ".$WStrMelmagx1." </a>";

		$ttdata='';
		$ttdata .= "<a href=\"";
		$ttdata .= $WStrMelmagx3;
		$ttdata .= "\" target=_blank> ";
		$ttdata .= $WStrMelmagx1;
		$ttdata .= " </a>";

		$WStrMelmagx1 = $ttdata;

	        //$WStrMelmagx1.= $SStr."\n";

	    }else{


	        $WStrMelmagx1=$SStr;

//		$WStrMelmagx1=~ s/&/&amp;/ig;
//		$WStrMelmagx1=~ s/"/&quot;/ig;
//		$WStrMelmagx1=~ s/</&lt;/ig;
//		$WStrMelmagx1=~ s/>/&gt;/ig;
//		$WStrMelmagx1=~ s/ /&nbsp;/ig;
//		$WStrMelmagx1=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
//		$WStrMelmagx1=~ s/\n/<br>/ig;

		$WStrMelmagx1 = str_replace("&", "&amp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace('"', "&quot;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("<", "&lt;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace(">", "&gt;", $WStrMelmagx1);
//		$WStrMelmagx1 = str_replace(" ", "&nbsp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("\t", "&nbsp;&nbsp;&nbsp;&nbsp;", $WStrMelmagx1);
		$WStrMelmagx1 = str_replace("\n", "<br>", $WStrMelmagx1);


	    }

	    $WStrMelmagx2 .= $WStrMelmagx1;

	}    


	$TMelmagx=$WStrMelmagx2;

	return $TMelmagx;
}


?>

