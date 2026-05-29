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
	// 商談ページのメインメニューボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("[menutype='negotiation_main_menu']").live("click", function(event, ui) {
		console.debug("[menutype='negotiation_main_menu'] click start.");

		var transpage= $(this).attr("transpage");
		if (transpage != undefined && transpage != "") {
			// 遷移先ページに遷移します。
			console.debug("[menutype='negotiation_main_menu']  click ended.");
			$.mobile.changePage('#' + transpage);
		} else {
			// サブメニューをトグル表示します。
			console.debug("[menutype='negotiation_main_menu']  click ended.");
			$("#" + $(this).attr('submenuid')).slideToggle('fast');	// "slow" or "normal" or "fast"
		}
	});

	// -----------------------------------------------------------------
	// 商談ページのサブメニューボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("[menutype='negotiation_sub_menu']").live("click", function(event, ui) {
		console.debug("pagetype='newnegotiation_sub_menu'] click start.");

		// サブメニューをトグル表示します。
		var parentUL = $(this).closest('ul');
		parentUL.slideToggle('fast');							// "slow" or "normal" or "fast"

		var transpage= $(this).attr("transpage");
		if (transpage != undefined && transpage != "") {
			// 遷移先ページに遷移します。
			console.debug("[menutype='negotiation_sub_menu']  click ended.");
			$.mobile.changePage('#' + transpage);
		} else {
			console.debug("[menutype='negotiation_sub_menu']  click ended.");
		}
	});

	// -----------------------------------------------------------------
	// 担当商談への遷移イベントです。
	//   ■ PortalPageの「アラーム商談」リストのクリックイベント
	//   ■ negotiationlistpageの「商談」リストのクリックイベント
	//   ■ negotiationlistpageの「追加」ボタンのクリックイベント
	// -----------------------------------------------------------------
	$("a[href='#negotiationbasepage']").live("click", function(event, ui) {
		console.debug("a[href='#negotiationbasepage'] click start.");

		// 商談データを初期設定します。
		var BUSINESS_ID = $(this).attr("BUSINESS_ID");
		if (BUSINESS_ID == undefined || BUSINESS_ID == "") {
			initNegotiationPage(null);
		} else {
			initNegotiationPage(BUSINESS_ID);
		}
		var params = new String("BUSINESS_ID=" + BUSINESS_ID + ";");
		$("#negotiationbasepage").data('params', params);

		pageId = $(this).closest('[data-role="page"]').attr("id");
		$("#negotiationbasepage").data('returnbackPage', pageId);
		
		console.debug("a[href='#negotiationbasepage'] click ended.");
	});

	// -----------------------------------------------------------------
	// 商談一覧Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationlistpage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationlistpage pagebeforeshow start.");

		// 商談リストを初期化します。
		initializeNegotiationList();

		console.debug("negotiationlistpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談一覧Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationlistpage").live("pageshow", function(event, ui) {
		console.debug("negotiationlistpage pageshow start.");

		// 商談リストに商談情報を追加します。
		var negoCount = 0;
		$("business", xmlNegotiationList).each(function(){
			negoCount = addNegotiationList(this, negoCount);
		})
		refreshNegotiationList(negoCount);
		
		// 商談ページの戻りを予め設定しておく。
		$("#negotiationbasepage").data('returnbackPage', 'negotiationlistpage');

		console.debug("negotiationlistpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談一覧Pageの新規商談ボタンクリックイベントです。
	// -----------------------------------------------------------------
	$("[name='newNegotiationItem']").live("click", function(event, ui) {
		console.debug("[name='newNegotiationItem'] click start.");

		// 商談データを初期化設定します。
		initNegotiationPage(null);

		var params = new String("BUSINESS_ID=;");
		$("#negotiationbasepage").data('params', params);

		console.debug("[name='newNegotiationItem'] click ended.");
	});

	// -----------------------------------------------------------------
	// 担当商談Pageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#negotiationbasepage").live("pagebeforeshow", function(event, ui) {
		console.debug("negotiationbasepage pagebeforeshow start. at params=" + $("#negotiationbasepage").data('params'));

		var BUSINESS_ID = "";
		var params = $("#negotiationbasepage").data('params');
		if (params == "" || params == undefined) {
			return;
		}
		BUSINESS_ID = getParams(params, "BUSINESS_ID");
		$("#negotiationbasepage").removeData('params');
		$("#negotiationbasepage").data('BUSINESS_ID', BUSINESS_ID);

		initNegotiationControl(pageId);
		console.debug("negotiationbasepage pagebeforeshow ended. at BUSINESS_ID =" + $("#negotiationbasepage").data('BUSINESS_ID'));
	});

	// -----------------------------------------------------------------
	// 商談Pageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("[name='negotiationpage']").live("pageshow", function(event, ui) {
		var pageId = $(this).attr('id');
		console.debug("[name='negotiationpage'] pageshow start. pageId=" + pageId);

		// 子ページの戻りを予め設定しておく。
		$("#negotiationselectpage").data('returnbackPage', 'negotiationbasepage');			// 商談選択
		$("#negotiationsearchpage").data('returnbackPage', 'negotiationbasepage');			// 商談検索
		$("#customersselectpage").data('returnbackPage', 'negotiationbasepage');			// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'negotiationbasepage');				// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'negotiationbasepage');				// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'negotiationbasepage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'negotiationbasepage');	// 担当者選択

		// ui-btn-activeを削除して、アクティブボタンのハイライト表示を抑止します。
		$("[data-role='footer']", this).find("a").each(function(){
			var btnActive = $(this).attr('class');
			if (btnActive.indexOf('ui-btn-active') >= 0) {
				$(this).removeClass('ui-btn-active');
			}
		});

		console.debug("[name='negotiationpage'] pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 商談Pageのswipeイベントです。
	// -----------------------------------------------------------------
	$("[id^='negotiation']").live("swiperight", function(event) {
		var pageId = $(this).attr("id");
		pageId = $(this).closest('[data-role="page"]').attr("id");
		if (pageId != undefined) {
			$(xmlNegotiationControlList).find("swipe" + "[page='" + pageId + "']").each(function(){
				var swipPageId = $(this).attr("swiperight");
				if (swipPageId != undefined && swipPageId != "") {
					$.mobile.changePage(swipPageId, {transition:'slide', reverse: true });
				}
			});
		}
	});
	$("[id^='negotiation']").live('swipeleft', function(event) {
		var pageId = $(this).attr("id");
		pageId = $(this).closest('[data-role="page"]').attr("id");
		if (pageId != undefined) {
			$(xmlNegotiationControlList).find("swipe" + "[page='" + pageId + "']").each(function(){
				var swipPageId = $(this).attr("swipeleft");
				if (swipPageId != undefined && swipPageId != "") {
					$.mobile.changePage(swipPageId, {transition:'slide'});
				}
			});
		}
	});

	// -----------------------------------------------------------------
	// 「editType="money"(金額編集)」フィールドのblurイベントです。
	// -----------------------------------------------------------------
	$("[editType='money']").blur(function(){
		console.debug("[editType='money'] start.");
		$(this).attr("value", addFigure($(this).attr("value")));
	});

	// -----------------------------------------------------------------
	// 「actionTiming="doBlur"(フォーカス移動)」フィールドのblurイベントです。
	// -----------------------------------------------------------------
	$("[actionTiming='doBlur']").blur(function(){
		console.debug("[actionTiming='doBlur'] start. item=" + $(this).attr("id") + ", value=" + $(this).attr("value"));
		var targetHtmlNode = this;
		var targetHtmlId = new String($(this).attr("id"));
		var settingValue =  $(this).attr("value");

		// 「editType="money"」フィールドを金額編集します。
		if ($(this).attr("editType") == 'money') {
			$(this).attr("value", addFigure(settingValue));
		}
		
		// 項目別にdoBlurイベント条件処理を実施します。
		executeConditions('doBlur', targetHtmlNode);

		console.debug("[actionTiming='doBlur'] ended.");
	});

	// -----------------------------------------------------------------
	// 「actionTiming="doChange"(値変更)」フィールドのblurイベントです。
	// -----------------------------------------------------------------
	$("[actionTiming='doChange']").change(function(){
		console.debug("[actionTiming='doChange'] start. item=" + $(this).attr("id") + ", value=" + $(this).attr("value"));
		var targetHtmlNode = this;
		var targetHtmlId =  $(this).attr("id");
		var settingValue =  $(this).attr("value");
		
		// 項目別にdoChangeイベント条件処理を実施します。
		executeConditions('doChange', targetHtmlNode);
		
		console.debug("[actionTiming='doChange'] ended.");
	});

	// -----------------------------------------------------------------
	// 「商談登録」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='negotiation_regist']").live("click", function(){
		console.debug("[id='negotiation_regist'] click start.");

		if (!window.confirm("入力した商談情報を登録しますか ？")) {
			console.debug("[id='negotiation_regist'] click ended.[cancel]");
			return;
		}

		// @TODO 商談登録せよ！！！！
		var BUSINESS_ID = $("#negotiationbasepage").data('BUSINESS_ID');
		if (BUSINESS_ID == undefined || BUSINESS_ID == "") {
			setNegotiationData(null);
		} else {
			setNegotiationData(BUSINESS_ID);
		}

		if ($("#STAGE-negotiationbasepage").val() == "salesstage_contract") {
			$.mobile.changePage('#salesstage_contract_dialog',  {transition: 'pop', role: 'dialog'});
		} else {
			$("#salesstage_contract_image").css("display", "none");
		}
		console.debug("[id='negotiation_regist'] click ended.");
	});

	// -----------------------------------------------------------------
	// 「商談最初からやり直し」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='negotiation_undo']").live("click", function(){
		console.debug("[id='negotiation_undo'] click start.");

		if (!window.confirm("入力した商談情報を廃棄して、やり直しますか ？")) {
			console.debug("[id='negotiation_undo'] click ended.[cancel]");
			return;
		}
		
		var pageId = $(this).attr("id");
		pageId = $(this).closest('[data-role="page"]').attr("id");
		var BUSINESS_ID = $("#negotiationbasepage").data('BUSINESS_ID');
		if (BUSINESS_ID == undefined || BUSINESS_ID == "") {
			initNegotiationPage(null);
		} else {
			initNegotiationPage(BUSINESS_ID);
		}

		$.mobile.changePage('#' + pageId, { allowSamePageTransition: true });
		console.debug("[id='negotiation_undo'] click ended." + '#' + pageId);
	});

	// -----------------------------------------------------------------
	// 「商談削除」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='negotiation_delete']").live("click", function(){
		console.debug("[id='negotiation_undo'] click start.");

		if (!window.confirm("商談情報を削除しますか ？")) {
			console.debug("[id='negotiation_delete'] click ended.[cancel]");
			return;
		}
		
		// @TODO 商談登録せよ！！！！

		$.mobile.changePage('#' + pageId, { allowSamePageTransition: true });
		console.debug("[id='negotiation_delete'] click ended." + '#' + pageId);
	});

	// -----------------------------------------------------------------
	// 「Homeへ戻る」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='returnhome']").live("click", function(){
		console.debug("id='" + $(this).attr('id') + "' click start.");

		if (!window.confirm("ホームページに戻りますか ？")) {
			console.debug("id='" + $(this).attr('id') + "' click ended.[cancel]");
			return;
		}

		console.debug("id='" + $(this).attr('id') + "' click ended. " + HOME_PAGE);
		$.mobile.changePage(HOME_PAGE, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 「呼出し元へ戻る」ボタンのclickイベントです。
	// -----------------------------------------------------------------
	$("[id^='returnbacklist-']").live("click", function(){
		console.debug("id='" + $(this).attr('id') + "' click start.");

		var returnbackPage = $("#negotiationbasepage").data('returnbackPage');
		if (returnbackPage == "" || returnbackPage == undefined) {
			console.debug("[name='returnback'] click ended.[nothing]");
			return;
		}

		if (!window.confirm("元のページに戻りますか ？")) {
			console.debug("id='" + $(this).attr('id') + "' click ended.[cancel]");
			return;
		}
		console.debug("id='" + $(this).attr('id') + "' click ended. " + returnbackPage);
		$.mobile.changePage('#' + returnbackPage, {transition:'slide', reverse: true });
	});

	// -----------------------------------------------------------------
	// 契約ダイアログPageのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#salesstage_contract_dialog").live("pagebeforeshow", function(event, ui) {
		console.debug("salesstage_contract_dialog pagebeforeshow start.");
		console.debug("salesstage_contract_dialog pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 契約ダイアログPageのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#salesstage_contract_dialog").live("pageshow", function(event, ui) {
		console.debug("salesstage_contract_dialog pageshow start.");

		setTimeout('closeSalesstageContractDialog()', OPEN_DIALOG_SALES_STAGE_CONTRACT_TIMES * 1000);

		console.debug("salesstage_contract_dialog pageshow ended.");
	});

});

