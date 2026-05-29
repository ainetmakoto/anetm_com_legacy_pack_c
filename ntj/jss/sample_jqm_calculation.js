/*
* jQuery Mobile Framework 1.0.1
* http://jquerymobile.com
*
* Copyright 2011-2012 (c) jQuery Project
* Dual licensed under the MIT or GPL Version 2 licenses.
* http://jquery.org/license
*
*/

    var plot1 = "";		//グラフ情報を記憶する配列
    var plotNeighbor1;
    var plot2 = "";		//グラフ情報を記憶する配列
    var plotNeighbor2;
    var plot3 = "";		//グラフ情報を記憶する配列
    var plotNeighbor3;
    var jqPlot40;
    var jqPlot41;
    var jqPlot42;
    var jqPlot43;
    var jqPlot44;
    var displayPlots;

    
// -----------------------------------------------------------------
// 集計
// -----------------------------------------------------------------
$(function(){

	// -----------------------------------------------------------------
	// 予実績集計条件ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#calcconditionpage").live("pagebeforeshow", function(event, ui) {
		console.debug("calcconditionpage pagebeforeshow start.");

		console.debug("calcconditionpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計条件ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#calcconditionpage").live("pageshow", function(event, ui) {
		console.debug("calcconditionpage pageshow start.");

		// 子ページの戻りを予め設定しておく。
		$("#negotiationselectpage").data('returnbackPage', 'negotiationbasepage');			// 商談選択
		$("#negotiationsearchpage").data('returnbackPage', 'negotiationbasepage');			// 商談検索
		$("#customersselectpage").data('returnbackPage', 'negotiationbasepage');			// 顧客選択
		$("#customersearchpage").data('returnbackPage', 'negotiationbasepage');				// 顧客検索
		$("#productsselectpage").data('returnbackPage', 'negotiationbasepage');				// 製品選択
		$("#responsiblesectionselectpage").data('returnbackPage', 'negotiationbasepage');	// 担当部署選択
		$("#responsiblepersonselectpage").data('returnbackPage', 'negotiationbasepage');	// 担当者選択

		console.debug("calcconditionpage pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計の集計実行ボタンclickイベントです。
	// -----------------------------------------------------------------
	$('#calcconditionpage_ok').live("click", function(event, ui) {
		console.debug("'#calcconditionpage_ok' click start.");
		// -----------------------------------------------------------------
		// 。
		// -----------------------------------------------------------------
		//var datatype = $("[name='type-calcconditionpage']:checked").val();
		var datatype = $("[name='type-calcconditionpage']:checked");
		var datatypeTitle = $("[for='" + datatype.attr("id") + "']").text();
		$("[name='calcSelectDataType']").each(function(){
			$(this).text(datatypeTitle);
		})

		var salerNmae = $('#ORDER_ID-calcconditionpage').val();
		if (salerNmae == "") {
			salerNmae = $('#ORDER_POST_ID-calcconditionpage').val();
		}
		$("[name='calcSelectSaler']").each(function(){
			$(this).text(salerNmae);
		})

		var startYearNmae = $('select#start_year-calcconditionpage').val();
		startYearNmae = $("[name='start_year-calcconditionpage'][value='" + startYearNmae + "']").text();
		var startharfNmae = $('select#start_harf-calcconditionpage').val();
		startharfNmae = $("[name='start_harf-calcconditionpage'][value='" + startharfNmae + "']").text();

		var endYearNmae = $('select#end_year-calcconditionpage').val();
		endYearNmae = $("[name='end_year-calcconditionpage'][value='" + endYearNmae + "']").text();
		var endharfNmae = $('select#end_harf-calcconditionpage').val();
		endharfNmae = $("[name='end_harf-calcconditionpage'][value='" + endharfNmae + "']").text();
		$("[name='calcSelectSpan']").each(function(){
			$(this).text(startYearNmae + "年" + startharfNmae + "～" + endYearNmae + "年" + endharfNmae);
		})

		console.debug("calcconditionpage_ok' click ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計グラフページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#calcplotpage1").live("pagebeforeshow", function(event, ui) {
		console.debug("calcplotpage pagebeforeshow start.");

		console.debug("calcplotpage pagebeforeshow ended.");
	});
	$("#calcplotpage2").live("pagebeforeshow", function(event, ui) {
		console.debug("calcplotpage pagebeforeshow start.");

		console.debug("calcplotpage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計グラフページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#calcplotpage1").live("pageshow", function(event, ui) {
		console.debug("calcplotpage1 pageshow start.");
		clearJqplot1();
		console.debug("calcplotpage1 pageshow ended.");
	});
	$("#calcplotpage2").live("pageshow", function(event, ui) {
		console.debug("calcplotpage2 pageshow start.");
		clearJqplot2();
		console.debug("calcplotpage2 pageshow ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計グラフページの表示形式変更ボタンイベントです。
	// -----------------------------------------------------------------
	$("[diplayplottype]").live("click", function(event, ui) {
		console.debug("diplayplottype click start.");
		var diplayplottype = ["jqPlot40-calcplotpage2", "jqPlot41-calcplotpage2", "jqPlot42-calcplotpage2", "jqPlot43-calcplotpage2", "jqPlot44-calcplotpage2"];
		var targetDiplayPlotType = $(this).attr('diplayplottype');
		
		for (i = 0; i < diplayplottype.length; i++) {
			if (diplayplottype[i].indexOf(targetDiplayPlotType) >= 0) {
				$('#' + diplayplottype[i]).css('display', 'inline');
				console.debug(diplayplottype[i] + " display:inline.");
			} else {
				$('#' + diplayplottype[i]).css('display', 'none');
				console.debug(diplayplottype[i] + " display:none.");
			}
		}
		displayPlots[targetDiplayPlotType].replot();
//		$(this).attr('class', 'ui-btn-active');

		// --------------------------------------------------------------------------
		// @TODO CSSを追加してみた。
		if (targetDiplayPlotType == 'jqPlot40') {
			var jqPlotCanvas = $("#jqPlot40");
			$('.jqplot-yaxis-tick:contains("2012/1Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
			$('.jqplot-yaxis-tick:contains("2012/2Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
			$('.jqplot-yaxis-tick:contains("2012/3Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
			$('.jqplot-yaxis-tick:contains("2012/4Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
			$('.jqplot-yaxis-tick:contains("2012/上")', jqPlotCanvas).css('border', 'solid 2px #0000ef');
			$('.jqplot-yaxis-tick:contains("2012/下")', jqPlotCanvas).css('border', 'solid 2px #0000ef');
			$('.jqplot-yaxis-tick:contains("2012/計")', jqPlotCanvas).css('border', 'solid 2px #FF00FF');

			$('.jqplot-yaxis-tick:contains("2012/1Q")', jqPlotCanvas).css('color', '#00eee0');
			$('.jqplot-yaxis-tick:contains("2012/2Q")', jqPlotCanvas).css('color', '#00eee0');
			$('.jqplot-yaxis-tick:contains("2012/3Q")', jqPlotCanvas).css('color', '#00eee0');
			$('.jqplot-yaxis-tick:contains("2012/4Q")', jqPlotCanvas).css('color', '#00eee0');
			$('.jqplot-yaxis-tick:contains("2012/上")', jqPlotCanvas).css('color', '#0000ef');
			$('.jqplot-yaxis-tick:contains("2012/下")', jqPlotCanvas).css('color', '#0000ef');
			$('.jqplot-yaxis-tick:contains("2012/計")', jqPlotCanvas).css('color', '#FF00FF');
		}

		console.debug("diplayplottype click ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計表ページのpagebeforeshowイベントです。
	// -----------------------------------------------------------------
	$("#calctablepage").live("pagebeforeshow", function(event, ui) {
		console.debug("calctablepage pagebeforeshow start.");

		console.debug("calctablepage pagebeforeshow ended.");
	});

	// -----------------------------------------------------------------
	// 予実績集計表ページのpageshowイベントです。
	// -----------------------------------------------------------------
	$("#calctablepage").live("pageshow", function(event, ui) {
		console.debug("calctablepage pageshow start.");
		//横方向trに縞模様（odd,even）を付ける

		console.debug("calctablepage pageshow ended.");
	});

});

// -----------------------------------------------------------------
// jqplotグラフを生成します。
// 凡例を横向きにするには、「jqplot.enhancedLegendRenderer.min.js」が必要だが...
// http://alphasis.info/2012/02/jquery-plugin-jqplot-vertical_bar_charts-legend-insidegrid-n/
// -----------------------------------------------------------------
function clearJqplot1(){
	console.debug("clearJqplot1 start.");

	yTicks1 = [ '2012/計','', '2012/下', '2012/4Q', '2013/01', '2012/12', '2012/11', '2012/3Q', '2012/10', '2012/09', '2012/08',
				          '', '2012/上', '2012/2Q', '2012/07', '2012/06', '2012/05', '2012/1Q', '2012/04', '2012/03', '2012/02'
				 ];
    var datas1 = [
			 //     年度計                  下期計      4Q計        01月        12月        11月        3Q計        10月        09月        08月
        	 //                             上期計      2Q計        07月        06月        05月        1Q計        04月        03月        02月    
    			[ [ 70,  1 ], [  0,  2 ], [ 70,  3 ], [ 70,  4 ], [ 60,  5 ], [ 50,  6 ], [ 40,  7 ], [ 70,  8 ], [ 30,  9 ], [ 20, 10 ], [ 10, 11 ]		// A Rank
    			            , [  0, 12 ], [ 70, 13 ], [ 70, 14 ], [ 60, 15 ], [ 50, 16 ], [ 40, 17 ], [ 70, 18 ], [ 30, 19 ], [ 20, 20 ], [ 10, 21 ] ],		// A Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  5,  8 ], [  0,  9 ], [  1, 10 ], [  1, 11 ]		// B Rank
    			            , [  0, 12 ], [  5, 13 ], [  5, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  5, 18 ], [  0, 19 ], [  1, 20 ], [  1, 21 ] ],		// B Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  5,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  2, 10 ], [  2, 11 ]		// C Rank
    			            , [  0, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ], [  5, 17 ], [  5, 18 ], [  5, 19 ], [  2, 20 ], [  2, 21 ] ],		// C Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  0,  8 ], [  0,  9 ], [  2, 10 ], [  2, 11 ]		// D Rank
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  0, 18 ], [  0, 19 ], [  2, 20 ], [  2, 21 ] ],		// D Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  0,  8 ], [  0,  9 ], [  2, 10 ], [  2, 11 ]		// E Rank
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  0, 18 ], [  0, 19 ], [  2, 20 ], [  2, 21 ] ],		// E Rank
    			[ [ 10,  1 ], [  0,  2 ], [ 10,  3 ], [ 10,  4 ], [ 15,  5 ], [ 15,  6 ], [ 15,  7 ], [ 10,  8 ], [ 15,  9 ], [  3, 10 ], [  3, 11 ]		// F Rank
    			            , [  0, 12 ], [ 10, 13 ], [ 10, 14 ], [ 15, 15 ], [ 15, 16 ], [ 15, 17 ], [ 10, 18 ], [ 15, 19 ], [  3, 20 ], [  3, 21 ] ],		// F Rank
    			[ [ 20,  1 ], [  0,  2 ], [ 20,  3 ], [ 20,  4 ], [ 10,  5 ], [ 10,  6 ], [ 10,  7 ], [ 20,  8 ], [ 10,  9 ], [ 20, 10 ], [ 10, 11 ]		// Z Rank
    			            , [  0, 12 ], [ 20, 13 ], [ 20, 14 ], [ 10, 15 ], [ 10, 16 ], [ 10, 17 ], [ 20, 18 ], [ 10, 19 ], [ 20, 20 ], [ 10, 21 ] ],		// Z Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [ 20,  5 ], [ 30,  6 ], [ 40,  7 ], [ 00,  8 ], [ 40,  9 ], [ 50, 10 ], [ 70, 11 ] 		// 残
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [ 20, 15 ], [ 30, 16 ], [ 40, 17 ], [ 00, 18 ], [ 40, 19 ], [ 50, 20 ], [ 70, 21 ] ]		// 残
		        ];

	yTicks2 = [ '2012/計','', '2012/下', '2012/上', '', '2012/4Q', '2012/3Q', '2012/2Q', '2012/1Q', '',
	                          '2013/01', '2012/12', '2012/11', '2012/10', '2012/09', '2012/08',
				              '2012/07', '2012/06', '2012/05', '2012/04', '2012/03', '2012/02'
				 ];
    var datas2 = [
			 //     年度計                  下期計      上期計                  4Q計        3Q計        2Q計        1Q計
			 //						        01月        12月        11月        10月        09月        08月
        	 //                             07月        06月        05月        04月        03月        02月    
    			[ [ 70,  1 ], [  0,  2 ], [ 70,  3 ], [ 50,  4 ], [  0,  5 ], [ 70,  6 ], [ 60,  7 ], [ 50,  8 ], [ 40,  9 ], [  0, 10 ]		// A Rank
    			            			, [ 70, 11 ], [ 65, 12 ], [ 65, 13 ], [ 60, 14 ], [ 55, 15 ], [ 55, 16 ] 								// A Rank
    			            			, [ 50, 17 ], [ 45, 18 ], [ 45, 19 ], [ 40, 20 ], [ 30, 21 ], [ 20, 22 ] 						],		// A Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// B Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// B Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// B Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// C Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// C Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// C Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// D Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// D Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// D Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// E Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// E Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// E Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// F Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// F Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// F Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  0, 10 ]		// Z Rank
    			            			, [  5, 11 ], [  5, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ] 								// Z Rank
    			            			, [  5, 17 ], [  5, 18 ], [  5, 19 ], [  5, 20 ], [  5, 21 ], [  5, 22 ] 						],		// Z Rank
    			[ [  0,  1 ], [  0,  2 ], [ 70,  3 ], [ 70,  4 ], [  0,  5 ], [ 70,  6 ], [ 60,  7 ], [ 50,  8 ], [ 40,  9 ], [  0, 10 ]		// 残 Rank
    			            			, [ 70, 11 ], [ 60, 12 ], [ 50, 13 ], [ 40, 14 ], [ 70, 15 ], [ 30, 16 ] 								// 残 Rank
    			            			, [ 70, 17 ], [ 60, 18 ], [ 50, 19 ], [ 40, 20 ], [ 70, 21 ], [ 30, 22 ] 						]		// 残 Rank
		        ];
	yTicks3 = [ '2012/計','', '2012/下', '2012/上', '', '2012/4Q', '2012/3Q', '2012/2Q', '2012/1Q'];
    var datas3 = [
			 //     年度計                  下期計      上期計                  4Q計        3Q計        2Q計        1Q計
    			[ [ 70,  1 ], [  0,  2 ], [ 70,  3 ], [ 50,  4 ], [  0,  5 ], [ 70,  6 ], [ 60,  7 ], [ 50,  8 ], [ 40,  9 ] ],		// A Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// B Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// C Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// D Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// E Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// F Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ] ],		// Z Rank
    			[ [  0,  1 ], [  0,  2 ], [ 70,  3 ], [ 70,  4 ], [  0,  5 ], [ 70,  6 ], [ 60,  7 ], [ 50,  8 ], [ 40,  9 ] ]		// 残 Rank
		        ];


	// ------------------------------------------------------
	// 上期/下期/年度でBreak.
	// ------------------------------------------------------
	plot1 = jQuery.jqplot(
        'jqPlot-sample1',
        datas1,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: '2012年度',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						//,label:'2012年度上期'   
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks1
					//	ticks: [ '2012/02', '2012/03', '2012/04', '2012/1Q', '2012/05', '2012/06', '2012/07', '2012/2Q', '2012/上' ]
					//	,tickOptions: {
					//		mark: 'outside',
					//		showMark: true,
					//		showGridline: true,
					//		markSize: 4,
					//		show: true,
					//		showLabel: true,
					//		}
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 8 }
            }
        }
    );

	/**
	* マウスイベント追加         
	* pushの引数は["イベントオプション","実行する関数"]の形式の配列にする。         
	* イベントのオプションは下記のものがある。         
	*     jqplotMouseMove    マウスがグラフ上に乗ったときに発生するイベント         
	*     jqplotMouseDown    マウスを押したときに発生するイベント         
	*     jqplotMouseUp    押したマウスを放したときに発生するイベント         
	*     jqplotClick        クリックしたときに発生するイベント         
	*     jqplotRightClick    右クリックイベント         
	* ほかもあるかも知れない・・・         
	*/
	plot1.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent1]);         

	//グラフを再描画してイベントを反映（これをやらないと動きません。）
	plot1.replot();

/* *************************
	// ------------------------------------------------------
	// 月→期→半期→年度の順で表示.
	// ------------------------------------------------------
	plot2 = jQuery.jqplot(
        'jqPlot-sample2',
        datas2,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            title: {
                text: '2012年度',
                show: true,
                fontFamily: 'HGP行書体, Serif',
                fontSize: '20px',
                textAlign: 'center',
                textColor: '#ff0000',
            },
            axes: {
				xaxis:{   
						min:0
						,max:100
						//,label:'2012年度下期'   
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks2
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 8 }
            }
        }
    );

	plot2.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent2]);         
	plot2.replot();

	// ------------------------------------------------------
	// 期→半期→年度の順で表示.（月なし）
	// ------------------------------------------------------
	plot3 = jQuery.jqplot(
        'jqPlot-sample3',
        datas3,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            title: {
                text: '2012年度',
                show: true,
                fontFamily: 'HGP行書体, Serif',
                fontSize: '20px',
                textAlign: 'center',
                textColor: '#ff0000',
            },
            axes: {
				xaxis:{   
						min:0
						,max:100
						//,label:'2012年度'   
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks3
						}
            },
            series: [
//                { label: 'A ' },
//                { label: 'B ' },
//                { label: 'C ' },
//                { label: 'D ' },
//                { label: 'E ' },
//                { label: 'F ' },
//                { label: 'Z ' },
//                { label: '残' }
                { label: 'A ' , color: 'blue'},
                { label: 'B ' , color: 'dodgerblue'},
                { label: 'C ' , color: 'green'},
                { label: 'D ' , color: 'lime'},
                { label: 'E ' , color: 'gray'},
                { label: 'F ' , color: 'yellow'},
                { label: 'Z ' , color: 'orangered'},
                { label: '残' , color: 'red'}
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	plot3.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent3]);         
	plot3.replot();
**************************** */

	// --------------------------------------------------------------------------
	// @TODO CSSを追加してみた。
	var jqPlotCanvas = $("#jqPlot40");
	$('.jqplot-yaxis-tick:contains("2012/1Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/2Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/3Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/4Q")', jqPlotCanvas).css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/上")', jqPlotCanvas).css('border', 'solid 2px #0000ef');
	$('.jqplot-yaxis-tick:contains("2012/下")', jqPlotCanvas).css('border', 'solid 2px #0000ef');
	$('.jqplot-yaxis-tick:contains("2012/計")', jqPlotCanvas).css('border', 'solid 2px #FF00FF');

	$('.jqplot-yaxis-tick:contains("2012/1Q")', jqPlotCanvas).css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/2Q")', jqPlotCanvas).css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/3Q")', jqPlotCanvas).css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/4Q")', jqPlotCanvas).css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/上")', jqPlotCanvas).css('color', '#0000ef');
	$('.jqplot-yaxis-tick:contains("2012/下")', jqPlotCanvas).css('color', '#0000ef');
	$('.jqplot-yaxis-tick:contains("2012/計")', jqPlotCanvas).css('color', '#FF00FF');

	console.debug("clearJqplot1 ended.");
	return;
} 

// -----------------------------------------------------------------
// jqplotグラフを生成します。
// 凡例を横向きにするには、「jqplot.enhancedLegendRenderer.min.js」が必要だが...
// http://alphasis.info/2012/02/jquery-plugin-jqplot-vertical_bar_charts-legend-insidegrid-n/
// -----------------------------------------------------------------
function clearJqplot2(){
	console.debug("clearJqplot2 start.");
	displayPlots = new Array();

	// ------------------------------------------------------
	// すべて表示
	// ------------------------------------------------------
	yTicks40 = [ '2012/計','', '2012/下', '2012/4Q', '2013/01', '2012/12', '2012/11', '2012/3Q', '2012/10', '2012/09', '2012/08',
			 	           '', '2012/上', '2012/2Q', '2012/07', '2012/06', '2012/05', '2012/1Q', '2012/04', '2012/03', '2012/02'
				 ];
    var datas40 = [
			 //     年度計                  下期計      4Q計        01月        12月        11月        3Q計        10月        09月        08月
        	 //                             上期計      2Q計        07月        06月        05月        1Q計        04月        03月        02月    
    			[ [ 70,  1 ], [  0,  2 ], [ 70,  3 ], [ 70,  4 ], [ 60,  5 ], [ 50,  6 ], [ 40,  7 ], [ 70,  8 ], [ 30,  9 ], [ 20, 10 ], [ 10, 11 ]		// A Rank
    			            , [  0, 12 ], [ 70, 13 ], [ 70, 14 ], [ 60, 15 ], [ 50, 16 ], [ 40, 17 ], [ 70, 18 ], [ 30, 19 ], [ 20, 20 ], [ 10, 21 ] ],		// A Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  5,  8 ], [  0,  9 ], [  1, 10 ], [  1, 11 ]		// B Rank
    			            , [  0, 12 ], [  5, 13 ], [  5, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  5, 18 ], [  0, 19 ], [  1, 20 ], [  1, 21 ] ],		// B Rank
    			[ [  5,  1 ], [  0,  2 ], [  5,  3 ], [  5,  4 ], [  5,  5 ], [  5,  6 ], [  5,  7 ], [  5,  8 ], [  5,  9 ], [  2, 10 ], [  2, 11 ]		// C Rank
    			            , [  0, 12 ], [  5, 13 ], [  5, 14 ], [  5, 15 ], [  5, 16 ], [  5, 17 ], [  5, 18 ], [  5, 19 ], [  2, 20 ], [  2, 21 ] ],		// C Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  0,  8 ], [  0,  9 ], [  2, 10 ], [  2, 11 ]		// D Rank
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  0, 18 ], [  0, 19 ], [  2, 20 ], [  2, 21 ] ],		// D Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [  0,  5 ], [  0,  6 ], [  0,  7 ], [  0,  8 ], [  0,  9 ], [  2, 10 ], [  2, 11 ]		// E Rank
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [  0, 15 ], [  0, 16 ], [  0, 17 ], [  0, 18 ], [  0, 19 ], [  2, 20 ], [  2, 21 ] ],		// E Rank
    			[ [ 10,  1 ], [  0,  2 ], [ 10,  3 ], [ 10,  4 ], [ 15,  5 ], [ 15,  6 ], [ 15,  7 ], [ 10,  8 ], [ 15,  9 ], [  3, 10 ], [  3, 11 ]		// F Rank
    			            , [  0, 12 ], [ 10, 13 ], [ 10, 14 ], [ 15, 15 ], [ 15, 16 ], [ 15, 17 ], [ 10, 18 ], [ 15, 19 ], [  3, 20 ], [  3, 21 ] ],		// F Rank
    			[ [ 20,  1 ], [  0,  2 ], [ 20,  3 ], [ 20,  4 ], [ 10,  5 ], [ 10,  6 ], [ 10,  7 ], [ 20,  8 ], [ 10,  9 ], [ 20, 10 ], [ 10, 11 ]		// Z Rank
    			            , [  0, 12 ], [ 20, 13 ], [ 20, 14 ], [ 10, 15 ], [ 10, 16 ], [ 10, 17 ], [ 20, 18 ], [ 10, 19 ], [ 20, 20 ], [ 10, 21 ] ],		// Z Rank
    			[ [  0,  1 ], [  0,  2 ], [  0,  3 ], [  0,  4 ], [ 20,  5 ], [ 30,  6 ], [ 40,  7 ], [ 00,  8 ], [ 40,  9 ], [ 50, 10 ], [ 70, 11 ] 		// 残
    			            , [  0, 12 ], [  0, 13 ], [  0, 14 ], [ 20, 15 ], [ 30, 16 ], [ 40, 17 ], [ 00, 18 ], [ 40, 19 ], [ 50, 20 ], [ 70, 21 ] ]		// 残
		        ];
	jqPlot40 = jQuery.jqplot(
        'jqPlot40',
        datas40,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: 'すべて',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks40
						}
            },
            series: [
//                { label: 'A ' },
//                { label: 'B ' },
//                { label: 'C ' },
//                { label: 'D ' },
//                { label: 'E ' },
//                { label: 'F ' },
//                { label: 'Z ' },
//                { label: '残' }
                { label: 'A ' , color: 'blue'},
                { label: 'B ' , color: 'dodgerblue'},
                { label: 'C ' , color: 'green'},
                { label: 'D ' , color: 'lime'},
                { label: 'E ' , color: 'gray'},
                { label: 'F ' , color: 'yellow'},
                { label: 'Z ' , color: 'orangered'},
                { label: '残' , color: 'red'}
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	jqPlot40.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent40]);         
	jqPlot40.replot();
	displayPlots["jqPlot40"] = jqPlot40;

	// --------------------------------------------------------------------------
	// @TODO CSSを追加してみた。
	$('.jqplot-yaxis-tick:contains("2012/1Q")').css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/2Q")').css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/3Q")').css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/4Q")').css('border', 'solid 2px #00eee0');
	$('.jqplot-yaxis-tick:contains("2012/上")').css('border', 'solid 2px #0000ef');
	$('.jqplot-yaxis-tick:contains("2012/下")').css('border', 'solid 2px #0000ef');
	$('.jqplot-yaxis-tick:contains("2012/計")').css('border', 'solid 2px #FF00FF');

	$('.jqplot-yaxis-tick:contains("2012/1Q")').css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/2Q")').css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/3Q")').css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/4Q")').css('color', '#00eee0');
	$('.jqplot-yaxis-tick:contains("2012/上")').css('color', '#0000ef');
	$('.jqplot-yaxis-tick:contains("2012/下")').css('color', '#0000ef');
	$('.jqplot-yaxis-tick:contains("2012/計")').css('color', '#FF00FF');

	// ------------------------------------------------------
	// 月度表示
	// ------------------------------------------------------
	yTicks41 = [ '2013/01', '2012/12', '2012/11', '2012/10', '2012/09', '2012/08', '2012/07', '2012/06', '2012/05', '2012/04', '2012/03', '2012/02' ];
    var datas41 = [
	       	 //     01月       12月       11月       10月       09月       08月       07月        06月        05月        04月        03月        02月
    			[ [ 70, 1 ], [ 60, 2 ], [ 50, 3 ], [ 40, 4 ], [ 30, 5 ], [ 20, 6 ], [ 10,  7 ], [ 10,  8 ], [ 10,  9 ], [ 10, 10 ], [ 10, 11 ], [ 10, 12 ] ],		// A Rank
    			[ [  5, 1 ], [  5, 2 ], [  0, 3 ], [  0, 4 ], [  0, 5 ], [  5, 6 ], [  0,  7 ], [  1,  8 ], [  1,  9 ], [  1, 10 ], [  1, 11 ], [  1, 12 ] ],		// B Rank
    			[ [  5, 1 ], [  5, 2 ], [  5, 3 ], [  5, 4 ], [  5, 5 ], [  5, 6 ], [  5,  7 ], [  2,  8 ], [  2,  9 ], [  2, 10 ], [  2, 11 ], [  2, 12 ] ],		// C Rank
    			[ [  0, 1 ], [  0, 2 ], [  0, 3 ], [  0, 4 ], [  0, 5 ], [  0, 6 ], [  0,  7 ], [  2,  8 ], [  2,  9 ], [  2, 10 ], [  2, 11 ], [  2, 12 ] ],		// D Rank
    			[ [  0, 1 ], [  0, 2 ], [  0, 3 ], [  0, 4 ], [  0, 5 ], [  0, 6 ], [  0,  7 ], [  2,  8 ], [  2,  9 ], [  2, 10 ], [  2, 11 ], [  2, 12 ] ],		// E Rank
    			[ [ 10, 1 ], [ 10, 2 ], [ 15, 3 ], [ 15, 4 ], [ 15, 5 ], [ 10, 6 ], [ 15,  7 ], [  3,  8 ], [  3,  9 ], [  3, 10 ], [  3, 11 ], [  3, 12 ] ],		// F Rank
    			[ [ 20, 1 ], [ 20, 2 ], [ 10, 3 ], [ 10, 4 ], [ 10, 5 ], [ 20, 6 ], [ 10,  7 ], [ 20,  8 ], [ 10,  9 ], [ 10, 10 ], [ 10, 11 ], [ 10, 12 ] ],		// Z Rank
    			[ [ 00, 1 ], [ 00, 2 ], [ 20, 3 ], [ 30, 4 ], [ 40, 5 ], [ 40, 6 ], [ 40,  7 ], [ 50,  8 ], [ 70,  9 ], [ 70, 10 ], [ 70, 11 ], [ 70, 12 ] ]		// 残
		        ];
	jqPlot41 = jQuery.jqplot(
        'jqPlot41',
        datas41,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: '月単位',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks41
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	jqPlot41.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent41]);         
	jqPlot41.replot();
	displayPlots["jqPlot41"] = jqPlot41;

	// ------------------------------------------------------
	// 四半期表示
	// ------------------------------------------------------
	yTicks42 = [ '2012/4Q', '2012/3Q', '2012/2Q', '2012/1Q' ];
    var datas42 = [
			 //     4Q計        3Q計        2Q計        1Q計
    			[ [ 70,  1 ], [ 60,  2 ], [ 50,  3 ], [ 40,  4 ] ],		// A Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// B Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// C Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// D Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// E Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// F Rank
    			[ [  5,  1 ], [  5,  2 ], [  5,  3 ], [  5,  4 ] ],		// Z Rank
    			[ [  0,  1 ], [ 10,  2 ], [ 20,  3 ], [ 30,  4 ] ]		// 残 Rank
		        ];
	jqPlot42 = jQuery.jqplot(
        'jqPlot42',
        datas42,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: '四半期単位',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks42
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	jqPlot42.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent42]);         
	jqPlot42.replot();
	displayPlots["jqPlot42"] = jqPlot42;

	// ------------------------------------------------------
	// 半期表示
	// ------------------------------------------------------
	yTicks43 = [ '2012/下', '2012/上' ];
    var datas43 = [
			 //     下期計      上期計  
    			[ [ 70,  1 ], [ 50,  2 ] ],		// A Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// B Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// C Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// D Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// E Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// F Rank
    			[ [  5,  1 ], [  5,  2 ] ],		// Z Rank
    			[ [  0,  1 ], [ 20,  2 ] ]		// 残 Rank
		        ];
	jqPlot43 = jQuery.jqplot(
        'jqPlot43',
        datas43,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: '半期単位',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks43
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	jqPlot43.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent43]);         
	jqPlot43.replot();
	displayPlots["jqPlot43"] = jqPlot43;

	// ------------------------------------------------------
	// 年度表示
	// ------------------------------------------------------
	yTicks44 = [ '2012/計' ];
    var datas44 = [
			 //     年度計  
    			[ [ 70,  1 ] ],		// A Rank
    			[ [  5,  1 ] ],		// B Rank
    			[ [  5,  1 ] ],		// C Rank
    			[ [  5,  1 ] ],		// D Rank
    			[ [  5,  1 ] ],		// E Rank
    			[ [  5,  1 ] ],		// F Rank
    			[ [  5,  1 ] ],		// Z Rank
    			[ [  0,  1 ] ]		// 残 Rank
		        ];

	jqPlot44 = jQuery.jqplot(
        'jqPlot44',
        datas44,
        {
			stackSeries: true,
			seriesDefaults: {
                renderer: jQuery.jqplot.BarRenderer,
                rendererOptions: {
                	barDirection: 'horizontal',
                    barPadding: 8,
                    barMargin: 10,
                    barWidth: 20,
                    shadowOffset: 2,
                    shadowDepth: 5,
                    shadowAlpha: 0.08,
                    groups: 1,
                }
            },
            //title: {
            //    text: '年度',
            //    show: true,
            //    fontFamily: 'HGP行書体, Serif',
            //    fontSize: '20px',
            //    textAlign: 'center',
            //    textColor: '#ff0000',
            //},
            axes: {
				xaxis:{   
						min:0
						,max:100
						//,label:'2012年度'   
						},
				yaxis: {renderer: jQuery.jqplot.CategoryAxisRenderer,
						ticks: yTicks44
						}
            },
            series: [
                { label: 'A ' },
                { label: 'B ' },
                { label: 'C ' },
                { label: 'D ' },
                { label: 'E ' },
                { label: 'F ' },
                { label: 'Z ' },
                { label: '残' }
            ],
            legend: {
            	show: true,
				placement: 'outsideGrid',
				location: 'ne',
				renderer: jQuery.jqplot.EnhancedLegendRenderer,
				rendererOptions: { numberColumns: 0 }
            }
        }
    );

	jqPlot44.eventListenerHooks.hooks.push(["jqplotClick",jqplotClickEvent44]);         
	jqPlot44.replot();
	displayPlots["jqPlot44"] = jqPlot44;

	// --------------------------------------------------------------------------
	console.debug("clearJqplot2 ended.");
	return;
} 

