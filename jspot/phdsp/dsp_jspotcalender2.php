<?php

$daycnt = 0;
$week = array("ì˙", "åé", "âŒ", "êÖ", "ñÿ", "ã‡", "ìy");
$daystrweek= date("w", strtotime("+".$daycnt." day"  ));
$daycnt=$daycnt-$daystrweek;
if ($daystrweek == 0){
//ì˙ójì˙ÇÕëOèTìyójì˙Ç‡ï\é¶Ç∑ÇÈ
	$daycnt=$daycnt-7;
}
    echo "<table BORDER=\"1\" style=\"font-size: 16pt; line-height: 120%; border: solid 10px #0000ff;\">";
    echo "  <tr>";
    echo "    <td>";
    echo "      ì˙";
    echo "    </td>";
    echo "    <td>";
    echo "      åé";
    echo "    </td>";
    echo "    <td>";
    echo "      âŒ";
    echo "    </td>";
    echo "    <td>";
    echo "      êÖ";
    echo "    </td>";
    echo "    <td>";
    echo "      ñÿ";
    echo "    </td>";
    echo "    <td>";
    echo "      ã‡";
    echo "    </td>";
    echo "    <td>";
    echo "      ìy";
    echo "    </td>";
    echo "  </tr>";

while ($daycnt < 60) {
    $daystrfull= date("Y/m/d", strtotime("+".$daycnt." day"  ));
    $daystrmd= date("m/d", strtotime("+".$daycnt." day"  ));
    $daystrparam= date("Ymd", strtotime("+".$daycnt." day"  ));
    $daystrday= date("Y/m/d", strtotime("+".$daycnt." day"  ));
    $daystrweek= date("w", strtotime("+".$daycnt." day"  ));
    if ($daystrweek == 0){
        echo "  <tr>";
    }
    if ($daycnt>=0){
        echo "    <td>";
        echo "      <b>$daystrmd</b><br>";
        echo "      <a href=\"mm.php?SC=dsp_jspotreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ó\ñÒ</a>/";
        echo "      <a href=\"mm.php?SC=dsp_jspotsumreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ä«óù</a>";
        echo "    </td>";
    }else{
        echo "    <td>";
        //echo "      $daystrmd";
        echo "      <b>$daystrmd</b><br>";
        echo "      <a href=\"mm.php?SC=dsp_jspotreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ó\ñÒ</a>/";
        echo "      <a href=\"mm.php?SC=dsp_jspotsumreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ä«óù</a>";
        echo "    </td>";
    }
    if ($daystrweek == 6){
        echo "  </tr>";
    }
    //echo $daystr."<br>";
    $daycnt++;
}
$r=0;
while ($daystrweek != 6) {
    $r++;
    if ($r>7) break;
    $daystrfull= date("Y/m/d", strtotime("+".$daycnt." day"  ));
    $daystrmd= date("m/d", strtotime("+".$daycnt." day"  ));
    $daystrparam= date("Ymd", strtotime("+".$daycnt." day"  ));
    $daystrday= date("Y/m/d", strtotime("+".$daycnt." day"  ));
    $daystrweek= date("w", strtotime("+".$daycnt." day"  ));
    if ($daystrweek == 0){
        echo "  <tr>";
    }
    echo "    <td>";
    //echo "      $daystrmd";
        echo "      <b>$daystrmd</b><br>";
        echo "      <a href=\"mm.php?SC=dsp_jspotreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ó\ñÒ</a>/";
        echo "      <a href=\"mm.php?SC=dsp_jspotsumreservlist&yymd=".$daystrparam."&hki=".$hki."&$linkdelimiter\">ä«óù</a>";
    echo "    </td>";
    if ($daystrweek == 6){
        echo "  </tr>";
    }
    $daycnt++;
}

    echo "</table>";
?>