// -----------------------------------------------------------------
// 契約ダイアログPageのOpen タイムアウトイベントです。
// -----------------------------------------------------------------
function closeSalesstageContractDialog() {
	console.debug("closeSalesstageContractDialog start.");
	$("#salesstage_contract_dialog").dialog("close");
	console.debug("closeSalesstageContractDialog ended.");
}

// -----------------------------------------------------------------
// 商談ページを初期化します。
// -----------------------------------------------------------------
function initNegotiationPage(BUSINESS_ID) {
	console.debug("initNegotiationPage() execute start. -------------------------------------------- BUSINESS_ID=" + BUSINESS_ID);
	// 該当商談情報を取得します。
	var nodeTargetData = null;
	var negotiationName = "";
	if (BUSINESS_ID != undefined && BUSINESS_ID != null) {
		nodeTargetData = $(xmlNegotiationList).find("[BUSINESS_ID='" + BUSINESS_ID + "']");
		negotiationName = $(nodeTargetData).attr("BUSINESS_NAME");
	} else {
		BUSINESS_ID = null;
		negotiationName = "";
		nodeTargetData = $(xmlNegotiationControlList).find("businessTemplate business");
	}
	var nodeInitialData = $(xmlNegotiationControlList).find("businessTemplate business");

	// ----------------------------------------------------------
	// 商談情報ページのタイトルを初期設定します。
	// ----------------------------------------------------------
	if (BUSINESS_ID == null) {
		$("#pagetitle_negotiationbasepage").text("商談基本");				// 商談基本ページ
		$("[name='pagetitle_negotiationdetailpage']").each(function() {
			$(this).text("商談詳細");										// 商談詳細ページ
		});
		$("[name='pagetitle_negotiationcheckpage']").each(function() {
			$(this).text("ｽﾃｰｼﾞﾁｪｯｸ");										// セールスステージチェックページ
		});
		$("#pagetitle_negotiationcostplanpage").text("計画原価");			// 計画原価ページ
		$("#pagetitle_negotiationvisitlogpage").text("活動履歴");			// 活動履歴ページ
		$("#pagetitle_schedulereportpage").text("予定と報告");			// 予定と報告ページ
		$("#pagetitle_newschedulepage").text("新規訪問予定");				// 新規訪問予定ページ
	} else {
		$("#pagetitle_negotiationbasepage").text(negotiationName);			// 商談基本ページ
		$("[name='pagetitle_negotiationdetailpage']").each(function() {
			$(this).text(negotiationName);									// 商談詳細ページ
		});
		$("[name='pagetitle_negotiationcheckpage']").each(function() {
			$(this).text(negotiationName);									// セールスステージチェックページ
		});
		$("#pagetitle_negotiationcostplanpage").text(negotiationName);		// 計画原価ページ
		$("#pagetitle_negotiationvisitlogpage").text(negotiationName);		// 活動履歴ページ
		$("#pagetitle_schedulereportpage").text(negotiationName);			// 予定と報告ページ
		$("#pagetitle_newschedulepage").text(negotiationName);				// 新規訪問予定ページ
	}

	// ----------------------------------------------------------
	// 商談情報ページの各フィールドを初期設定設定します。
	// ----------------------------------------------------------
	$("businessControlSets", xmlNegotiationControlList).each(function(){
		$("item", this).each(function(){
			var id = $(this).attr("id");
			var page = $(this).attr("page");
			$("control", this).each(function(){
				var controlType = $(this).attr("controlType");
				var valueId = $(this).attr("valueId");
				var controlName = $(this).attr("controlName");
				var settingValueAttr = $(this).attr("settingValueAttr");
				var visibility = $(this).attr("visibility");
				var disabled = $(this).attr("disabled");
				var required = $(this).attr("required");
				
				var settingValue  = "";
				var htmlId = "#" + valueId + "-" + page;
				var htmlName = controlName + "-" + page;
				var consolIdName = htmlId;
				if ((visibility == undefined || visibility == "true") && $(htmlId) != undefined) {
					// 表示データを設定します。
					if (nodeTargetData != undefined && nodeTargetData != null) {
						// 更新の場合、dataNodeのTopから属性を取得する
						settingValue = $(nodeTargetData).attr(id);
						if (settingValue == undefined) {
							// dataNodeの子エレメントから取得する
							settingValue = $("#" + id, nodeTargetData).attr("value");
							if (settingValue == undefined) {
								// dataNodeの子エレメントにもデータがない場合は、子IDで取得する
								settingValue = $("#" + valueId, nodeTargetData).attr("value");
							}
						} 
						if (settingValue == undefined) {
							// 設定データがundefinedならば、初期値を設定する。
							settingValue = $(nodeInitialData).attr(id);
							if (settingValue == undefined) {
								// dataNodeの子エレメントから取得する
								settingValue = $("#" + id, nodeInitialData).attr("value");
								if (settingValue == undefined) {
									// dataNodeの子エレメントにもデータがない場合は、子IDで取得する
									settingValue = $("#" + valueId, nodeInitialData).attr("value");
								}
							} 
						}
					}
					if (settingValueAttr != "") {
						if (settingValueAttr == "val()") {
							// textBox
							if (controlType == 'money') {
								settingValue = addFigure(settingValue);
							}
							$(htmlId).val(settingValue);
						} else if (settingValueAttr == "text()") {
							// textArea
							$(htmlId).text(settingValue);
						} else if (settingValueAttr == "setRadio()") {
							// radioButton
							$("input[name='" + htmlName + "']").val([settingValue]); 
							consolIdName = htmlName;
						} else if (settingValueAttr == "checkBox()") {
							// checkBox
							if (settingValue == undefined || settingValue != "true") {
								$(htmlId).attr('checked', false); 
							} else {
								$(htmlId).attr('checked', true); 
							}
						} else if (settingValueAttr == "select()") {
							// dropDownListBox
							$(htmlId + " option[value='" + settingValue + "']").attr("selected", "selected");
						} else {
							// Attribute
							$(htmlId).attr(settingValueAttr, settingValue);
							consolIdName = htmlId + '.' + settingValueAttr;
						}
						if (settingValue != "") {
							console.debug(consolIdName + " = " + settingValue + ".");
						} else {
							console.debug(consolIdName + " = (nothing).");
						}
					}

					// doBlur処理を実施します。
					$(this).find("[actionTiming='doBlur']").each(function(){
						executeConditions('doBlur', $(htmlId));
					})
					// doChange処理を実施します。
					$(this).find("[actionTiming='doChange']").each(function(){
						executeConditions('doChange', $(htmlId));
					})
				}
				if (required != undefined && required == "true" && $(htmlId) != undefined) {
					// 必須入力を設定します。
					$(htmlId).css("required", "required");
				}
				if (visibility != undefined && visibility == "false" && $(htmlId) != undefined) {
					// 表示/非表示を設定します。
					$(htmlId).css("display", "none");
				}
				if (disabled != undefined && $(htmlId) != undefined) {
					// 有効/無効を設定します。
					if (disabled == "true") {
						$(htmlId).css("disabled", "disabled");
					} else {
						$(htmlId).css("disabled", "");
					}
				}
			})
		})
	})

	console.debug("initNegotiationPage() execute ended. --------------------------------------------");
	return;
}

