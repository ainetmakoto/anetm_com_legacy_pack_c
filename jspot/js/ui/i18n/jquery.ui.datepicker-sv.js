/* Swedish initialisation for the jQuery UI date picker plugin. */
/* Written by Anders Ekdahl ( anders@nomadiz.se). */
jQuery(function($){
    $.datepicker.regional['sv'] = {
		closeText: 'St’Cng',
        prevText: '&laquo;F’Urra',
		nextText: 'N’Csta&raquo;',
		currentText: 'Idag',
        monthNames: ['Januari','Februari','Mars','April','Maj','Juni',
        'Juli','Augusti','September','Oktober','November','December'],
        monthNamesShort: ['Jan','Feb','Mar','Apr','Maj','Jun',
        'Jul','Aug','Sep','Okt','Nov','Dec'],
		dayNamesShort: ['S’Un','M’Dn','Tis','Ons','Tor','Fre','L’Ur'],
		dayNames: ['S’Undag','M’Dndag','Tisdag','Onsdag','Torsdag','Fredag','L’Urdag'],
		dayNamesMin: ['S’U','M’D','Ti','On','To','Fr','L’U'],
		weekHeader: 'Ve',
        dateFormat: 'yy-mm-dd',
		firstDay: 1,
		isRTL: false,
		showMonthAfterYear: false,
		yearSuffix: ''};
    $.datepicker.setDefaults($.datepicker.regional['sv']);
});
