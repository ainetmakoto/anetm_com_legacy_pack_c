/*
* jQuery Mobile Framework 1.0.1
* http://jquerymobile.com
*
* Copyright 2011-2012 (c) jQuery Project
* Dual licensed under the MIT or GPL Version 2 licenses.
* http://jquery.org/license
*
*/

// -----------------------------------------------------------------
// カレンダーの日付形式を変更します。
// -----------------------------------------------------------------
jQuery.extend(jQuery.mobile.datebox.prototype.options, {
    'overrideHeaderFormat': '%Y年%B%-d日(%a)',
    'overrideDateFieldOrder': ['y','m','d']
});

$(function(){
	// -----------------------------------------------------------------
	// カレンダーページPageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#schedulecalendarpage").live("pagebeforeshow", function(event, ui) {
		console.debug("schedulecalendarpage pagebeforeshow start.");
		
		// -----------------------------------------------------------------
		// fullCalenderを初期設定します。
		// -----------------------------------------------------------------
	    intCalendar();

		clearTargetSchedule();

		// 商談ページの戻りを予め設定しておく。
		$("#negotiationbasepage").data('returnbackPage', 'schedulecalendarpage');

		console.debug("schedulecalendarpage pagebeforeshow end.");
	});

	// -----------------------------------------------------------------
	// カレンダーページPageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#schedulecalendarpage").live("pageshow", function(event, ui) {
		console.debug("schedulecalendarpage pageshow start.");
		
	    $('#calendar').fullCalendar('today');
	    $('#calendar').fullCalendar('refresh');

		console.debug("schedulecalendarpage pageshow end.");
	});

	// -----------------------------------------------------------------
	// カレンダーページの月ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#calendar_button_year').live('click', function(event) {
		clearTargetSchedule();
		$("#calendar").fullCalendar( 'changeView', 'month' );
		console.debug("schedulecalendarpage calendar_button_year clicked.");
	});

	// -----------------------------------------------------------------
	// カレンダーページの週ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#calendar_button_month').live('click', function(event) {
		clearTargetSchedule();
		$("#calendar").fullCalendar( 'changeView', 'agendaWeek' );
		console.debug("schedulecalendarpage calendar_button_month clicked.");
	});

	// -----------------------------------------------------------------
	// カレンダーページの日ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#calendar_button_day').live('click', function(event) {
		clearTargetSchedule();
		$("#calendar").fullCalendar( 'changeView', 'agendaDay' );
		console.debug("schedulecalendarpage calendar_button_day clicked.");
	});

	// -----------------------------------------------------------------
	// カレンダーページのリストイベントです。
	// -----------------------------------------------------------------
	$('#calendar_button_list').live('click', function(event) {
		clearTargetSchedule();
		var today = new Date();
		var weekStartDatetime = new Date();
		weekStartDatetime.setTime(today.getTime() - (today.getDay() * 24 * 60 * 60 * 1000));
		var startDate = $.fullCalendar.formatDate(weekStartDatetime, 'yyyy/MM/dd');
		var weekEndedDatetime = new Date();
		weekEndedDatetime.setTime(today.getTime() + ((6 * 24 * 60 * 60 * 1000) - (today.getDay() * 24 * 60 * 60 * 1000)));
		var endedDate = $.fullCalendar.formatDate(weekEndedDatetime, 'yyyy/MM/dd');
		$("#schedulelistpage").data('weekStartDate', startDate + " 00:00");
		$("#schedulelistpage").data('weekEndedDate', endedDate + " 23:59");
		$("#currentweek_schedulelistpage").text(startDate + "～" + endedDate);
		console.debug("schedulecalendarpage calendar_button_list clicked. weekStartDate=" + startDate + ", weekEndedDate=" + endedDate);
		$.mobile.changePage('#schedulelistpage', {transition:'slide'});
	});

	// -----------------------------------------------------------------
	// 予定一覧Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#schedulelistpage").live("pagebeforeshow", function(event, ui) {
		console.debug("schedulelistpage pagebeforeshow start.");
		var startDate = $("#schedulelistpage").data('weekStartDate');
		if (startDate == "" || startDate == undefined) {
			return;
		}
		var weekStartDatetime = new Date(startDate);
		
		var endedDate = $("#schedulelistpage").data('weekEndedDate');
		if (endedDate == "" || startDate == endedDate) {
			return;
		}
		var weekEndedDatetime = new Date(endedDate);

		setScheduleListPage(weekStartDatetime, weekEndedDatetime);
		
		// 商談ページの戻りを予め設定しておく。
		$("#negotiationbasepage").data('returnbackPage', 'schedulelistpage');

		console.debug("schedulelistpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 予定一覧ページのカレンダー月ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#schedulelistpage_button_year').live('click', function(event) {
		clearTargetSchedule();
		$.mobile.changePage('#schedulecalendarpage', {transition:'slide'});
		$("#calendar").fullCalendar( 'changeView', 'month' );
		console.debug("schedulelistpage schedulelistpage_button_year clicked.");
	});

	// -----------------------------------------------------------------
	// 予定一覧ページのカレンダー週ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#schedulelistpage_button_month').live('click', function(event) {
		clearTargetSchedule();
		$.mobile.changePage('#schedulecalendarpage', {transition:'slide'});
		$("#calendar").fullCalendar( 'changeView', 'agendaWeek' );
		console.debug("schedulelistpage schedulelistpage_button_month clicked.");
	});

	// -----------------------------------------------------------------
	// 予定一覧ページのカレンダー日ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$('#schedulelistpage_button_day').live('click', function(event) {
		clearTargetSchedule();
		$.mobile.changePage('#schedulecalendarpage', {transition:'slide'});
		$("#calendar").fullCalendar( 'changeView', 'agendaDay' );
		console.debug("schedulelistpage schedulelistpage_button_day clicked.");
	});

	// -----------------------------------------------------------------
	// 予定表示域のクリックイベントです。活動ページに移動します。
	// -----------------------------------------------------------------
	$("[name='branchSchedulePage']").live('click', function(event) {
		console.debug("[name='branchSchedulePage'] clicked.");
		var scheduleId = $(this).attr('scheduleId');
		var startDatetime= $("[name='setupScheduleDatetime']", this).attr('startDatetime');
		var endedDatetime= $("[name='setupScheduleDatetime']", this).attr('endDatetime');
		var allDay= $("[name='setupScheduleDatetime']", this).attr('allDay');

		var params = new String("negotiationId=" + $(this).attr("negotiationId") + ";");
		$("#negotiationbasepage").data('params', params);
		$("#negotiationbasepage").data('returnbackPage', $(this).closest("[data-role='page']").attr('id'));
		
		params  = new String("scheduleId=" + scheduleId + ";");
		params += new String("startDatetime=" + startDatetime + ";");
		params += new String("endDatetime=" + endedDatetime + ";");
		params += new String("allDay=" + allDay + ";");
		if (scheduleId == "") {
			$("#newschedulepage").data('params', params);
			$.mobile.changePage('#newschedulepage', {transition:'slide'});
		}
		else {
			$("#schedulereportpage").data('params', params);
			$.mobile.changePage('#schedulereportpage', {transition:'slide'});
		}
	});

	// -----------------------------------------------------------------
	// 予定一覧ページの新規予定ボタンクリックイベントです。活動ページに移動します。
	// -----------------------------------------------------------------
	$("#schedulelistpage_button_apend").live('click', function(event) {
		console.debug("schedulelistpage_button_apend clicked.");
		var params  = new String("scheduleId=;");
		params += new String("startDatetime=;");
		params += new String("endDatetime=;");
		params += new String("allDay=false;");
		$("#newschedulepage").data('params', params);
		$.mobile.changePage('#newschedulepage', {transition:'slide'});
	});

	// -----------------------------------------------------------------
	// 訪問活動報告ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#schedulereportpage").live("pagebeforeshow", function(event, ui) {
		console.debug("schedulereportpage pagebeforeshow start. at params=" + $("#newschedulepage").data('params'));

		var params = $("#schedulereportpage").data('params');
		if (params == "" || params == undefined) {
			return;
		}
		var scheduleId = getParams(params, "scheduleId");
		var allDay = getParams(params, "allDay");
		var startDatetime = getParams(params, "startDatetime");
		var endedDatetime = getParams(params, "endDatetime");

		var startDate = "";
		var startTime = "";
		params = new String(startDatetime).split(" ");
		if (params.length > 0) {
			startDate = params[0];
		}
		if (params.length > 1) {
			startTime = params[1];
		}
		
		var endedDate = "";
		var endedTime = "";
		params = new String(endedDatetime).split(" ");
		if (params.length > 0) {
			endedDate = params[0];
		}
		if (params.length > 1) {
			endedTime = params[1];
		}

		if (scheduleId == "") {
			// @TODO
			//initSchedulepagePage();
			$('#schedule_startdate').attr('value', "")
			$('#schedule_starttime').attr('value', "10:00")
			$('#schedule_enddate').attr('value', "")
			$('#schedule_endtime').attr('value', "")
		}
		else {
			// @TODO
			//setSchedulepagePage(scheduleId);
			$('#schedule_startdate').attr('value', startDate)
			$('#schedule_starttime').attr('value', startTime)
			$('#schedule_enddate').attr('value', endedDate)
			$('#schedule_endtime').attr('value', endedTime)
		}

		$("#schedulereportpage").data('scheduleId', scheduleId);
		$("#schedulereportpage").removeData('params');
		console.debug("schedulereportpage pagebeforeshow end. at params=" + $("#newschedulepage").data('params'));
	});

	// -----------------------------------------------------------------
	// 訪問活動報告ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#schedulereportpage").live("pageshow", function(event, ui) {
		console.debug("schedulereportpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#negotiationselectpage").data('returnbackPage', 'schedulereportpage');			// 商談選択
		$("#negotiationsearchpage").data('returnbackPage', 'schedulereportpage');			// 商談検索
		$("#customersselectpage").data('returnbackPage', 'schedulereportpage');				// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'schedulereportpage');				// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'schedulereportpage');				// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'schedulereportpage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'schedulereportpage');		// 担当者選択

		// ui-btn-activeを削除して、アクティブボタンのハイライト表示を抑止します。
		$("[data-role='footer']", this).find("a").each(function(){
			var btnActive = $(this).attr('class');
			if (btnActive.indexOf('ui-btn-active') >= 0) {
				$(this).removeClass('ui-btn-active');
			}
		});

		console.debug("schedulereportpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 新規活動予定ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#newschedulepage").live("pagebeforeshow", function(event, ui) {
		console.debug("newschedulepage pagebeforeshow start. at params=" + $("#newschedulepage").data('params'));

		var params = $("#newschedulepage").data('params');
		if (params == "" || params == undefined) {
			return;
		}
		var scheduleId = getParams(params, "scheduleId");
		var allDay = getParams(params, "allDay");
		var startDatetime = getParams(params, "startDatetime");
		var endedDatetime = getParams(params, "endDatetime");

		var startDate = "";
		var startTime = "";
		params = new String(startDatetime).split(" ");
		if (params.length > 0) {
			startDate = params[0];
		}
		if (params.length > 1) {
			startTime = params[1];
		}
		else {
			startTime = "10:00";
		}
		
		var endedDate = "";
		var endedTime = "";
		params = new String(endedDatetime).split(" ");
		if (params.length > 0) {
			endedDate = params[0];
		}
		if (params.length > 1) {
			endedTime = params[1];
		}

		// @TODO
		//initNewSchedulepagePage();
		$('#newschedule_startdate').attr('value', startDate)
		$('#newschedule_starttime').attr('value', startTime)
		$('#newschedule_enddate').attr('value', endedDate)
		$('#newschedule_endtime').attr('value', endedTime)

		$("#newschedulepage").data('scheduleId', "");
		$("#newschedulepage").removeData('params');
		console.debug("newschedulepage pagebeforeshow end. at params=" + $("#newschedulepage").data('params'));
	});

	// -----------------------------------------------------------------
	// 新規活動予定ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#newschedulepage").live("pageshow", function(event, ui) {
		console.debug("newschedulepage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#negotiationselectpage").data('returnbackPage', 'newschedulepage');			// 商談選択
		$("#negotiationsearchpage").data('returnbackPage', 'newschedulepage');			// 商談検索
		$("#customersselectpage").data('returnbackPage', 'newschedulepage');			// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'newschedulepage');				// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'newschedulepage');				// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'newschedulepage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'newschedulepage');	// 担当者選択

		// ui-btn-activeを削除して、アクティブボタンのハイライト表示を抑止します。
		$("[data-role='footer']", this).find("a").each(function(){
			var btnActive = $(this).attr('class');
			if (btnActive.indexOf('ui-btn-active') >= 0) {
				$(this).removeClass('ui-btn-active');
			}
		});

		console.debug("newschedulepage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 新規予定Pageの「予定あり」ボタンのクリックイベントです。
	// -----------------------------------------------------------------
	$("#newschedulepage_result_nextschedule_exist").click(function(){
		window.location.href='#newschedulepage';
		return false;
	});

	// -----------------------------------------------------------------
	// 商談活動履歴ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationvisitlogpage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationvisitlogpage pagebeforeshow start.");

		console.debug("negotiationvisitlogpage pagebeforeshow end.");
	});

	// -----------------------------------------------------------------
	// 商談活動履歴ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationvisitlogpage").live("pageshow", function(event, ui) {
		console.debug("negotiationvisitlogpage pageshow start.");

		// ui-btn-activeを削除して、アクティブボタンのハイライト表示を抑止します。
		$("[data-role='footer']", this).find("a").each(function(){
			var btnActive = $(this).attr('class');
			if (btnActive.indexOf('ui-btn-active') >= 0) {
				$(this).removeClass('ui-btn-active');
			}
		});

		console.debug("negotiationvisitlogpage pageshow ended.");
	});

});