// -----------------------------------------------------------------
// 該当商談ページのコントロールを初期化します。
// -----------------------------------------------------------------
function initNegotiationControl(targetPage) {
	console.debug("initNegotiationControl() execute start. -------------------------------------------- targetPage=" + targetPage);

	// ----------------------------------------------------------
	// 商談情報ページの各フィールドを初期化します。
	// ----------------------------------------------------------
	$("businessControlSets", xmlNegotiationControlList).each(function(){
		$("item", this).each(function(){
			var id = $(this).attr("id");
			var page = $(this).attr("page");
			if (targetPage != page) {
				return;
			}
			$("control", this).each(function(){
				var controlType = $(this).attr("controlType");
				var valueId = $(this).attr("valueId");
				var controlName = $(this).attr("controlName");
				var visibility = $(this).attr("visibility");
				var settingValueAttr = $(this).attr("settingValueAttr");

				var htmlId = "#" + valueId + "-" + page;
				var htmlName = controlName + "-" + page;
				var consolIdName = htmlId;
				if ((visibility == undefined || visibility == "true") && $(htmlId) != undefined) {
					if (settingValueAttr != "") {
						if (settingValueAttr == "select()") {
							// dropDownListBox
							$(htmlId).selectmenu();
							$(htmlId).selectmenu("refresh", true);
							console.debug("[dropDownList] " + htmlId + " refresh. ");
						}
						if (controlType == "radioButton") {
							// radioButton
							console.debug("[radiobutton] " + htmlName + " = " + $("input[name='" + htmlName + "']:checked").val() + "(refresh).");
							$("input[name='" + htmlName + "']").checkboxradio("refresh"); 
						}
						if (controlType == "checkBox") {
							// checkBox
							var checkedValue = $(htmlId + ":checked").val();
							console.debug("[checkbox] " + htmlId + " = " + checkedValue + "(refresh).");
							if (!checkedValue || (checkedValue != 'on' && checkedValue != 'true')) {
								$(htmlId).attr('checked', false).checkboxradio('refresh');
							} else {
								$(htmlId).attr('checked', true).checkboxradio('refresh');
							}
						}
					}
				}
			})
		})
	})

	console.debug("initNegotiationControl() execute ended. --------------------------------------------");
	return;
}

