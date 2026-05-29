<?php

$daycnt = 0;
$week = array("ì˙", "åé", "âŒ", "êÖ", "ñÿ", "ã‡", "ìy");
$daystrweek= date("w", strtotime("+".$daycnt." day"  ));
$daycnt=$daycnt-$daystrweek;
if ($daystrweek == 0){
//ì˙ójì˙ÇÕëOèTìyójì˙Ç‡ï\é¶Ç∑ÇÈ
	$daycnt=$daycnt-7;
}
    echo "<table>";
    echo "  <tr>";
    echo "    <th>";
    echo "      ì˙";
    echo "    </th>";
    echo "    <th>";
    echo "      åé";
    echo "    </th>";
    echo "    <th>";
    echo "      âŒ";
    echo "    </th>";
    echo "    <th>";
    echo "      êÖ";
    echo "    </th>";
    echo "    <th>";
    echo "      ñÿ";
    echo "    </th>";
    echo "    <th>";
    echo "      ã‡";
    echo "    </th>";
    echo "    <th>";
    echo "      ìy";
    echo "    </th>";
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
    if ($daycnt>=-1){
        echo "    <td>";
        echo "      <a href=\"m.php?t=1&$calref&yymd=".$daystrparam."&hki=".$hki."\">$daystrmd</a>";
        echo "    </td>";
    }else{
        echo "    <td>";
        echo "      $daystrmd";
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
    echo "      $daystrmd";
    echo "    </td>";
    if ($daystrweek == 6){
        echo "  </tr>";
    }
    $daycnt++;
}

    echo "</table>";
?>