// -----------------------------------------------------------------
// カレンダを初期化します。
// -----------------------------------------------------------------
function intCalendar(){
	console.debug("intCalendar start.");
	var scheduleCount = 0;
	if (loadedScheduleList == false) {
		// -----------------------------------------------------------------
		// fullCalenderを初期設定します。
		// -----------------------------------------------------------------
	    $("#calendar").fullCalendar({
///
	    	aspectRatio: 1.20,
			selectable: true,
			selectHelper: true,
			// カレンダーのどこかをクリックしたら、新規スケジュール画面を作成する。
			select: function(start, end, allDay) {
				console.debug("calendar.dayClick fire." + start + ',' + end + ',' + allDay);
				//var title = "select day";
				//if (title) {
				//	$('#calendar').fullCalendar('addEventSource', [{
				//		id: 'schedule_1_1',
				//		title: 'no title',
				//		start: start,
				//		end: end,
				//		allDay: allDay
				//	}]);
				//}
				//$("#calendar").fullCalendar('unselect');
				setEventToNewSchedule(start, end, allDay);
			},
			// イベントをクリックしたら、イベントを表示域に表示する。
			eventClick: function(calEvent, jsEvent, view) {
				console.debug("calendar.eventClick fire." + calEvent.id + ',' + calEvent.title);
				setEventToTargetSchedule(calEvent.id);
				//$(this).fullCalendar('updateEvent', calEvent);
			},
	//		// イベントをダブルクリックしたら....TODO
	//    	eventDblClick: function(calEvent, jsEvent, view) {
	//			console.debug("calendar.eventDblClick fire." + calEvent + ',' + jsEvent + ',' + view);
	//    		$(this).css('border-color', 'red');
	//    	},
			// (Drag &) Dropイベントを処理します。
			eventDrop: function( event, dayDelta, minuteDelta, allDay, revertFunc, jsEvent, ui, view ) {
				setCalendarDroping( event, dayDelta, minuteDelta, allDay, revertFunc, jsEvent, ui, view );
			},
			// Resizeイベントを処理します。
			eventResize: function(event, dayDelta, minuteDelta, revertFunc, jsEvent, ui, view ) {
				setCalendarResizing( event, dayDelta, minuteDelta, revertFunc, jsEvent, ui, view );
			},
			editable: true
	    });

		$("Schedule", xmlScheduleList).each(function(){
			scheduleCount = addEventAtCalendar(this, scheduleCount);
		})
		loadedScheduleList = true;
	}
	console.debug("intCalendar ended.  downloadScheduleCount=" + scheduleCount);
} 