//イベントで呼び出す関数
function jqplotClickEvent1(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent1 ended. y=" + yTicks1[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);
		plotNeighbor1 =  neighbor;

		$('#selectspan-calctablepage').text(yTicks1[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}

//イベントで呼び出す関数
function jqplotClickEvent2(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent2 ended. y=" + yTicks2[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);
		plotNeighbor2 =  neighbor;

		$('#selectspan-calctablepage').text(yTicks2[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}

//イベントで呼び出す関数
function jqplotClickEvent3(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent3 ended. y=" + yTicks3[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);
		plotNeighbor3 =  neighbor;

		$('#selectspan-calctablepage').text(yTicks3[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}

//イベントで呼び出す関数
function jqplotClickEvent40(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent41 ended. y=" + yTicks40[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);

		$('#selectspan-calctablepage').text(yTicks40[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}
function jqplotClickEvent41(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent41 ended. y=" + yTicks41[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);

		$('#selectspan-calctablepage').text(yTicks41[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}
function jqplotClickEvent42(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent42 ended. y=" + yTicks42[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);

		$('#selectspan-calctablepage').text(yTicks42[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}
function jqplotClickEvent43(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent43 ended. y=" + yTicks43[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);

		$('#selectspan-calctablepage').text(yTicks43[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}
function jqplotClickEvent44(ev, gridpos, datapos, neighbor, plot) {
	if(neighbor) {
		// クリックした座標がデータ点だった場合に処理を実行
		var rankValue = neighbor.data[0];        //データの値
		var yIndex = neighbor.data[1];        	 //データのラベル番号(１から)
		var rankIndex = neighbor.seriesIndex;    //seriesのインデックス

		console.debug("jqplotClickEvent44 ended. y=" + yTicks44[yIndex - 1] + ", rankValue=" + rankValue + ", rankIndex=" + rankIndex);

		$('#selectspan-calctablepage').text(yTicks44[yIndex - 1]);
		$.mobile.changePage('#calctablepage', {transition:'flip'});
	}
}