// -----------------------------------------------------------------
// 商談データを設定します。
// -----------------------------------------------------------------
function setNegotiationData(BUSINESS_ID) {
	console.debug("setNegotiationData() execute start. -------------------------------------------- BUSINESS_ID=" + BUSINESS_ID);
	// 該当商談情報を取得します。
	var nodeTarget = null;
	var negotiationName = ""
	if (BUSINESS_ID != undefined && BUSINESS_ID != null) {
		nodeTargetData = $(xmlNegotiationList).find("[BUSINESS_ID='" + BUSINESS_ID + "']");
		negotiationName = $(nodeTargetData).attr("BUSINESS_NAME");
	} else {
		// 新規作成の雛形をDuplicateします。
		nodeTargetData = $(xmlNegotiationControlList).find("businessTemplate business").clone(true);
		negotiationName = ""
	}

	$("businessControlSets", xmlNegotiationControlList).each(function(){
		$("item", this).each(function(){
			var id = $(this).attr("id");
			var page = $(this).attr("page");
			$("control", this).each(function(){
				var controlType = $(this).attr("controlType");
				var valueId = $(this).attr("valueId");
				var controlName = $(this).attr("controlName");
				var gettingValueAttr = $(this).attr("gettingValueAttr");
				var required = $(this).attr("required");
				var visibility = $(this).attr("visibility");
				
				var gettingHtmlValue, settingValue;
				var htmlId = '#' + valueId + "-" + page;
				var htmlName = controlName + "-" + page;
				var consolIdName = htmlId;
				if (visibility == undefined || visibility == "true") {
					if (gettingValueAttr != "") {
						if (gettingValueAttr == "val()") {
							// textBox/dropDownList
							gettingHtmlValue = $(htmlId).val();
						} else if (gettingValueAttr == "getRadio()") {
							// radioButton
							gettingHtmlValue = $("input[name='" + htmlName + "']:checked").val();
							if (!gettingHtmlValue) {
								gettingHtmlValue = "";
							}
							consolIdName = htmlName;
						} else if (gettingValueAttr == "checkBox()") {
							// checkBox
							gettingHtmlValue = $(htmlId + ":checked").val();
							if (!gettingHtmlValue || (gettingHtmlValue != 'on' && gettingHtmlValue != 'true')) {
								gettingHtmlValue = "false";
							} else {
								gettingHtmlValue = "true";
							}
						} else if (gettingValueAttr == "text()") {
							// textArea
							gettingHtmlValue = $(htmlId).text();
						} else if (gettingValueAttr == "valName()") {
							// dropDownListから選択肢名称
							if (controlType == "dropDownList") {
								gettingHtmlValue = $("[value='" + $(htmlId).val() + "']", targetValElem).text();
								if (!gettingHtmlValue) {
									gettingHtmlValue = "";
								}
							} else {
								var targetValElem = $("[name='" + htmlName + "']:checked");
								gettingHtmlValue = $("[for='" + targetValElem.attr("id") + "']").text();
								consolIdName = htmlName;
							}
						} else {
							gettingHtmlValue = $(htmlId).attr(gettingValueAttr);
						}

						// データノードにHTMLから取得したデータを設定します。
						settingValue = $(nodeTargetData).attr(id);
						if (settingValue != undefined) {
							// dataNodeのTopエレメントに設定します。
							$(nodeTargetData).attr(id, gettingHtmlValue);
							console.debug("regidted Data id=" + id + ", value=" + $(nodeTargetData).attr(id) + ".");
						} else if ($("#" + id, nodeTargetData) != undefined) {
							// dataNodeの子エレメントに設定します。
							$("#" + id, nodeTargetData).attr("value", gettingHtmlValue);
							console.debug("regidted Data id=" + id + ", value=" + $("#" + id, nodeTargetData).attr("value") + ".");
						} else if ($("[id='" + valueId + "']", nodeTargetData) != undefined) {
							// dataNodeの子エレメントにもデータがない場合は、子IDでdataNodeを検索し設定します。
							$("#" + valueId, nodeTargetData).attr("value", gettingHtmlValue);
							console.debug("regidted Data id=" + valueId + ", value=" + $("#" + valueId, nodeTargetData).attr("value") + ".");
						}
					}
				}
			})
		})
	})

	// 新規商談登録時は、特別処理を行う。
	if (BUSINESS_ID == null) {
		// 商談IDは「"" + loginユーザID + yyyMMddHHmmss」としておく。
		var currentDate = new Date();
		BUSINESS_ID = "BUSiNESS_NEW_" + $('#loginID-environmentpage').val() + "_" + 
						("0000" + currentDate.getFullYear()).substring(("0000" + currentDate.getFullYear()).length - 4) +
						("00" + currentDate.getMonth() + 1).substring(("00" + currentDate.getMonth() + 1).length - 2) +
						("00" + currentDate.getDate()).substring(("00" + currentDate.getDate()).length - 2) +
						("00" + currentDate.getHours()).substring(("00" + currentDate.getHours()).length - 2) +
						("00" + currentDate.getMinutes()).substring(("00" + currentDate.getMinutes()).length - 2) +
						("00" + currentDate.getSeconds()).substring(("00" + currentDate.getSeconds()).length - 2)
						;
		// 新規商談を商談リストに追加します。
		$(nodeTargetData).attr('BUSINESS_ID', BUSINESS_ID);
		$(nodeTargetData).appendTo($("businessList", xmlNegotiationList));

		$("#negotiationbasepage").data('BUSINESS_ID', BUSINESS_ID);
	}
	console.debug("setNegotiationData() execute ended. --------------------------------------------");
	return;
}

