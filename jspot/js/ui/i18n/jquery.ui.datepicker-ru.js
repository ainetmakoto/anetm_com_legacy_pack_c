/* Russian (UTF-8) initialisation for the jQuery UI date picker plugin. */
/* Written by Andrew Stromnov (stromnov@gmail.com). */
jQuery(function($){
	$.datepicker.regional['ru'] = {
		closeText: '„H„p„{„‚„„„„',
		prevText: '&#x3c;„P„‚„u„t',
		nextText: '„R„|„u„t&#x3e;',
		currentText: '„R„u„s„€„t„~„‘',
		monthNames: ['„`„~„r„p„‚„','„U„u„r„‚„p„|„','„M„p„‚„„','„@„„‚„u„|„','„M„p„z','„I„„~„',
		'„I„„|„','„@„r„s„…„ƒ„„','„R„u„~„„„‘„q„‚„','„O„{„„„‘„q„‚„','„N„€„‘„q„‚„','„D„u„{„p„q„‚„'],
		monthNamesShort: ['„`„~„r','„U„u„r','„M„p„‚','„@„„‚','„M„p„z','„I„„~',
		'„I„„|','„@„r„s','„R„u„~','„O„{„„','„N„€„‘','„D„u„{'],
		dayNames: ['„r„€„ƒ„{„‚„u„ƒ„u„~„„u','„„€„~„u„t„u„|„„~„y„{','„r„„„€„‚„~„y„{','„ƒ„‚„u„t„p','„‰„u„„„r„u„‚„s','„„‘„„„~„y„ˆ„p','„ƒ„…„q„q„€„„„p'],
		dayNamesShort: ['„r„ƒ„{','„„~„t','„r„„„‚','„ƒ„‚„t','„‰„„„r','„„„„~','„ƒ„q„„'],
		dayNamesMin: ['„B„ƒ','„P„~','„B„„','„R„‚','„X„„','„P„„','„R„q'],
		weekHeader: '„N„u„t',
		dateFormat: 'dd.mm.yy',
		firstDay: 1,
		isRTL: false,
		showMonthAfterYear: false,
		yearSuffix: ''};
	$.datepicker.setDefaults($.datepicker.regional['ru']);
});