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
	// Swipe感度調整
	// -----------------------------------------------------------------
	$.event.special.swipe.horizontalDistanceThreshold = 10;		//この数値以上横スワイプしたときにスワイプイベント（swipe,swipeLeft,swipeRight）を発火します. 	default 30
	$.event.special.swipe.scrollSupressionThreshold = 10;		//この数値以上に横スワイプしたときは縦スクロールさせません. 									default 10
	$.event.special.swipe.durationThreshold = 1000;				//この時間以上タッチしている場合はスワイプイベントを発火しません. 								default 1000
	$.event.special.swipe.verticalDistanceThreshold = 100;		//この数値以上縦スワイプしたときにスワイプイベントを発火します. 								default 75

	// -----------------------------------------------------------------
	// サーバからお知らせファイルを同期型で取得し、メッセージを追加します。
	// -----------------------------------------------------------------
	console.debug("(1)sample_news.xml load start.");
	$.ajax({
		url: './datafiles/sample_news.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlNewsList = data;
			var newsCounter = 0;
			$("news",data).each(function(){
				addNews(this);
				newsCounter ++;
			})
			if (newsCounter > 0) {
				$("#newscount").text("[" + newsCounter + "]");
				$("#newslist ul").listview("refresh");
			}
			console.debug("(1)sample_news.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_news.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(1)sample_news.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// サーバから商談コントロールファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(2)sample_negotiationControlList.xml load start.");
	$.ajax({
		url: './datafiles/sample_negotiationControlList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlNegotiationControlList = data;
			console.debug("(2)sample_negotiationControlList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_negotiationControlList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(2)sample_negotiationControlList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// サーバから部署ファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(3)sample_sectionsList.xml load start.");
	$.ajax({
		url: './datafiles/sample_sectionsList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlSectionsList = data;
			createSectionsSelectionList();
			console.debug("(3)sample_scheduleList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_sectionsList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(3)sample_sectionsList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});
	// -----------------------------------------------------------------
	// サーバから製品ファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(4)sample_productsList.xml load start.");
	$.ajax({
		url: './datafiles/sample_productsList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlProductsList = data;
			createProductsSelectionList();
			console.debug("(4)sample_productsList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_productsList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(4)sample_productsList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// サーバから顧客ファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(5)sample_customersList.xml load start.");
	$.ajax({
		url: './datafiles/sample_customersList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlCustomersList = data;
			//var customerCount = 0;
			//$("Customer", xmlCustomersList).each(function(){
			//	addCustomersSelectionList(this);
			//	customerCount ++;
			//})
			console.debug("(5)sample_customersList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_customersList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(5)sample_customersList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// サーバから担当商談ファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(6)sample_negotiationList.xml load start.");
	$.ajax({
		url: './datafiles/sample_negotiationList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlNegotiationList = data;
			console.debug("(6)sample_negotiationList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_negotiationList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(6)sample_negotiationList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// サーバからスケジュールファイルを同期型で取得します。
	// -----------------------------------------------------------------
	console.debug("(7)sample_scheduleList.xml load start.");
	$.ajax({
		url: './datafiles/sample_scheduleList.xml',
		dataType: 'xml',
		cache: false,
		async: false,
		success : function(data, textStatus){
			xmlScheduleList = data;
			loadedScheduleList = false;
			console.debug("(7)sample_scheduleList.xml load complated.");
		},
	    error: function(xhr, textStatus, errorThrown){
      		// エラー処理
      		alert("sample_scheduleList.xml load error. " + textStatus + ',' + xhr.responseText);
			console.debug("(7)sample_scheduleList.xml load error." + textStatus + ',' + xhr.responseText);
      	}
	});

	// -----------------------------------------------------------------
	// 以下のリストを作成します。
	// □ アラーム商談リスト
	// □ 商談選択リスト
	// -----------------------------------------------------------------
	console.debug("(8)AlermNegotiationList/NegotiationSelectionList create start.");
	if (xmlNegotiationControlList != undefined && xmlNegotiationList != undefined) {
		alermNegotiationListCount = 0;
		selectNegotiationListCount = 0;
		$("business", xmlNegotiationList).each(function(){
			alermNegotiationListCount = addAlermNegotiationList(this, alermNegotiationListCount);
			selectNegotiationListCount = addNegotiationSelectionList(this, selectNegotiationListCount);
		})
		console.debug("(8)AlermNegotiationList/NegotiationSelectionList create complated. selectNegotiationListCount=" + selectNegotiationListCount + ", alermNegotiationListCount=" + alermNegotiationListCount);
	}

	// -----------------------------------------------------------------
	// 初期表示ページに遷移します。
	// -----------------------------------------------------------------
	$("#portalpage").data('logType', 'login');
	$.mobile.changePage('#portalpage', { allowSamePageTransition: true });
});