// -----------------------------------------------------------------
// 項目別にdoBlur/doChangeイベントの条件処理を実施します。
// -----------------------------------------------------------------
function executeConditions(actionTiming, targetHtmlNode) {
	console.debug("executeConditions start." + actionTiming);
	var targetHtmlId = new String($(targetHtmlNode).attr("id"));
	var settingValue =  $(targetHtmlNode).attr("value");
	
	// 該当のコントロールを探します。
	var targetDataId = targetHtmlId.split("-")[0];
	var controlItemElement = $(xmlNegotiationControlList).find("[valueId='" + targetDataId + "']");
	if (controlItemElement) {
		var targetHtmlpage = $(controlItemElement).closest('item').attr('page');
		// 「actionTiming="xxxxx"」コンディションの処理を実施します。
		conditionsElement = $(controlItemElement).find("[actionTiming='" + actionTiming + "']");
		$("condition", conditionsElement).each(function(){
			var propertyKey = $(this).attr('property');
			var propertyValues = $(this).attr('value').split(",");
			if ($(this).attr('value') == undefined || $(this).attr('value') == "" || propertyValues.indexOf($(targetHtmlNode).attr(propertyKey)) > -1) {
				$("setting", this).each(function() {
					var doAction = $(this).attr('doAction');
					if (doAction && doAction != "") {
						// javascriptを実施します。
						eval(doAction);
						console.debug("eval(" + doAction + ");");
					} else {
						// プロパティ設定処理を実施します。
						var setteingHtmlId = $(this).attr('id');
						var setteingHtmlProperty = $(this).attr('property');
						var setteingHtmlPropertyVal = $(this).attr('value');
						if (setteingHtmlId && setteingHtmlId != "" && setteingHtmlProperty && setteingHtmlProperty != "") {
							if (setteingHtmlProperty == 'checked' || setteingHtmlProperty == 'selected') {
								$('#' + setteingHtmlId + '-' + targetHtmlpage).prop(setteingHtmlProperty, setteingHtmlPropertyVal);
							} else if (setteingHtmlProperty == 'disabled' || setteingHtmlProperty == 'readonly') {
								if (setteingHtmlPropertyVal == "true") {
									$('#' + setteingHtmlId + '-' + targetHtmlpage).prop(setteingHtmlProperty, true);
								} else {
									$('#' + setteingHtmlId + '-' + targetHtmlpage).removeAttr(setteingHtmlProperty);
								}
							} else {
								$('#' + setteingHtmlId + '-' + targetHtmlpage).attr(setteingHtmlProperty, setteingHtmlPropertyVal);
							}
							console.debug(setteingHtmlId + "-" + targetHtmlpage + "." + setteingHtmlProperty + "=" + setteingHtmlPropertyVal + ".");
						}
					}
				})
			}
		})
	}

	console.debug("executeConditions ended.");
}