// -----------------------------------------------------------------
// カレンダから日付時刻を取得し、該当スケジュールに設定します。
// -----------------------------------------------------------------
function setEventToNewSchedule(start, end, allDay){
	console.debug("setEventToNewSchedule start.");

	$('#calendar_scheduleid').attr("scheduleId", "");
	$('#calendar_scheduleid').attr("negotiationId", "");
	$('#calendar_customers').text("");
	$('#calendar_negotiationname').text("新規活動予定");
	var startDatetime;
	var endedDatetime;
	try {
		startDatetime = $.fullCalendar.parseDate(start);
		endedDatetime = $.fullCalendar.parseDate(end);
	}
	catch (e) {
		console.debug("setEventToNewSchedule parseDate exception. at startDatetime=" + $(this).attr('startDatetime') + ", endedDatetime=" + $(this).attr('endDatetime'));
		return;
	}
	var startDate = $.fullCalendar.formatDate(startDatetime, 'yyyy/MM/dd');
	var startTime = '00:00';
	var endedTime = '00:00';
	if (allDay == false) {
		startTime = $.fullCalendar.formatDate(startDatetime, 'HH:mm');
		endedTime = $.fullCalendar.formatDate(endedDatetime, 'HH:mm');
		$('#calendar_datetime').text(startDate + " " + startTime + "～" + endedTime);
	} else {
		$('#calendar_datetime').text(startDate + " " + "終日");
	}
	$('#calendar_datetime').attr("startDatetime", startDate + " " + startTime);
	$('#calendar_datetime').attr("endDatetime", startDate + " " + endedTime);
	$('#calendar_datetime').attr("allDay", String(allDay));

	$('#calendar_datetime').attr("editable", String("true")); //add 20121226

	$('#calendar').fullCalendar('gotoDate', startDatetime.getFullYear(), startDatetime.getMonth(), startDatetime.getDate());
	$('#calendar_listview ul').listview("refresh");

	console.debug("setEventToNewSchedule ended.");
	return;
}

