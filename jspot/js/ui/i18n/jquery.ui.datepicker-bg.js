/* Bulgarian initialisation for the jQuery UI date picker plugin. */
/* Written by Stoyan Kyosev (http://svest.org). */
jQuery(function($){
    $.datepicker.regional['bg'] = {
        closeText: '„x„p„„„r„€„‚„y',
        prevText: '&#x3c;„~„p„x„p„t',
        nextText: '„~„p„„‚„u„t&#x3e;',
		nextBigText: '&#x3e;&#x3e;',
        currentText: '„t„~„u„ƒ',
        monthNames: ['„`„~„…„p„‚„y','„U„u„r„‚„…„p„‚„y','„M„p„‚„„','„@„„‚„y„|','„M„p„z','„_„~„y',
        '„_„|„y','„@„r„s„…„ƒ„„','„R„u„„„„u„}„r„‚„y','„O„{„„„€„}„r„‚„y','„N„€„u„}„r„‚„y','„D„u„{„u„}„r„‚„y'],
        monthNamesShort: ['„`„~„…','„U„u„r','„M„p„‚','„@„„‚','„M„p„z','„_„~„y',
        '„_„|„y','„@„r„s','„R„u„','„O„{„„','„N„€„r','„D„u„{'],
        dayNames: ['„N„u„t„u„|„‘','„P„€„~„u„t„u„|„~„y„{','„B„„„€„‚„~„y„{','„R„‚„‘„t„p','„X„u„„„r„Œ„‚„„„Œ„{','„P„u„„„Œ„{','„R„Œ„q„€„„„p'],
        dayNamesShort: ['„N„u„t','„P„€„~','„B„„„€','„R„‚„‘','„X„u„„','„P„u„„','„R„Œ„q'],
        dayNamesMin: ['„N„u','„P„€','„B„„','„R„‚','„X„u','„P„u','„R„Œ'],
		weekHeader: 'Wk',
        dateFormat: 'dd.mm.yy',
		firstDay: 1,
        isRTL: false,
		showMonthAfterYear: false,
		yearSuffix: ''};
    $.datepicker.setDefaults($.datepicker.regional['bg']);
});
