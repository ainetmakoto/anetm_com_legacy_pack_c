/* Estonian initialisation for the jQuery UI date picker plugin. */
/* Written by Mart S’Tmermaa (mrts.pydev at gmail com). */
jQuery(function($){
	$.datepicker.regional['et'] = {
		closeText: 'Sulge',
		prevText: 'Eelnev',
		nextText: 'J’Crgnev',
		currentText: 'T’Cna',
		monthNames: ['Jaanuar','Veebruar','M’Crts','Aprill','Mai','Juuni',
		'Juuli','August','September','Oktoober','November','Detsember'],
		monthNamesShort: ['Jaan', 'Veebr', 'M’Crts', 'Apr', 'Mai', 'Juuni',
		'Juuli', 'Aug', 'Sept', 'Okt', 'Nov', 'Dets'],
		dayNames: ['P’[hap’Cev', 'Esmasp’Cev', 'Teisip’Cev', 'Kolmap’Cev', 'Neljap’Cev', 'Reede', 'Laup’Cev'],
		dayNamesShort: ['P’[hap', 'Esmasp', 'Teisip', 'Kolmap', 'Neljap', 'Reede', 'Laup'],
		dayNamesMin: ['P','E','T','K','N','R','L'],
		weekHeader: 'Sm',
		dateFormat: 'dd.mm.yy',
		firstDay: 1,
		isRTL: false,
		showMonthAfterYear: false,
		yearSuffix: ''};
	$.datepicker.setDefaults($.datepicker.regional['et']);
}); 