// -----------------------------------------------------------------
// カレンダにイベントを追加します。
// -----------------------------------------------------------------
function addEventAtCalendar(nodeSchedule, scheduleCount){
	scheduleCount ++;
	var scheduleId = $(nodeSchedule).attr("id");
	var title = $(nodeSchedule).attr("visitedGoal");
	//title += ')' + $(nodeSchedule).attr("visitedName");
	var startDatetime;
	var endDatetime;
	try {
		startDatetime = $.fullCalendar.formatDate($.fullCalendar.parseDate($(nodeSchedule).attr('startDatetime')), 'yyyy/MM/dd HH:mm');
	}
	catch (e) {
		console.debug("addEventAtCalendar parseDate exception. at startDatetime=" + $(nodeSchedule).attr('startDatetime'));
		return scheduleCount;
	}
	try {
		endDatetime = $.fullCalendar.formatDate($.fullCalendar.parseDate($(nodeSchedule).attr('endDatetime')), 'yyyy/MM/dd HH:mm');
	}
	catch (e) {
		console.debug("addEventAtCalendar parseDate exception. at endDatetime=" + $(nodeSchedule).attr('endDatetime'));
		return scheduleCount;
	}
	var allDay = $(nodeSchedule).attr("allDay") == "true" ? true : false;
	$('#calendar').fullCalendar('addEventSource', [{
		id: scheduleId,
		title: title,
		start: startDatetime,
		end: endDatetime,
		allDay: allDay
	}]);
	console.debug("calendar addEventSource. " + scheduleId + ', ' + title + ', ' + startDatetime + ', ' + endDatetime + ', ' + allDay);
	return scheduleCount;
} 

