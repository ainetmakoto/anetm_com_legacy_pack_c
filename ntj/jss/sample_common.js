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
// 共通変数
// -----------------------------------------------------------------
	var		xmlNewsList;
	var		xmlScheduleList, loadedScheduleList=false;
	var		xmlNegotiationList;
	var		xmlNegotiationControlList;
	var		xmlSalesstageCheckList;
	var		xmlCustomersList;
	var		xmlSectionsList;
	var		xmlProductsList;

	var alermNegotiationListCount = 0;
	var selectNegotiationListCount = 0;
	
	// 契約おめでとうダイアログのOpen時間
	var OPEN_DIALOG_SALES_STAGE_CONTRACT_TIMES = 10;

// -----------------------------------------------------------------
// IE対応
// -----------------------------------------------------------------
	if (!('console' in window)) {
		window.console = {};
		window.console.debug = function(str){
		  return str;
		};
	} 

// -----------------------------------------------------------------
// お知らせを追加します。
// -----------------------------------------------------------------
function addNews(newsSource){
	console.debug("initializeNegotiationList() execute start.");

	$("<li>"+$(newsSource).text()+"</li>").appendTo("#newslist");
}

// -----------------------------------------------------------------
// アラーム商談リストを追加します。
// -----------------------------------------------------------------
function addAlermNegotiationList(nodeNegotiation, alermNegoCount){
	console.debug("addAlermNegotiationList() execute start.");

	if ($(nodeNegotiation).attr("ALARM") == "true") {
		alermNegoCount ++;
		createNegotiationList(nodeNegotiation, $(xmlNegotiationControlList).find("htmlAlermBusinessListControlSets"));
	}
	return alermNegoCount;
} 

// -----------------------------------------------------------------
// アラーム商談リストをリフレッシュします。
// -----------------------------------------------------------------
function refreshAlermNegotiationList(negoCount){
	console.debug("refreshAlermNegotiationList() execute start.");

	var nodeNegotiationHtml = $(xmlNegotiationControlList).find("htmlAlermBusinessListControlSets htmlContents");
	if ($(nodeNegotiationHtml).attr("settingListCountId") != "") {
		if (negoCount > 0) {
			$($(nodeNegotiationHtml).attr("settingListCountId")).text("" + negoCount + "");
		} else {
			$($(nodeNegotiationHtml).attr("settingListCountId")).text("");
		}
	}
	$($(nodeNegotiationHtml).attr("appendTargetListId")).listview("refresh");
	return;
}

// -----------------------------------------------------------------
// 商談チェックリストを追加します。
// -----------------------------------------------------------------
function addNegotiationCheckItemList(nodeCheckItems){
	var sales_stage_checklist_n = "#newnegotiationcheck_sales_stage_checklist_" +  $(nodeCheckItems).attr("stage");
	//$("li", sales_stage_checklist_n).remove();
	$("item",nodeCheckItems).each(function(){
		var checkItemHtml = "<li>" + $(this).text() + "</li>";
		$(checkItemHtml).appendTo(sales_stage_checklist_n);
	})
	$(sales_stage_checklist_n + " ul").listview("refresh");
	return;
} 

// -----------------------------------------------------------------
// ボタンの背景色を切り替えます。
// -----------------------------------------------------------------
function doActionNextmeetingButton(onButton, offButton){
	$(onButton).css("background-color", "#6facd5");
	$(offButton).css("background-color", "white");
} 

// -----------------------------------------------------------------
// 数値チェック
// -----------------------------------------------------------------
function checkNumeric(targetData)
{
	var strNum = new String(targetData).replace(/,/g, "");
	if ((strNum.replace(/^\s+|\s+$/g, "")).length == 0) {
		return false;	//"有効な整数ではありません。
	}

	if (strNum.match(/[^0-9]/g)) {
		// "", " ", " 1", "1a" をはじく。"01" を通す
		return false;	//"有効な整数ではありません。
	} else {
		return true; 	// 有効な整数が入力された
	}
}

