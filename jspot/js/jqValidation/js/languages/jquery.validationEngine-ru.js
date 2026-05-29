(function($){
    $.fn.validationEngineLanguage = function(){
	};
    $.validationEngineLanguage = {
        newLang: function(){
            $.validationEngineLanguage.allRules = {
                "required": { // Add your regex rules here, you can take telephone as an example
                    "regex": "none",
                    "alertText": "* ÑNÑuÑÄÑqÑáÑÄÑtÑyÑ}ÑÄ ÑxÑpÑÅÑÄÑ|Ñ~ÑyÑÑÑé",
                    "alertTextCheckboxMultiple": "* ÑBÑç ÑtÑÄÑ|ÑwÑ~Ñç ÑrÑçÑqÑÇÑpÑÑÑé ÑrÑpÑÇÑyÑpÑ~ÑÑ",
                    "alertTextCheckboxe": "* ÑNÑuÑÄÑqÑáÑÄÑtÑyÑ}ÑÄ ÑÄÑÑÑ}ÑuÑÑÑyÑÑÑé"
                },
                "minSize": {
                    "regex": "none",
                    "alertText": "* ÑMÑyÑ~ÑyÑ}ÑÖÑ} ",
                    "alertText2": " ÑÉÑyÑ}ÑrÑÄÑ|Ñp(ÑÄÑr)"
                },
                "maxSize": {
                    "regex": "none",
                    "alertText": "* ÑMÑpÑ{ÑÉÑyÑ}ÑÖÑ} ",
                    "alertText2": " ÑÉÑyÑ}ÑrÑÄÑ|Ñp(ÑÄÑr)"
                },
				"groupRequired": {
                    "regex": "none",
                    "alertText": "* You must fill one of the following fields"
                },
                "min": {
                    "regex": "none",
                    "alertText": "* ÑMÑyÑ~ÑyÑ}ÑpÑ|ÑéÑ~ÑÄÑu ÑxÑ~ÑpÑâÑuÑ~ÑyÑu "
                },
                "max": {
                    "regex": "none",
                    "alertText": "* ÑMÑpÑ{ÑÉÑyÑ}ÑpÑ|ÑéÑ~ÑÄÑu ÑxÑ~ÑpÑâÑuÑ~ÑyÑu "
                },
                "past": {
                    "regex": "none",
                    "alertText": "* ÑDÑpÑÑÑp ÑtÑÄ "
                },
                "future": {
                    "regex": "none",
                    "alertText": "* ÑDÑpÑÑÑp ÑÄÑÑ "
                },	
                "maxCheckbox": {
                    "regex": "none",
                    "alertText": "* ÑNÑuÑ|ÑéÑxÑë ÑrÑçÑqÑÇÑpÑÑÑé ÑÉÑÑÑÄÑ|ÑéÑ{ÑÄ ÑrÑpÑÇÑyÑpÑ~ÑÑÑÄÑr"
                },
                "minCheckbox": {
                    "regex": "none",
                    "alertText": "* ÑPÑÄÑwÑpÑ|ÑÖÑzÑÉÑÑÑp, ÑrÑçÑqÑuÑÇÑyÑÑÑu ",
                    "alertText2": " ÑÄÑÅÑàÑyÑê(ÑyÑy)"
                },
                "equals": {
                    "regex": "none",
                    "alertText": "* ÑPÑÄÑ|Ñë Ñ~Ñu ÑÉÑÄÑrÑÅÑpÑtÑpÑêÑÑ"
                },
                "creditCard": {
                    "regex": "none",
                    "alertText": "* ÑNÑuÑrÑuÑÇÑ~ÑçÑz Ñ~ÑÄÑ}ÑuÑÇ Ñ{ÑÇÑuÑtÑyÑÑÑ~ÑÄÑz Ñ{ÑpÑÇÑÑÑç"
                },
                "phone": {
                    // credit: jquery.h5validate.js / orefalo
                    "regex": /^([\+][0-9]{1,3}[ \.\-])?([\(]{1}[0-9]{2,6}[\)])?([0-9 \.\-\/]{3,20})((x|ext|extension)[ ]?[0-9]{1,4})?$/,
                    "alertText": "* ÑNÑuÑÅÑÇÑpÑrÑyÑ|ÑéÑ~ÑçÑz ÑÜÑÄÑÇÑ}ÑpÑÑ ÑÑÑuÑ|ÑuÑÜÑÄÑ~Ñp"
                },
                "email": {
                    // Shamelessly lifted from Scott Gonzalez via the Bassistance Validation plugin http://projects.scottsplayground.com/email_address_validation/
                    "regex": /^((([a-z]|\d|[!#\$%&'\*\+\-\/=\?\^_`{\|}~]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])+(\.([a-z]|\d|[!#\$%&'\*\+\-\/=\?\^_`{\|}~]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])+)*)|((\x22)((((\x20|\x09)*(\x0d\x0a))?(\x20|\x09)+)?(([\x01-\x08\x0b\x0c\x0e-\x1f\x7f]|\x21|[\x23-\x5b]|[\x5d-\x7e]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(\\([\x01-\x09\x0b\x0c\x0d-\x7f]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF]))))*(((\x20|\x09)*(\x0d\x0a))?(\x20|\x09)+)?(\x22)))@((([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])*([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])))\.)+(([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])*([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])))\.?$/i,
                    "alertText": "* ÑNÑuÑrÑuÑÇÑ~ÑçÑz ÑÜÑÄÑÇÑ}ÑpÑÑ email"
                },
                "integer": {
                    "regex": /^[\-\+]?\d+$/,
                    "alertText": "* ÑNÑu ÑàÑuÑ|ÑÄÑu ÑâÑyÑÉÑ|ÑÄ"
                },
                "number": {
                    // Number, including positive, negative, and floating decimal. credit: orefalo
                    "regex": /^[\-\+]?(([0-9]+)([\.,]([0-9]+))?|([\.,]([0-9]+))?)$/,
                    "alertText": "* ÑNÑuÑÅÑÇÑpÑrÑyÑ|ÑéÑ~ÑÄÑu ÑâÑyÑÉÑ|ÑÄ ÑÉ ÑÅÑ|ÑpÑrÑpÑêÑãÑuÑz ÑÑÑÄÑâÑ{ÑÄÑz"
                },
                "date": {
                    "regex": /^\d{4}[\/\-](0?[1-9]|1[012])[\/\-](0?[1-9]|[12][0-9]|3[01])$/,
                    "alertText": "* ÑNÑuÑÅÑÇÑpÑrÑyÑ|ÑéÑ~ÑpÑë ÑtÑpÑÑÑp (ÑtÑÄÑ|ÑwÑ~ÑÄ ÑqÑçÑÑÑé Ñr ÑDÑD.MM.ÑCÑCÑCÑC ÑÜÑÄÑÇÑ}ÑpÑÑÑu)"
                },
                "ipv4": {
                	"regex": /^((([01]?[0-9]{1,2})|(2[0-4][0-9])|(25[0-5]))[.]){3}(([0-1]?[0-9]{1,2})|(2[0-4][0-9])|(25[0-5]))$/,
                    "alertText": "* ÑNÑuÑÅÑÇÑpÑrÑyÑ|ÑéÑ~ÑçÑz IP-ÑpÑtÑÇÑuÑÉ"
                },
                "url": {
                    "regex": /^(https?|ftp):\/\/(((([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(%[\da-f]{2})|[!\$&'\(\)\*\+,;=]|:)*@)?(((\d|[1-9]\d|1\d\d|2[0-4]\d|25[0-5])\.(\d|[1-9]\d|1\d\d|2[0-4]\d|25[0-5])\.(\d|[1-9]\d|1\d\d|2[0-4]\d|25[0-5])\.(\d|[1-9]\d|1\d\d|2[0-4]\d|25[0-5]))|((([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])*([a-z]|\d|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])))\.)+(([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])*([a-z]|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])))\.?)(:\d*)?)(\/((([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(%[\da-f]{2})|[!\$&'\(\)\*\+,;=]|:|@)+(\/(([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(%[\da-f]{2})|[!\$&'\(\)\*\+,;=]|:|@)*)*)?)?(\?((([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(%[\da-f]{2})|[!\$&'\(\)\*\+,;=]|:|@)|[\uE000-\uF8FF]|\/|\?)*)?(\#((([a-z]|\d|-|\.|_|~|[\u00A0-\uD7FF\uF900-\uFDCF\uFDF0-\uFFEF])|(%[\da-f]{2})|[!\$&'\(\)\*\+,;=]|:|@)|\/|\?)*)?$/i,
                    "alertText": "* ÑNÑuÑÅÑÇÑpÑrÑyÑ|ÑéÑ~ÑçÑz URL"
                },
                "onlyNumberSp": {
                    "regex": /^[0-9\ ]+$/,
                    "alertText": "* ÑSÑÄÑ|ÑéÑ{ÑÄ ÑâÑyÑÉÑ|Ñp"
                },
                "onlyLetterSp": {
                    "regex": /^[a-zA-Z\u0400-\u04FF\ \']+$/,
                    "alertText": "* ÑSÑÄÑ|ÑéÑ{ÑÄ ÑqÑÖÑ{ÑrÑç"
                },
                "onlyLetterNumber": {
                    "regex": /^[0-9a-zA-Z\u0400-\u04FF]+$/,
                    "alertText": "* ÑHÑpÑÅÑÇÑuÑãÑuÑ~Ñç ÑÉÑÅÑuÑàÑyÑpÑ|ÑéÑ~ÑçÑu ÑÉÑyÑ}ÑrÑÄÑ|Ñç"
                },
                // --- CUSTOM RULES -- Those are specific to the demos, they can be removed or changed to your likings
                "ajaxUserCall": {
                    "url": "ajaxValidateFieldUser",
                    // you may want to pass extra data on the ajax call
                    "extraData": "name=eric",
                    "alertText": "* Ñ^ÑÑÑÄÑÑ ÑÅÑÄÑ|ÑéÑxÑÄÑrÑpÑÑÑuÑ|Ñé ÑÖÑwÑu ÑxÑpÑ~ÑëÑÑ",
                    "alertTextLoad": "* ÑPÑÇÑÄÑrÑuÑÇÑ{Ñp, ÑÅÑÄÑtÑÄÑwÑtÑyÑÑÑu..."
                },
                "ajaxNameCall": {
                    // remote json service location
                    "url": "ajaxValidateFieldName",
                    // error
                    "alertText": "* Ñ^ÑÑÑÄ ÑyÑ}Ñë ÑÖÑwÑu ÑxÑpÑ~ÑëÑÑÑÄ",
                    // if you provide an "alertTextOk", it will show as a green prompt when the field validates
                    "alertTextOk": "* Ñ^ÑÑÑÄ ÑyÑ}Ñë ÑtÑÄÑÉÑÑÑÖÑÅÑ~ÑÄ",
                    // speaks by itself
                    "alertTextLoad": "* ÑPÑÇÑÄÑrÑuÑÇÑ{Ñp, ÑÅÑÄÑtÑÄÑwÑtÑyÑÑÑu..."
                },
                "validate2fields": {
                    "alertText": "* ÑPÑÄÑwÑpÑ|ÑÖÑzÑÉÑÑÑp, ÑrÑrÑuÑtÑyÑÑÑu HELLO"
                }
            };
            
        }
    };
    $.validationEngineLanguage.newLang();
})(jQuery);

