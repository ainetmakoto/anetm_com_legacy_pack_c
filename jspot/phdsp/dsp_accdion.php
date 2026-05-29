<?php

if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));

//require("$PCMOJPATH/phdsp/chk_jspotlist.php");
//require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_top';

require("$PCMOJPATH/phdsp/dsp_head.php");


?>

<script type="text/javascript">  
function switchDisplay(btncls,btnmenu,btnhid){  
    if(document.getElementById(btnhid).value == "Close"){  
        document.getElementById(btncls).value = "{";  
        document.getElementById(btnmenu).style.display = "none";  
        document.getElementById(btnhid).value = "Open"  
    }else{  
        document.getElementById(btncls).value = "|";  
        document.getElementById(btnmenu).style.display = "block";  
        document.getElementById(btnhid).value = "Close"  
    }  
}  
</script>  

	<main>
		<div>
			<h1>–kŠC“¹</h1>
		</div>
		<div>
			<input type="button" id="btn_erea_01" value="{" onclick="switchDisplay('btn_erea_01','erea_menu_01','btn_erea_01_click');">
		</div>
		<div id="erea_menu_01" style="display:none;">
			<div>
			<p>–kŠC“¹</p>
			<p>ƒƒjƒ…[‚Q</p>
			<p>ƒƒjƒ…[‚R</p>
			</div>
		</div>
	</main>
	<span>
		<input type="hidden" id="btn_erea_01_click" value="Open">
	</span>



<ul class="syncer-acdn-parent">
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-03">–kŠC“¹</a></p>
		<ul id="syncer-acdn-03" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-01">–kŠC“¹</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-04">“Œ–k</a></p>
		<ul id="syncer-acdn-04" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-02">ÂXŒ§</a></li>
			<li><a href="#syncer-acdn-02">ŠâèŒ§</a></li>
			<li><a href="#syncer-acdn-02">H“cŒ§</a></li>
			<li><a href="#syncer-acdn-02">‹{éŒ§</a></li>
			<li><a href="#syncer-acdn-02">RŒ`Œ§</a></li>
			<li><a href="#syncer-acdn-02">•Ÿ“‡Œ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-05">ŠÖ“Œ</a></p>
		<ul id="syncer-acdn-05" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-03">ˆïéŒ§</a></li>
			<li><a href="#syncer-acdn-03">“È–ØŒ§</a></li>
			<li><a href="#syncer-acdn-03">ŒQ”nŒ§</a></li>
			<li><a href="#syncer-acdn-03">é‹ÊŒ§</a></li>
			<li><a href="#syncer-acdn-03">ç—tŒ§</a></li>
			<li><a href="#syncer-acdn-03">“Œ‹“s</a></li>
			<li><a href="#syncer-acdn-03">_“ŞìŒ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-06">’†•”</a></p>
		<ul id="syncer-acdn-06" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-04">R—œŒ§</a></li>
			<li><a href="#syncer-acdn-04">’·–ìŒ§</a></li>
			<li><a href="#syncer-acdn-04">VŠƒŒ§</a></li>
			<li><a href="#syncer-acdn-04">•xRŒ§</a></li>
			<li><a href="#syncer-acdn-04">ÎìŒ§</a></li>
			<li><a href="#syncer-acdn-04">•ŸˆäŒ§</a></li>
			<li><a href="#syncer-acdn-04">Ã‰ªŒ§</a></li>
			<li><a href="#syncer-acdn-04">Šò•ŒŒ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-07">‹ß‹E</a></p>
		<ul id="syncer-acdn-07" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-05">OdŒ§</a></li>
			<li><a href="#syncer-acdn-05"> ‰êŒ§</a></li>
			<li><a href="#syncer-acdn-05">‹“sŒ§</a></li>
			<li><a href="#syncer-acdn-05">‘åãŒ§</a></li>
			<li><a href="#syncer-acdn-05">•ºŒÉŒ§</a></li>
			<li><a href="#syncer-acdn-05">“Ş—ÇŒ§</a></li>
			<li><a href="#syncer-acdn-05">˜a‰ÌRŒ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-08">’†‘</a></p>
		<ul id="syncer-acdn-08" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-06">’¹æŒ§</a></li>
			<li><a href="#syncer-acdn-06">“‡ªŒ§</a></li>
			<li><a href="#syncer-acdn-06">‰ªRŒ§</a></li>
			<li><a href="#syncer-acdn-06">L“‡Œ§</a></li>
			<li><a href="#syncer-acdn-06">RŒûŒ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-09">l‘</a></p>
		<ul id="syncer-acdn-09" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-07">ìŒ§</a></li>
			<li><a href="#syncer-acdn-07">ˆ¤•QŒ§</a></li>
			<li><a href="#syncer-acdn-07">“¿“‡Œ§</a></li>
			<li><a href="#syncer-acdn-07">‚’mŒ§</a></li>
		</ul>
	</li>
	<li><p><a class="syncer-acdn" data-target="syncer-acdn-10">‹ãBE‰«“ê</a></p>
		<ul id="syncer-acdn-10" class="syncer-acdn-child">
			<li><a href="#syncer-acdn-08">•Ÿ‰ªŒ§</a></li>
			<li><a href="#syncer-acdn-08">²‰êŒ§</a></li>
			<li><a href="#syncer-acdn-08">’·èŒ§</a></li>
			<li><a href="#syncer-acdn-08">ŒF–{Œ§</a></li>
			<li><a href="#syncer-acdn-08">‘å•ªŒ§</a></li>
			<li><a href="#syncer-acdn-08">‹{èŒ§</a></li>
			<li><a href="#syncer-acdn-08">­™“‡Œ§</a></li>
			<li><a href="#syncer-acdn-08">‰«“êŒ§</a></li>
		</ul>
	</li>
</ul>




<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>