// -----------------------------------------------------------------
// カレンダからイベントを取得し、該当スケジュールに設定します。
// -----------------------------------------------------------------
function clearTargetSchedule(){
	$('#calendar_scheduleid').attr("scheduleId", '');
	$('#calendar_customers').text('');
	$('#calendar_negotiationname').text('');
	$('#calendar_datetime').text('');
	return;
} 

// -----------------------------------------------------------------
// カレンダからイベントを取得し、該当スケジュールに設定します。
// -----------------------------------------------------------------
function setEventToTargetSchedule(scheduleId){
	$(xmlScheduleList).find("Schedule").each(function() {
		if($(this).attr('id') == scheduleId) {
			$('#calendar_scheduleid').attr("scheduleId", $(this).attr('id'));
			$('#calendar_scheduleid').attr("negotiationId", $(this).attr('negotiationId'));
			$('#calendar_customers').text($(this).attr('visitedName'));
			$('#calendar_negotiationname').text($(this).attr('negotiationName'));
			var startDatetime;
			var endedDatetime;
			try {
				startDatetime = $.fullCalendar.parseDate($(this).attr('startDatetime'));
				endedDatetime = $.fullCalendar.parseDate($(this).attr('endDatetime'));
			}
			catch (e) {
				console.debug("addEventAtCalendar parseDate exception. at startDatetime=" + $(this).attr('startDatetime') + ", endedDatetime=" + $(this).attr('endDatetime'));
				return;
			}
			var allDay = $(this).attr("allDay") == "true" ? true : false;
			var startDate = $.fullCalendar.formatDate(startDatetime, 'yyyy/MM/dd');
			var startTime = '00:00';
			var endedTime = '00:00';
			if (allDay == false) {
				startTime = $.fullCalendar.formatDate(startDatetime, 'HH:mm');
				endedTime = $.fullCalendar.formatDate(endedDatetime, 'HH:mm');
				$('#calendar_datetime').text(startDate + " " + startTime + "～" + endedTime);
			} else {
				$('#calendar_datetime').text(startDate + " " + "終日");
			}
			$('#calendar_datetime').attr("startDatetime", startDate + " " + startTime);
			$('#calendar_datetime').attr("endDatetime", startDate + " " + endedTime);
			$('#calendar_datetime').attr("allDay", String(allDay));

			$('#calendar').fullCalendar('gotoDate', startDatetime.getFullYear(), startDatetime.getMonth(), startDatetime.getDate());
			$('#calendar_listview ul').listview("refresh");
			return;
		}
	});
	return;
} 

