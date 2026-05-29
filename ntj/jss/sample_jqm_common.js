/*
* jQuery Mobile Framework 1.0.1
* http://jquerymobile.com
*
* Copyright 2011-2012 (c) jQuery Project
* Dual licensed under the MIT or GPL Version 2 licenses.
* http://jquery.org/license
*
*/

$(function(){

	// -----------------------------------------------------------------
	// 「戻る」ボタンを付加する設定です。
	//  ＠TODO 担当者選択、部署選択中ページで戻るボタンがつかないけど。。
	// -----------------------------------------------------------------
	$(document).bind("mobileinit", function() {
		console.debug("'mobileinit' setting executed.");
		$.mobile.page.prototype.options.addBackBtn = true;
	});

	// -----------------------------------------------------------------
	// ページ切り替え時の高速化（ガコッとなるのを抑止）設定です。
	// -----------------------------------------------------------------
	$(document).bind('pagehide', function(e) {
		console.debug("'pagehide' setting executed.");
		var prev = $.mobile.urlHistory.getPrev();
		if ( prev && prev.page ) {
			prev.page.jqmRemoveData('lastScroll');
		}
	});

	// -----------------------------------------------------------------
	// アイコンメニューボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("[id^='icon-menu-nav']").click( function() {
		$("#" + $(this).attr('submenuid')).slideToggle('fast');	// "slow" or "normal" or "fast"
	} );

	// -----------------------------------------------------------------
	// アイコンサブメニューボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("[id^='menuicon_submenuitem']").click( function() {
		var parentUL = $(this).closest('ul');
		parentUL.slideToggle('fast');							// "slow" or "normal" or "fast"
	} );

	// -----------------------------------------------------------------
	// ポータルトップPageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#portalpage").live("pagebeforeshow", function(event, ui) {
		console.debug("(9)portalpage pagebeforeshow start.");

		console.debug("(9)portalpage pagebeforeshow ended.");
	});
	
	// -----------------------------------------------------------------
	// アラーム(portal)Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#portalpage").live("pageshow", function(event, ui) {
		console.debug("(10)portalpage pageshow start.");

		// 商談ページの戻りを予め設定しておく。
		$("#negotiationbasepage").data('returnbackPage', 'portalpage');

		// 商談ページのリストをリフレッシュします。
		refreshAlermNegotiationList(alermNegotiationListCount);

		var loginout = $('#login-portalpage');
		var loginoutCSS = $(loginout).attr('class');
		var logType = $('#portalpage').data("logType");
		if (logType != undefined && logType == 'logout') {
			$(loginout).attr('title', 'ログアウト中');
			$(loginout).attr('data-theme', 'c');
			loginoutCSS = loginoutCSS.replace("ui-btn-up-a", "ui-btn-up-c")
			$(loginout).attr('class', loginoutCSS);
		} else {
			$(loginout).attr('title', 'ログイン中');
			$(loginout).attr('data-theme', 'a');
			loginoutCSS = loginoutCSS.replace("ui-btn-up-c", "ui-btn-up-a")
			$(loginout).attr('class', loginoutCSS);
		}

		console.debug("(10)portalpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// アラーム(portal)のログイン/ログアウト設定ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("#login-portalpage").live("click", function(event, ui) {
		console.debug("login-portalpage click start.");

		var logType = $('#portalpage').data("logType");
		if (logType != undefined && logType == 'login') {
			// ログアウト設定Pageを開く。
			$("#environmentpage").data('logType', 'logout');
		} else {
			// ログイン設定Pageを開く。
			$("#environmentpage").data('logType', 'login');
		}
		$.mobile.changePage('#environmentpage', {transition:'slide'});

		console.debug("login-portalpage click ended.");
	});

	// -----------------------------------------------------------------
	// ログイン/ログアウト設定Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#environmentpage").live("pagebeforeshow", function(event, ui) {
		console.debug("environmentpage pagebeforeshow start.");

		var logType = $('#environmentpage').data("logType");
		if (logType != undefined && logType == 'login') {
			//$('#header_loginout').text('ログイン');
			$('#login_message').text('ログインしますか？');
			$('#loginID-environmentpage').removeClass('ui-disabled');
			$('#loginPWD-environmentpage').removeClass('ui-disabled');
		} else {
			//$('#header_loginout').text('ログアウト');
			$('#login_message').text('ログアウトしますか？');
			$('#loginID-environmentpage').addClass('ui-disabled');
			$('#loginPWD-environmentpage').addClass('ui-disabled');
		}

		console.debug("environmentpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// ログイン/ログアウト設定Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#environmentpage").live("pageshow", function(event, ui) {
		console.debug("environmentpage pageshow start.");
		console.debug("environmentpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// ログイン/ログアウト設定PageのOkボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("#loginoutok").live("click", function(event, ui) {
		console.debug("loginoutok click start.");
		var logType = $('#environmentpage').data("logType");
		if (logType != undefined && logType == 'login') {
			$("#portalpage").data('logType', 'login');
		} else {
			$("#portalpage").data('logType', 'logout');
		}
		$.mobile.changePage('#portalpage', {transition:'slide'});
		console.debug("loginoutok click ended.");
	});

	// -----------------------------------------------------------------
	// ログイン/ログアウト設定PageのCancelボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("#loginoutcancel").live("click", function(event, ui) {
		console.debug("loginoutcancel click start.");
		window.history.back();
		console.debug("loginoutcancel click ended.");
	});

	// -----------------------------------------------------------------
	// 商談一覧ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationlistpage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationlistpage pagebeforeshow start.");

		console.debug("negotiationlistpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談一覧ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationlistpage").live("pageshow", function(event, ui) {
		console.debug("negotiationlistpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#negotiationselectpage").data('returnbackPage', 'negotiationlistpage');			// 商談選択
		$("#negotiationsearchpage").data('returnbackPage', 'negotiationlistpage');			// 商談検索
		$("#customersselectpage").data('returnbackPage', 'negotiationlistpage');			// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'negotiationlistpage');				// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'negotiationlistpage');				// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'negotiationlistpage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'negotiationlistpage');	// 担当者選択

		console.debug("negotiationlistpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談選択Page呼出しコントロールのfocusイベントです。
	// -----------------------------------------------------------------
	$("[name='BUSINESS_NAME']").live("focus", function(){
		console.debug("name negotiationname_ click start.");

		$("#negotiationselectpage").data('calledControlId', $(this).attr("id"));
		$.mobile.changePage('#negotiationselectpage', {transition:'slide'});

		console.debug("name negotiationname_ click ended.");
	});

	// -----------------------------------------------------------------
	// 商談選択Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationselectpage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationselectpage pagebeforeshow start.");

		if ($('#negotiationname-negotiationselectpage').val() == "") {
			$('#new-negotiationselectpage').addClass('ui-disabled');
		} else {
			$('#new-negotiationselectpage').removeClass('ui-disabled');
		}

		// 商談ページのリストをリフレッシュします。
		refreshNegotiationSelectionList(selectNegotiationListCount);

		console.debug("negotiationselectpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談選択Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationselectpage").live("pageshow", function(event, ui) {
		console.debug("negotiationselectpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#negotiationsearchpage").data('returnbackPage', 'negotiationlistpage');			// 商談検索

		console.debug("negotiationselectpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談選択Pageの「新商談名」フィールドのkeyupイベントです。
	// -----------------------------------------------------------------
	$("#negotiationname-negotiationselectpage").live("keyup", function(e) {
		var negotiationname = $(this).attr("value");
		if (negotiationname != "") {
			$('#new-negotiationselectpage').removeClass('ui-disabled');
		}
		else {
			$('#new-negotiationselectpage').addClass('ui-disabled');
		}
	});

	// -----------------------------------------------------------------
	// 商談選択Pageの「選択商談」リストのclickイベントです。
	// -----------------------------------------------------------------
	$("[name='negotiationSelectionItem']").live("click", function(){
		console.debug("name negotiationSelectionItem click start.");
		negotiationId = $(this).attr('BUSINESS_ID');
		$(xmlNegotiationList).find("[BUSINESS_ID='" + negotiationId + "']").each(function() {
			var elementId = $("#negotiationselectpage").data('calledControlId');
			$('#' + elementId).val($(this).attr("BUSINESS_NAME"));
			$('#' + elementId).attr('BUSINESS_ID', $(this).attr("BUSINESS_ID"));
		});
		
		// 自分自身（子ページ）の戻りページを取得する。
		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var returnbackPage = $('#' + pageId).data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}
		console.debug("name negotiationSelectionItem click ended.");
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 商談選択Pageの「OK」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("#new-negotiationselectpage").click(function(){
		console.debug("new-negotiationselectpage click start.");

		var elementId = $("#negotiationselectpage").data('calledControlId');
		$('#' + elementId).val($("#negotiationname-negotiationselectpage").val());
		$('#' + elementId).attr('BUSINESS_ID', "");

		// 自分自身（子ページ）の戻りページを取得する。
		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var returnbackPage = $('#' + pageId).data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}
		console.debug("new-negotiationselectpage click ended.");
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 商談検索ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationsearchpage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationsearchpage pagebeforeshow start.");

		console.debug("negotiationsearchpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談検索ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationsearchpage").live("pageshow", function(event, ui) {
		console.debug("negotiationsearchpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#customersselectpage").data('returnbackPage', 'negotiationsearchpage');			// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'negotiationsearchpage');			// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'negotiationsearchpage');			// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'negotiationsearchpage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'negotiationsearchpage');	// 担当者選択

		console.debug("negotiationsearchpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 顧客選択Page呼出しコントロールのfocusイベントです。
	// -----------------------------------------------------------------
	$("[name='CLIENT_NAME']").live("focus", function(){
		console.debug("name CLIENT_NAME click start.");

		$("#customersselectpage").data('calledControlId', $(this).attr("id"));
		$.mobile.changePage('#customersselectpage');

		console.debug("name CLIENT_NAME click ended.");
	});

	// -----------------------------------------------------------------
	// 顧客選択Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#customersselectpage").live("pagebeforeshow", function(event, ui) {
		console.debug("customersselectpage pagebeforeshow start.");

		var customerCount = 0;
		$("li", "#customersselectpage_customers_list").remove();
		$("Customer", xmlCustomersList).each(function(){
			addCustomersSelectionList(this);
			customerCount ++;
		})
		$("#customersselectpage_customers_list").listview("refresh");

		$("#customersname-customersselectpage").val("");
		if ($('#customersname-customersselectpage').val() == "") {
			$('#customersselectpage_ok').addClass('ui-disabled');
		} else {
			$('#customersselectpage_ok').removeClass('ui-disabled');
		}

		console.debug("customersselectpage pagebeforeshow ended. customerCount=" + customerCount);
	});

	// -----------------------------------------------------------------
	// 顧客選択Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#customersselectpage").live("pageshow", function(event, ui) {
		console.debug("customersselectpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#customersearchpage").data('returnbackPage', 'customersselectpage');			// 顧客検索

		console.debug("customersselectpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 顧客選択Pageの「新商談名」フィールドのkeyupイベントです。
	// -----------------------------------------------------------------
	$("#customersname-customersselectpage").live("keyup", function(e) {
		var customersName = $(this).attr("value");
		if (customersName != "") {
			$('#customersselectpage_ok').removeClass('ui-disabled');
		}
		else {
			$('#customersselectpage_ok').addClass('ui-disabled');
		}
	});

	// -----------------------------------------------------------------
	// 顧客選択Pageの「選択顧客」リストのclickイベントです。
	// -----------------------------------------------------------------
	$("[name='customersSelectionItem']").live("click", function(){
		console.debug("name customersSelectionItem click start.");
		var customersId = $(this).attr('customersId');
		$(xmlCustomersList).find("[id='" + customersId + "']").each(function() {
			var elementId = $("#customersselectpage").data('calledControlId');
			$('#' + elementId).val($(this).attr("name"));
			$('#' + elementId).attr('CLIENT_ID', $(this).attr("id"));
		});

		// 自分自身（子ページ）の戻りページを取得する。
		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var returnbackPage = $('#' + pageId).data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}
		console.debug("name customersSelectionItem click ended.");
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 顧客選択Pageの「OK」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("#customersselectpage_ok").click(function(){
		console.debug("customersselectpage_ok click start.");

		var customersId = "";
		var customersname = $('#customersname-customersselectpage').val();
		if (customersname != "") {
			$(xmlCustomersList).find("[name='" + customersname + "']").each(function() {
				customersId = $(this).attr("id");
			});
			if (customersId == "") {
				var newcustomers = $("<Customer/>");
				newcustomers.attr('id', "");
				newcustomers.attr('name', customersname);
				newcustomers.append($("<customersSections/>"));
				$(xmlCustomersList).find("CustomersList").append(newcustomers);
			}
			var elementId = $("#customersselectpage").data('calledControlId');
			$('#' + elementId).val(customersname);
			$('#' + elementId).attr('CLIENT_ID', customersId);
		}

		var customerCount = 0;
		$("Customer", xmlCustomersList).each(function(){
			customerCount ++;
		})

		// 自分自身（子ページ）の戻りページを取得する。
		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var returnbackPage = $('#' + pageId).data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}
		console.debug("customersselectpage_ok click ended. customerCount=" + customerCount);
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 製品選択Page呼出しコントロールのfocusイベントです。
	// -----------------------------------------------------------------
	$("[name='PRODUCT_NAME']").live("focus", function(){
		console.debug("[name='PRODUCT_NAME'] click start.");

		$('#productsselectpage').data("calledControlId", $(this).attr("id"));
		$('#productsselectpage').data("calledPage", $(this).closest('[data-role="page"]').attr("id"));
		$.mobile.changePage('#productsselectpage');

		console.debug("[name='PRODUCT_NAME'] click ended.");
	});

	// -----------------------------------------------------------------
	// 製品選択Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#productsselectpage").live("pagebeforeshow", function(event, ui){
		console.debug("productsselectpage pagebeforeshow start.");

		// 製品選択ページのリストをリフレッシュします。
		$('ul#products_list-negotiationpagee').listview("refresh");

		console.debug("productsselectpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 製品選択Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#productsselectpage").live("pageshow", function(event, ui){
		console.debug("productsselectpage pageshow start.");

		console.debug("productsselectpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 製品選択Pageの選択イベントです。
	// -----------------------------------------------------------------
	$("[name='productsSelectionItem']").live("click", function(event, ui) {
		console.debug("productsSelectionItem click start.");

		// 呼出し元コントロールにデータを設定します。
		var sourceControl = $("#" + $("#productsselectpage").data("calledControlId"));
		var productId = $(this).attr('productId');
		$(xmlProductsList).find("[id='" + productId + "']").each(function() {
			$(sourceControl).val($(this).attr("name"));
			$(sourceControl).attr('PRODUCT_ID', $(this).attr("id"));
		});

		console.debug("productsSelectionItem click ended. " + $('#productsselectpage').data("calledPage"));
		$.mobile.changePage('#' + $('#productsselectpage').data("calledPage"), {transition:'slide'});
	});

	// -----------------------------------------------------------------
	// 担当部署選択Page呼出しコントロールのfocusイベントです。
	// -----------------------------------------------------------------
	$("[name='RESPONSIBLE_SECTION_NAME']").live("focus", function(){
		console.debug("[name='RESPONSIBLE_SECTION_NAME'] click start.");

		$('#responsiblesectionselectpage').data("calledControlId", $(this).attr("id"));
		$('#responsiblesectionselectpage').data("calledPage", $(this).closest('[data-role="page"]').attr("id"));
		$.mobile.changePage('#responsiblesectionselectpage');

		console.debug("[name='RESPONSIBLE_SECTION_NAME'] click ended.");
	});

	// -----------------------------------------------------------------
	// 担当者選択Page呼出しコントロールのfocusイベントです。
	// -----------------------------------------------------------------
	$("[name='RESPONSIBLE_PERSON_NAME']").live("focus", function(){
		console.debug("[name='RESPONSIBLE_PERSON_NAME'] click start.");

		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var postId = 'ORDER_POST_ID-' + pageId;
		$('#responsiblepersonselectpage').data("calledControlId", $(this).attr("id"));
		$('#responsiblepersonselectpage').data("calledPage", pageId);
		if ($('#' + postId).val() != "") {
			$('#responsiblepersonselectpage').data("sectionId", $('#' + postId).attr("ORDER_POST_ID"));
		} else {
			$('#responsiblepersonselectpage').data("sectionId", '');
		}
		$.mobile.changePage('#responsiblepersonselectpage');

		console.debug("[name='RESPONSIBLE_PERSON_NAME'] click ended.");
	});

	// -----------------------------------------------------------------
	// 担当部署選択Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#responsiblesectionselectpage").live("pagebeforeshow", function(event, ui) {
		console.debug("responsiblesectionselectpage pagebeforeshow start.");

		// 担当部署選択ページのリストをリフレッシュします。
		$('ul#section_list-negotiationpage').listview("refresh");

		console.debug("responsiblesectionselectpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 担当者選択Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#responsiblepersonselectpage").live("pagebeforeshow", function(event, ui) {
		console.debug("responsiblepersonselectpage pagebeforeshow start.");
		
		// 担当者選択ページのリストを生成します。
		var sectionId = $('#responsiblepersonselectpage').data("sectionId");
		if (sectionId != undefined && sectionId != '') {
			createStaffsSelectionList($('#responsiblepersonselectpage').data("sectionId"));
		} else {
			createStaffsSelectionList2();
		}

		// 担当者選択ページのリストをリフレッシュします。
		$('ul#sectionstaff_list-negotiationpage').listview("refresh");

		console.debug("responsiblepersonselectpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 担当部署選択Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#responsiblesectionselectpage").live("pageshow", function(event, ui) {
		console.debug("responsiblesectionselectpage pageshow start.");

		console.debug("responsiblesectionselectpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 担当者選択Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#responsiblepersonselectpage").live("pageshow", function(event, ui) {
		console.debug("responsiblepersonselectpage pageshow start.");

		console.debug("responsiblepersonselectpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 担当部署選択Pageの選択イベントです。
	// -----------------------------------------------------------------
	$("[name='responsiblesectionselect']").live("click", function(event, ui) {
		console.debug("responsiblesectionselectpage click start.");

		// 呼出し元コントロールにデータを設定します。
		var sourceControl = $("#" + $("#responsiblesectionselectpage").data("calledControlId"));
		var sectionID = $(event.target).attr('id');
		if (sectionID != '') {
			$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_ID_ATTR'), sectionID);
			var nodeCurrentSection = $(xmlSectionsList).find("Section[id='" + sectionID + "']");
			var sectionName = $(nodeCurrentSection).attr("abbreviated_name");
			var parentSectionName = getParetSectionName(nodeCurrentSection);
			if (parentSectionName != undefined && parentSectionName != "") {
				sectionName = parentSectionName + " " + sectionName;
			}
			$(sourceControl).val(sectionName);
		} else {
			$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_ID_ATTR'), '');
			$(sourceControl).val('');
		}

		console.debug("responsiblesectionselectpage click ended. " + $('#responsiblesectionselectpage').data("calledPage"));
		$.mobile.changePage('#' + $('#responsiblesectionselectpage').data("calledPage"), {transition:'slide'});
	});

	// -----------------------------------------------------------------
	// 担当者選択Pageの選択イベントです。
	// -----------------------------------------------------------------
	$("[name='responsiblepersonselect']").live("click", function(event, ui) {
		console.debug("responsiblepersonselectpage click start.");

		// 呼出し元コントロールにデータを設定します。
		var sourceControl = $("#" + $("#responsiblepersonselectpage").data("calledControlId"));
		var staffID = $(event.target).attr('id');
		if (staffID != '') {
			$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_ID_ATTR'), $(event.target).attr('id'));
			$(sourceControl).val($(event.target).text());

			if ($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR') != undefined && $(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR') != "") {
				$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR'), getSectionId($(event.target).attr('id')));
			}

			if ($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR') != undefined && $(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR') != "") {
				$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR'), getSectionName($(event.target).attr('id')));
			}
		} else {
			$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_ID_ATTR'), '');
			$(sourceControl).val('');

			if ($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR') != undefined && $(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR') != "") {
				$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_ID_ATTR'), '');
			}

			if ($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR') != undefined && $(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR') != "") {
				$(sourceControl).attr($(sourceControl).attr('RESPONSIBLE_SETTEING_POST_NAME_ATTR'), '');
			}
		}

		console.debug("responsiblepersonselectpage click ended. " + $('#responsiblepersonselectpage').data("calledPage"));
		$.mobile.changePage('#' + $('#responsiblepersonselectpage').data("calledPage"), {transition:'slide'});
	});

	// -----------------------------------------------------------------
	// 共通部品ページの戻るボタンclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='returnback-']").live("click", function(event, ui) {
		console.debug($(this).attr('id') + " click start.");

		// 自分自身（子ページ）の戻りページを取得する。
		var pageId = $(this).closest('[data-role="page"]').attr("id");
		var returnbackPage = $('#' + pageId).data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}

		console.debug("[id='returnback'] click ended. " + returnbackPage);
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 設定ページのパスワードフィールドのblurイベントです。
	// 思いっきりテストです。
	// -----------------------------------------------------------------
	$("#loginPWD-environmentpage").blur(function(){
		//var md5 = CybozuLabs.MD5.calc($("#loginPWD-environmentpage").val());
		//$("#password_MD5-environmentpage").text(md5);
		var PassPhrase = $("#PassPhrase").text();
		var Bits = $("#BitLength").text();
		var MattsRSAkey = cryptico.generateRSAKey(PassPhrase, Bits); 
		$("#MattsRSAkey").text(MattsRSAkey);
		var MattsPublicKeyString = cryptico.publicKeyString(MattsRSAkey);
		$("#MattsPublicKey").text(MattsPublicKeyString);
		var EncryptionResult = cryptico.encrypt($("#loginPWD-environmentpage").val(), MattsPublicKeyString);
		$("#EncryptionResult").text(EncryptionResult.cipher);
		var DecryptionResult = cryptico.decrypt(EncryptionResult.cipher, MattsRSAkey);
		$("#DecryptionResult").text(DecryptionResult.plaintext);
	});


});

// -----------------------------------------------------------------
// 商談リストを生成します。
// -----------------------------------------------------------------
function createNegotiationList(nodeNegotiation, targetNegotiationListControlSets){
	// リストに追加するHTMLを取得します。
	var negotiationHtml = $('htmlContents', targetNegotiationListControlSets).attr('html');

	// 埋込み文字列を該当データに置き換えます。
	$('setItem', targetNegotiationListControlSets).each(function(){
		var settingValue = $(nodeNegotiation).attr($(this).attr('item'));
		if (settingValue == undefined) {
			settingValue = $("#" + $(this).attr('item'), nodeNegotiation).attr("value");
		}
		negotiationHtml = negotiationHtml.replace($(this).attr('targetString'), settingValue);
	})

	// リストに追加します。
	var appendHtmlList = $('htmlContents', targetNegotiationListControlSets).attr('appendTargetListId');
	$(negotiationHtml).appendTo(appendHtmlList);
	return;
}

// -----------------------------------------------------------------
// 商談リストを追加します。
// -----------------------------------------------------------------
function addNegotiationList(nodeNegotiation, negoCount){
	console.debug("addNegotiationList() execute start.");

	negoCount ++;
	createNegotiationList(nodeNegotiation, $(xmlNegotiationControlList).find("htmlBusinessListControlSets"));
	return negoCount;
}

// -----------------------------------------------------------------
// 商談リストを初期化します。
// -----------------------------------------------------------------
function initializeNegotiationList(){
	console.debug("initializeNegotiationList() execute start.");

	var nodeNegotiationHtml = $(xmlNegotiationControlList).find("htmlBusinessListControlSets htmlContents");
	$($(nodeNegotiationHtml).attr("appendTargetListId") + ' li').remove();
	return;
}

// -----------------------------------------------------------------
// 商談リストをリフレッシュします。
// -----------------------------------------------------------------
function refreshNegotiationList(negoCount){
	console.debug("refreshNegotiationList() execute start.");

	var nodeNegotiationHtml = $(xmlNegotiationControlList).find("htmlBusinessListControlSets htmlContents");
	if ($(nodeNegotiationHtml).attr("settingListCountId") != "") {
		$($(nodeNegotiationHtml).attr("settingListCountId")).text("" + negoCount + "");
	}
	$($(nodeNegotiationHtml).attr("appendTargetListId")).listview("refresh");
	return;
}

// -----------------------------------------------------------------
// 商談選択リストを追加します。
// -----------------------------------------------------------------
function addNegotiationSelectionList(nodeNegotiation, negoCount){
	console.debug("addNegotiationSelectionList() execute start.");

	negoCount ++;
	createNegotiationList(nodeNegotiation, $(xmlNegotiationControlList).find("htmlSelectionBusinessListControlSets"));
	return negoCount;
}

// -----------------------------------------------------------------
// 商談選択リストをリフレッシュします。
// -----------------------------------------------------------------
function refreshNegotiationSelectionList(negoCount){
	console.debug("refreshNegotiationSelectionList() execute start.");

	var nodeNegotiationHtml = $(xmlNegotiationControlList).find("htmlSelectionBusinessListControlSets htmlContents");
	if ($(nodeNegotiationHtml).attr("settingListCountId") != "") {
		$($(nodeNegotiationHtml).attr("settingListCountId")).text("" + negoCount + "");
	}
	$($(nodeNegotiationHtml).attr("appendTargetListId") + ' ul').listview("refresh");
	return;
}

// -----------------------------------------------------------------
// 顧客選択リストを追加します。
// -----------------------------------------------------------------
function addCustomersSelectionList(nodeCustomer){
	var customerHtml = 
			  "<li>"
			+    "<a href='#' name='customersSelectionItem' customersId='" + $(nodeCustomer).attr("id") + "'>"
			+    	"<h3>" + $(nodeCustomer).attr("name") + "</h3>"
			+    	"<p>" + $(nodeCustomer).attr("id") + "</p>"
			+    "</a>"
			+  "</li>"
			;
	$(customerHtml).appendTo("#customersselectpage_customers_list");
	return;
}

// -----------------------------------------------------------------
// 製品選択リストを生成します。
// -----------------------------------------------------------------
function createProductsSelectionList(){
	$("Product", xmlProductsList).each(function(){
		var productsHtml = 
				  "<li>"
				+    "<a href='#' name='productsSelectionItem' productId='" + $(this).attr("id") + "'>"
				+    	"<h3>" + $(this).attr("name") + "</h3>"
				+    	"<p>" + $(this).attr("id") + "</p>"
				+    "</a>"
				+  "</li>"
				;
		$(productsHtml).appendTo("#products_list-negotiationpage");
	})
	return;
}

// -----------------------------------------------------------------
// 部署選択リストを生成します。
// -----------------------------------------------------------------
function createSectionsSelectionList() {
	$(xmlSectionsList).find("SectionsList").each(function() {
		var nodeAppendTo = $("#section_list-negotiationpage");
		var listHtml = "";
		$(this).children("Section").each(function() {
			listHtml += addSectionsSelectionList(this);
		})
		$(listHtml).appendTo(nodeAppendTo);
	})
	$(addSectionsClearList()).appendTo("#section_list-negotiationpage");
	return;
}
function addSectionsSelectionList(nodeData){
	var listHtml = "";
	if ($(nodeData).children("Section").length > 0) {
		listHtml += "<li sectionId='" + $(nodeData).attr("id") + "'>" +  $(nodeData).attr("name") + "<ul>";
		$(nodeData).children("Section").each(function() {
			listHtml += addSectionsSelectionList(this);
		})
		listHtml += "</ul></li>";
	} else {
		listHtml = "<li>"
				 + "<a href='#' name='responsiblesectionselect' id='" + $(nodeData).attr("id") + "'>"
				 + $(nodeData).attr("name")
				 + "</a>"
				 + "</li>"
			;
	}
	return listHtml;
}
function addSectionsClearList(){
	return "<li><a href='#' name='responsiblesectionselect' id=''>クリア</a></li>";
}

// -----------------------------------------------------------------
// 担当者選択リストを生成します。
// -----------------------------------------------------------------
function createStaffsSelectionList(sectionId){
	// 担当者選択ページのリストを削除します。
	$("li", 'ul#sectionstaff_list-negotiationpage').remove();

	// 担当者選択ページのリストを追加します。
	$(xmlSectionsList).find("SectionsList").each(function() {
		var nodeAppendTo = $("#section_list-negotiationpage");
		var listHtml = "";
		$(this).find("Section#" + sectionId).each(function() {
			listHtml += addStaffsSelectionList(this);
			$(listHtml).appendTo("#sectionstaff_list-negotiationpage");
		})
	})
	$(addStaffsClearList()).appendTo("#sectionstaff_list-negotiationpage");
	return;
}
function addStaffsSelectionList(nodeData){
	var listHtml = "";
	$(nodeData).children("Staff").each(function() {
		listHtml += "<li>"
				 + "<a href='#' name='responsiblepersonselect' id='" + $(this).attr("id") + "'>"
				 + $(this).attr("name")
				 + "</a>"
				 + "</li>"
			;
	})
	return listHtml;
}
function addStaffsClearList(){
	return "<li><a href='#' name='responsiblepersonselect' id=''>クリア</a></li>";
}

// -----------------------------------------------------------------
// 担当者選択リストを生成します。（階層化メニュー版）
// -----------------------------------------------------------------
function createStaffsSelectionList2(){
	// 担当者選択ページのリストを削除します。
	$("li", 'ul#sectionstaff_list-negotiationpage').remove();

	// 担当者選択ページのリスト（階層化メニュー付き）を追加します。
	$(xmlSectionsList).find("SectionsList").each(function() {
		var nodeAppendTo = $("#section_list-negotiationpage");
		var listHtml = "";
		$(this).children("Section").each(function() {
			listHtml += addStaffsSelectionList2(this);
		})
		$(listHtml).appendTo("#sectionstaff_list-negotiationpage");
	})
	$(addStaffsClearList2()).appendTo("#sectionstaff_list-negotiationpage");
	return;
}
function addStaffsSelectionList2(nodeData){
	var listHtml = "";
	var childSection  = $(nodeData).children("Section");
	if ($(nodeData).children("Section").length > 0 || $(nodeData).children("Staff").length > 0) {
		listHtml += "<li sectionId='" + $(nodeData).attr("id") + "'>" +  $(nodeData).attr("name") + "<ul>";
		$(nodeData).children("Section").each(function() {
			listHtml += addStaffsSelectionList2(this);
		})
		$(nodeData).children("Staff").each(function() {
			listHtml += addStaffsSelectionList2(this);
		})
		listHtml += "</ul></li>";
	} else {
		listHtml = "<li>"
				 + "<a href='#' name='responsiblepersonselect' id='" + $(nodeData).attr("id") + "'>"
				 + $(nodeData).attr("name")
				 + "</a>"
				 + "</li>"
			;
	}
	return listHtml;
}
function addStaffsClearList2(){
	return "<li><a href='#' name='responsiblepersonselect' id=''>クリア</a></li>";
}

// -----------------------------------------------------------------
// 担当者名選択コントロールから所属部署IDを取得します。
// -----------------------------------------------------------------
function getSectionId(staffId) {
	var nodeCurrent = $(xmlSectionsList).find("Staff[id='" + staffId + "']");
	var nodeSection = $(nodeCurrent).parent("Section");
	return $(nodeSection).attr("id");
}

// -----------------------------------------------------------------
// 担当者名選択コントロール・担当部署選択コントロールから所属部署IDを取得します。
// -----------------------------------------------------------------
function getSectionName(staffId) {
	var nodeCurrent = $(xmlSectionsList).find("Staff[id='" + staffId + "']");
	var nodeSection = $(nodeCurrent).parent("Section");
	var sectionName = $(nodeSection).attr("abbreviated_name");
	var parentSectionName = getParetSectionName(nodeSection);
	if (parentSectionName != undefined && parentSectionName != "") {
		sectionName = parentSectionName + " " + sectionName;
	}
	return sectionName;
}

function getParetSectionName(nodeCurrentSection){
	var sectionName = "";
	if ($(nodeCurrentSection).parent("Section").length > 0) {
		var nodeParentSection = $(nodeCurrentSection).parent("Section");
		var sectionName = $(nodeParentSection).attr("abbreviated_name");
		parentSectionName = getParetSectionName(nodeParentSection);
		if (parentSectionName != undefined && parentSectionName != "") {
			sectionName = parentSectionName + " " + sectionName;
		}
	}
	return sectionName;
}