// -----------------------------------------------------------------
// 入力された値が日付でYYYY/MM/DD形式になっているか調べる
// -----------------------------------------------------------------
function checkDate(targetData) {
	// 正規表現による書式チェック
	if(!targetData.match(/^\d{4}\/\d{2}\/\d{2}$/)){
		return false;
	}
	var vYear = targetData.substr(0, 4) - 0;
	var vMonth = targetData.substr(5, 2) - 1; // Javascriptは、0-11で表現
	var vDay = targetData.substr(8, 2) - 0;
	// 月,日の妥当性チェック
	if(vMonth >= 0 && vMonth <= 11 && vDay >= 1 && vDay <= 31){
		var vDt = new Date(vYear, vMonth, vDay);
		if(isNaN(vDt)) {
			return false;
		}else if(vDt.getFullYear() == vYear && vDt.getMonth() == vMonth && vDt.getDate() == vDay) {
			return true;
		}else{
			return false;
		}
	}else{
		return false;
	}
}

// -----------------------------------------------------------------
// 入力された値が日付でyyy/MM/dd hh:mm形式になっているか調べる
// -----------------------------------------------------------------
function checkDatetime(targetData) {
	// 正規表現による書式チェック
	if(!targetData.match(/^\d{4}\/\d{2}\/\d{2} \d{2}:\d{2}$/)){
		return false;
	}
	var vYear   = targetData.substr(0, 4) - 0;
	var vMonth  = targetData.substr(5, 2) - 1; // Javascriptは、0-11で表現
	var vDay    = targetData.substr(8, 2) - 0;
	var vHours  = targetData.substr(11, 2) - 0;
	var vMinutes = targetData.substr(14, 2) - 0;
	// 月,日の妥当性チェック
	if(vMonth >= 0 && vMonth <= 11 && vDay >= 1 && vDay <= 31 && vHours <= 23 && vMinutes <= 59){
		var vDt = new Date(vYear, vMonth, vDay, vHours, vMinutes);
		if(isNaN(vDt)) {
			return false;
		} else if(vDt.getFullYear() == vYear &&
				  vDt.getMonth() == vMonth &&
				  vDt.getDate() == vDay &&
				  vDt.getHours() == vHours &&
				  vDt.getMinutes() == vMinutes) {
			return true;
		} else {
			return false;
		}
	}else{
		return false;
	}
}

// -----------------------------------------------------------------
// 入力された値が時刻でhh:mm形式になっているか調べる
// -----------------------------------------------------------------
function checkTime(targetData) {
	// 正規表現による書式チェック
	if(!targetData.match(/^\d{2}:\d{2}$/)){
		return false;
	}
	var vHours  = targetData.substr(0, 2) - 0;
	var vMinutes = targetData.substr(3, 2) - 0;
	// 月,日の妥当性チェック
	if(vHours <= 23 && vMinutes <= 59){
		var vDt = new Date(2013, 0, 1, vHours, vMinutes);
		if(isNaN(vDt)) {
			return false;
		} else if(vDt.getHours() == vHours &&
				  vDt.getMinutes() == vMinutes) {
			return true;
		} else {
			return false;
		}
	}else{
		return false;
	}
}

// -----------------------------------------------------------------
// ２つの日付データが昇順であるかをチェックします。
// 引数 targetData1 比較データ
//      targetData2 被比較データ
// 戻り targetData1 < targetData2の場合trueを通知します。
// 注意 targetData1およびtargetData2は、正規な日付であることが前提。
// -----------------------------------------------------------------
function compareDatetime(targetData1, targetData2) {
	var vDt1 = (new Date(targetData1)).getTime();
	var vDt2 = (new Date(targetData2)).getTime();
	if(isNaN(vDt1) || isNaN(vDt2)) {
		return false;
	} else if(vDt1 <= vDt2) {
		return true;
	} else {
		return false;
	}
}

// -----------------------------------------------------------------
// 3桁カンマ区切り編集
// -----------------------------------------------------------------
function addFigure(str) {
	var num = new String(str).replace(/,/g, "");
	while(num != (num = num.replace(/^(-?\d+)(\d{3})/, "$1,$2")));
	return num;
}
    
// -----------------------------------------------------------------
// パラメータの取り出し
// -----------------------------------------------------------------
function getParams(paramString, targetParamString) {
	var paramValue = "";
	var params = new String(paramString).split(";");
	if (params.length > 0) {
		for (i = 0; i < params.length; i++) {
			var param =  new String(params[i]).split("=");
			if (param.length > 1) {
				if (param[0] == targetParamString) {
					paramValue = param[1];
					break;
				}
			}
		}
	}
	return paramValue;
}