// -----------------------------------------------------------------
// カレンダの(Drag &) Dropイベントを処理します。
// -----------------------------------------------------------------
function setCalendarDroping( event, dayDelta, minuteDelta, allDay, revertFunc, jsEvent, ui, view ){
	console.debug("calendar eventDrop. " + event.id + ', ' + dayDelta + ', ' + minuteDelta + ', ' + allDay + ', ' + revertFunc);
	var scheduleId = event.id;
	$(xmlScheduleList).find("[id='" + scheduleId + "']").each(function() {
		var startDatetime;
		var endedDatetime;
		try {
			startDatetime = $.fullCalendar.parseDate($(this).attr('startDatetime'));
			endedDatetime = $.fullCalendar.parseDate($(this).attr('endDatetime'));
		}
		catch (e) {
			console.debug("addEventAtCalendar parseDate exception. at startDatetime=" + $(this).attr('startDatetime') + ", endDatetime=" + $(this).attr('endDatetime'));
			return;
		}
		if (dayDelta != 0) {
			startDatetime.setTime(startDatetime.getTime() + (dayDelta * 24 * 60 * 60 * 1000));
			endedDatetime.setTime(endedDatetime.getTime() + (dayDelta * 24 * 60 * 60 * 1000));
		}
		if (minuteDelta != 0) {
			startDatetime.setTime(startDatetime.getTime() + (minuteDelta * 60 * 1000));
			endedDatetime.setTime(endedDatetime.getTime() + (minuteDelta * 60 * 1000));
		}
		$(this).attr('startDatetime', $.fullCalendar.formatDate(startDatetime, 'yyyy/MM/dd HH:mm'));
		$(this).attr('endDatetime'  , $.fullCalendar.formatDate(endedDatetime, 'yyyy/MM/dd HH:mm'));
		$(this).attr("allDay", false);
		if (allDay == true) {
			$(this).attr("allDay", true);
		}
		setEventToTargetSchedule(scheduleId)
	});
	return;
} 

