<?php

$yymdyear = substr($yymd,0,4);
$yymdmonth = substr($yymd,4,2);
$yymdday = substr($yymd,6,2);
$yymdmon = '';
 if ($yymdmonth == "01"){
     $yymdmon = 'Jan';
 }else if ($yymdmonth == "02"){
     $yymdmon = 'Feb';
 }else if ($yymdmonth == "03"){
     $yymdmon = 'Mar';
 }else if ($yymdmonth == "04"){
     $yymdmon = 'Apr';
 }else if ($yymdmonth == "05"){
     $yymdmon = 'May';
 }else if ($yymdmonth == "06"){
     $yymdmon = 'Jun';
 }else if ($yymdmonth == "07"){
     $yymdmon = 'Jur';
 }else if ($yymdmonth == "08"){
     $yymdmon = 'Aug';
 }else if ($yymdmonth == "09"){
     $yymdmon = 'Sep';
 }else if ($yymdmonth == "10"){
     $yymdmon = 'Oct';
 }else if ($yymdmonth == "11"){
     $yymdmon = 'Nov';
 }else if ($yymdmonth == "12"){
     $yymdmon = 'Dec';
 }


?>