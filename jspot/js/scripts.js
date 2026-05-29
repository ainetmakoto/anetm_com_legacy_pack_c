

$(document).ready(function() {
    
    //----- データテーブル設定(NK)
    $('#dataTables-information').dataTable( {
        "ordering": false,
		"scrollY":        "200px",
        "scrollCollapse": true,
        "paging":         false,
		"info":           false,
		"searching":      false
    } );
	
    $('#dataTables-donor-list').dataTable( {
        "ordering": true,
		//"scrollY":        "200px",
        //"scrollCollapse": true,
        "paging":         true,
		//"info":           true,
		"searching":      true
    } );
	
	//カテゴリーのソートアップ
	$(document).on('click',"a[action = 'open_item']",function(){
		
		
		
		var item_id = $(this).attr('item_id');

		$.ajax({
			url: 'estimate_ajax_get_item.php',
			type: 'POST',
			data: {
				act:'open_item',
				item_id: item_id
			},
			dataType: 'html',
			success: function( data ) {
				if( data.length > 0){
					
					//alert('Succeed!');
					
					$('.modal').html( data );
					
					//BootstrapDialog.show({
					$('.modal').modal({
					  show: true
					})
					
					
					//});
					
				}
			}
		});

	});

	//----- datetimepicker
	$('.datepicker').datetimepicker_ja({
		format : 'yyyy/MM/dd',
		pickDate : true,
		pickTime : false
	});
	
	$('.timepicker').datetimepicker_ja({
		format : 'hh:mm',
		pickDate : false,
		pickTime : true,
		minutesRange : 10,
		minutesX : 3
	});
	
	$('.datetimepicker').datetimepicker_ja({
		format : 'yyyy/MM/dd hh:mm',
		pickDate : true,
		pickTime : true,
		minutesRange : 10,
		minutesX : 3
	});


   $('#dataTables-example').dataTable({
      "oLanguage" : {
         "sProcessing":   "処理中...",
         "sLengthMenu":   "_MENU_ 件表示",
         "sZeroRecords":  "データはありません。",
         "sInfo":         "_START_件～_END_件を表示（全_TOTAL_ 件中）",
         "sInfoEmpty":    " 0 件中 0 から 0 まで表示",
         "sInfoFiltered": "（全 _MAX_ 件より抽出）",
         "sInfoPostFix":  "",
         "sSearch":       "検索フィルター:",
         "sUrl":          "",
         "oPaginate": {
             "sFirst":    "先頭",
             "sPrevious": "前ページ",
             "sNext":     "次ページ",
             "sLast":     "最終"
         }
      }
   });
   
    //カテゴリーのソートアップ
    $(document).on('click','#btn_custadr_custgpsadr',function(){
       
        var gpsadr;
        gpsadr = $('#Custzip').val() + ' ' + $('#Custadr1').val() + $('#Custadr2').val() + $('#Custadr3').val();
        $('#Custgpsadr').val(gpsadr);
        $('#Custgpsadr').focus();
        //getlatlonadr();
        
    });
    

    
});