// -----------------------------------------------------------------
// カレンダのResizeを処理します。
// -----------------------------------------------------------------
function setCalendarResizing( event, dayDelta, minuteDelta, revertFunc, jsEvent, ui, view ){
	console.debug("calendar eventResize. " + event.id + ', ' + dayDelta + ', ' + minuteDelta + ', ' + revertFunc);
	var scheduleId = event.id;
	$(xmlScheduleList).find("[id='" + scheduleId + "']").each(function() {
		var startDatetime;
		var endedDatetime;
		try {
			startDatetime = $.fullCalendar.parseDate($(this).attr('startDatetime'));
			endedDatetime = $.fullCalendar.parseDate($(this).attr('endDatetime'));
		}
		catch (e) {
			console.debug("addEventAtCalendar parseDate exception. at startDatetime=" + $(this).attr('startDatetime') + ", endDatetime=" + $(this).attr('endDatetime'));
			return;
		}
		if (dayDelta != 0) {
			endedDatetime.setTime(endedDatetime.getTime() + (dayDelta * 24 * 60 * 60 * 1000));
		}
		if (minuteDelta != 0) {
			endedDatetime.setTime(endedDatetime.getTime() + (minuteDelta * 60 * 1000));
		}
		$(this).attr('startDatetime', $.fullCalendar.formatDate(startDatetime, 'yyyy/MM/dd HH:mm'));
		$(this).attr('endDatetime'  , $.fullCalendar.formatDate(endedDatetime, 'yyyy/MM/dd HH:mm'));
		setEventToTargetSchedule(scheduleId)
	});
	return;
} 

// -----------------------------------------------------------------
// 予定一覧を設定します。
// -----------------------------------------------------------------
function setScheduleListPage(weekStartDatetime, weekEndedDatetime) {
	$("li", "#schedulelistpage_list").remove();
	$(xmlScheduleList).find("Schedule").each(function() {
		var startDatetime;
		var endedDatetime;
		try {
			startDatetime = $.fullCalendar.parseDate($(this).attr('startDatetime'));
			endedDatetime = $.fullCalendar.parseDate($(this).attr('endDatetime'));
		}
		catch (e) {
			console.debug("setScheduleListPage parseDate exception. at startDatetime=" + $(this).attr('startDatetime'));
			return;
		}
		var allDay = $(this).attr("allDay") == "true" ? true : false;
		var startDate = $.fullCalendar.formatDate(startDatetime, 'yyyy/MM/dd');
		var timeSpan;
		var startTime = '00:00';
		var endedTime = '00:00';
		if (allDay == false) {
			startTime = $.fullCalendar.formatDate(startDatetime, 'HH:mm');
			endedTime = $.fullCalendar.formatDate(endedDatetime, 'HH:mm');
			timeSpan = startDate + " " + startTime + "～" + endedTime;
		} else {
			timeSpan = startDate + " " + "終日";
		}
		if (weekStartDatetime <= startDatetime && startDatetime <= weekEndedDatetime) {
			var scheduleHtml = 
					  "<li>"
					+    "<a href='#' scheduleId='" + $(this).attr("id") + "' negotiationId='" + $(this).attr("negotiationId") + "' name='branchSchedulePage'>"
					+    	"<h1>" + $(this).attr("visitedName") + "</h1>"
					+    	"<p>" + $(this).attr("negotiationName") + "</p>"
					+      	"<p name='setupScheduleDatetime' startDatetime='" + startDate + " " + startTime + "' endDatetime='" + startDate + " " + endedTime + "' allDay='" + String(allDay) + "'>" + timeSpan + "</p>"
					+    "</a>"
					+  "</li>"
					;
			$(scheduleHtml).appendTo("#schedulelistpage_list");
		}
	});
	$("#schedulelistpage_list").listview("refresh");
	return;
}