// -----------------------------------------------------------------
// 原価計を計算します。
// -----------------------------------------------------------------
function setProfitSum(salesSum, costSum) {
	console.debug("setProfitSum start." + salesSum + ", " + costSum);
	
	if (checkNumeric(salesSum) == true && checkNumeric(costSum) == true && salesSum != 0 && costSum != 0) {
		var salesSum = 0.00 + salesSum.replace(/,/g, "");
		var costSum = 0.00 + costSum.replace(/,/g, "");
		var profitSum = 1.00 - costSum / salesSum;
		return  addFigure(Math.round((profitSum*10000)/100).toFixed(2)) + ' %';
	}
	return "";
	console.debug("setProfitSum start.");
}

// -----------------------------------------------------------------
// 商談選択一覧の表示/非表示を設定します。
// -----------------------------------------------------------------
//function setDisplayNegotiationSelectionList(selectionKeyword) {
//	$("#negotiationselectpage_negotiation_list li").each(function(){
//
//		$(this).css("display", "inline");
//		$(this).css("display", "");
//	})
//	$("#addNegotiationSelectionList").listview("refresh");
//	return;
//}

// -----------------------------------------------------------------
// 商談選択一覧の表示/非表示を設定します。
// -----------------------------------------------------------------
//function resetDisplayNegotiationSelectionList() {
//	$("#negotiationselectpage_negotiation_list li").each(function(){
//		$(this).css("display", "");
//	})
//	$("#addNegotiationSelectionList").listview("refresh");
//	return;
//}


