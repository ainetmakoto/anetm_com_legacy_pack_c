/*
 * jQuery Form Tips 1.2.5
 * By Manuel Boy (http://www.manuelboy.de)
 * Copyright (c) 2011 Manuel Boy
 * Licensed under the MIT License: http://www.opensource.org/licenses/mit-license.php
*/
(function($){
	
	$.fn.formtips = function(options) {
	
		// handle options
		var settings = jQuery.extend({
			tippedClass: "tipped"
		}, options);
	
		return this.each(function() {
			
			// prepare input elements an textareas
			var e = $(this);
			
			// do not apply form tips to inputs of type file, radio or checkbox
			var type = $(e).attr('type');
			if(type != 'file' && type != 'checkbox' && type != 'radio') {
		
				// handle focus event
				$(e).bind('focus', function() {
					var lv = $(this).attr('title');
					if($(this).val() == lv) {
						$(this).val('').removeClass(settings.tippedClass);
						$(this).css("color","#000");
					}
					return true;
				});
		
				// handle blur event
				$(e).bind('blur', function() {
					var lv = $(this).attr('title');
					if($(this).val() == '') {
						$(this).val(lv).addClass(settings.tippedClass);
						$(this).val(lv).css("color","#969696");
					}
					return true;
				});
		
				// handle initial text
				var lv = $(e).attr('title');
				if($(e).val() == '' || $(e).val() == $(this).attr('title')) {
					$(e).val(lv).addClass(settings.tippedClass);
					$(e).val(lv).css("color","#969696");
				} else {
					$(e).removeClass(settings.tippedClass);
					$(e).css("color","#000");
				}
			
				// handle removal of default value
				$(e).parentsUntil('form').parent().submit(function() {
					var lv = $(e).attr('title');
					if($(e).val() == lv) {
						$(e).val('').removeClass(settings.tippedClass);
						$(e).css("color","#000");
					}
				});
			
			}
		
		});
	};

})(jQuery);