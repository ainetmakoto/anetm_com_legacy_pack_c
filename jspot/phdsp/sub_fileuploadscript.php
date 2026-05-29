<?php

?>
<script>

	//20180129
	//var oldfileid = '';
	var nowfileid = '';
	//20180129
	//var strCentrID = '<?PHP echo $Center_khn_ID ?>';
	//var strOfficeID = '<?PHP echo $Office_khn_ID ?>';
	//var strHotelID = '<?PHP echo $jspot_khn_id ?>';
	//var strMaindir = '<?PHP echo $Center_khn_ID ?>_<?PHP echo $Office_khn_ID ?>';
	//var strSubdir = '<?PHP echo $jspot_khn_id ?>';
	var sbflg=0;


	function _(el){
		return document.getElementById(el);
	}

	function uploadFile(fileid,fname){
		if(sbflg > 0) { return; }

		sbflg=1;
		//20180129
		nowfileid = fileid;
		//var file = _("file").files[0];
		var file = _("file_"+fileid).files[0];
		//20180129
		//alert('nowfileid='+nowfileid);
		document.getElementById("photoptogress_"+nowfileid).style.visibility = 'visible';

		// alert(file.name+" | "+file.size+" | "+file.type);
		var formdata = new FormData();
		var weeks = new Array('日','月','火','水','木','金','土');
		var now = new Date();
		var year = now.getYear(); // 年
		var month = now.getMonth() + 1; // 月
		var day = now.getDate(); // 日
		var week = weeks[ now.getDay() ]; // 曜日
		var hour = now.getHours(); // 時
		var min = now.getMinutes(); // 分
		var sec = now.getSeconds(); // 秒
		if(year < 2000) { year += 1900; }
		if(month < 10) { month = "0" + month; }
		if(day < 10) { day = "0" + day; }
		if(hour < 10) { hour = "0" + hour; }
		if(min < 10) { min = "0" + min; }
		if(sec < 10) { sec = "0" + sec; }
		var rand_ang = Math.floor( Math.random() * 65536 +10000  ); 
		sendtfdname=""+year+month+day+hour+min+sec+rand_ang;
		//sendkakutyosi=file.name;
		//sendkakutyosi='image.png';
		//sendthcan = thsendcan_canvas.toDataURL();
		//sendthcanimg = JavadataURLtoBlob(sendthcan);


		//formdata.append("CAMERAIMG", file); //生写真

		
		//formdata.append("CS", _("cs").value);
		//formdata.append("FL", _("fl").value);
		//formdata.append("NM", _("nm").value);
		//formdata.append("TX", _("tx").value);
		//formdata.append("TFDNAME", sendtfdname);
		////formdata.append("KAKUTYOSI", sendkakutyosi);
		////formdata.append("THCANIMG", sendthcan);

		formdata.append("CAMERAIMG", file); //生写真
		formdata.append("CS", _("cs").value);
		formdata.append("OF", _("of").value);
		formdata.append("HI", _("hi").value);
		formdata.append("MAINDIR", _("md").value);
		formdata.append("SUBDIR", _("sd").value);
		//formdata.append("FNAME", _("fname").value);
		formdata.append("FNAME", fname);
		//formdata.append("TX", _("tx").value);
		//formdata.append("TFDNAME", sendtfdname);
		//formdata.append("KAKUTYOSI", sendkakutyosi);
		//formdata.append("THCANIMG", sendthcan);

		var ajax = new XMLHttpRequest();
		ajax.upload.addEventListener("progress", progressHandler, false);
		ajax.addEventListener("load", completeHandler, false);
		ajax.addEventListener("error", errorHandler, false);
		ajax.addEventListener("abort", abortHandler, false);
		ajax.open("POST", "upimg.php");
		ajax.send(formdata);


	}
	//uploadFile() end



	function progressHandler(event){
		var percent = (event.loaded / event.total) * 100;
		//20180129
		//_("progressBar").value = Math.round(percent);
		_("progressBar_"+nowfileid).value = Math.round(percent);
		//20180129
	}

	function completeHandler(event){
		sbflg=0;
		//alert('nowfileid='+nowfileid);
		//20180129
		//_("progressBar").value = 0;
		//setTimeout('ImageAddTimer()',500);
		//document.getElementById("photoptogress").style.visibility = 'hidden';
		_("progressBar_"+nowfileid).value = 0;
		document.getElementById("photoptogress_"+nowfileid).style.visibility = 'hidden';
		document.getElementById("upload_"+nowfileid).value = '1';
		//20180129
	}

	function errorHandler(event){
		sbflg=0;
		//20180129
		//document.getElementById("photoptogress").style.visibility = 'hidden';
		document.getElementById("photoptogress_"+nowfileid).style.visibility = 'hidden';
		document.getElementById("upload_"+nowfileid).value = '';
	}

	function abortHandler(event){
		sbflg=0;
		//20180129
		//document.getElementById("photoptogress").style.visibility = 'hidden';
		document.getElementById("photoptogress_"+nowfileid).style.visibility = 'hidden';
		document.getElementById("upload_"+nowfileid).value = '';
	}


</script>

	<script>
		$(document).ready(function() {
			var mycan_canvas='';
			var mycan_canvasctx='';
			//$('#file').change(function(e) {
			$('.upimg').change(function(e) {
				var file = e.target.files[0];
				//var $input = $(this);

				//$owdiv  = $input.closest('.imgset'); //20180129

				var OwDivImgtagid = e.target.name;
				//alert(OwDivImgtagid);

				if (!file.name.match(/\.(png|jpg|jpeg|gif)$/i)) return;

				var img = new Image();
				var reader = new FileReader();

				var maxWidth = 210;
				var maxHeight = 280;

				reader.onload = function(e) {
					var data = e.target.result;
					if (file.type == ""){
						data = "data:image/" + file.name.split('.').slice(-1)[0] + ";base64," + e.target.result.split(',')[1];
					}

					img.onload = function() {

						var iw = img.naturalWidth, ih = img.naturalHeight;
						var width = iw, height = ih;

						var orientation;

						// JPEGの場合には、EXIFからOrientation（回転）情報を取得
						if (data.split(',')[0].match('jpeg')) {
							orientation = getOrientation(data);
						}
						if (data.split(',')[0].match('jpg')) {
							orientation = getOrientation(data);
						}
						// JPEG以外や、JPEGでもEXIFが無い場合などには、標準の値に設定
						orientation = orientation || 1;

						orgin_width = iw;
						orgin_height = ih;
						orgin_width_org = iw;
						orgin_height_org = ih;
						// ９０度回転など、縦横が入れ替わる場合には事前に最大幅、高さを入れ替えておく
						if (orientation > 4) {
							var tmpMaxWidth = maxWidth;
							maxWidth = maxHeight;
							maxHeight = tmpMaxWidth;
							orgin_width = ih;
							orgin_height = iw;
						}

						if(width > maxWidth || height > maxHeight) {
							ratio = height/maxHeight;
							width = Math.floor(img.width/ratio);
							height = Math.floor(img.height/ratio);
						}


						var canvas = $('<canvas>');
						var ctx = canvas[0].getContext('2d');
						ctx.save();

						// EXIFのOrientation情報からCanvasを回転させておく
						transformCoordinate(canvas, width, height, orientation);

						// iPhoneのサブサンプリング問題の回避
						// see http://d.hatena.ne.jp/shinichitomita/20120927/1348726674
						var subsampled = detectSubsampling(img);
						if (subsampled) {
							iw /= 2;
							ih /= 2;
						}
						var d = 1024; // size of tiling canvas
						var tmpCanvas = $('<canvas>');
						tmpCanvas[0].width = tmpCanvas[0].height = d;
						var tmpCtx = tmpCanvas[0].getContext('2d');
						var vertSquashRatio = detectVerticalSquash(img, iw, ih);
						var dw = Math.ceil(d * width / iw);
						var dh = Math.ceil(d * height / ih / vertSquashRatio);
						var sy = 0;
						var dy = 0;
						while (sy < ih) {
							var sx = 0;
							var dx = 0;
							while (sx < iw) {
							tmpCtx.clearRect(0, 0, d, d);
							tmpCtx.drawImage(img, -sx, -sy);
							ctx.drawImage(tmpCanvas[0], 0, 0, d, d, dx, dy, dw, dh);
							sx += d;
							dx += dw;
						}
						sy += d;
						dy += dh;
					}
					//img.onload = function() end



					ctx.restore();
					tmpCanvas = tmpCtx = null;

					// プレビューするために<img>用のDataURLを作成
					// (スマホなどの狭小画面でも画像の全体図が見れるように、解像度を保ったたま縮小表示したいので)
					var displaySrc = ctx.canvas.toDataURL('image/jpeg', .9);
					//document.getElementById("bg").innerHTML = "<img src='" + displaySrc + "' name='photoimg' id='bgimg' border='1' width='100'  style='visibility:visible'>";
					//document.getElementById($OwDivImgtagid).innerHTML = "<img src='" + displaySrc + "' name='photoimg' id='bgimg' border='1' width='100'  style='visibility:visible'>";
					thumb	= "<img src='" + displaySrc + "' name='photoimg' id='bgimg' border='1' width='100'  style='visibility:visible'>";
					//$OwDivImgtagid.append(thumb);
					document.getElementById("bg_"+OwDivImgtagid).innerHTML = "<img src='" + displaySrc + "' name='photoimg' id='bgimg' border='1' width='100'  style='visibility:visible'>";

					textid = OwDivImgtagid.substr(2);
					document.getElementById(textid).value=file.name;

					uploadFile(OwDivImgtagid , file.name);

				}
				// reader.onload = function(e) end
			img.src = data;
		}
		// $(document).ready(function()  end



		reader.readAsDataURL(file);
		});

		// JPEGのEXIFからOrientationのみを取得する
		function getOrientation(imgDataURL){
			var byteString = atob(imgDataURL.split(',')[1]);
			var orientaion = byteStringToOrientation(byteString);
			return orientaion;

			function byteStringToOrientation(img){
				var head = 0;
				var orientation;
				while (1){
					if (img.charCodeAt(head) == 255 & img.charCodeAt(head + 1) == 218) {break;}
					if (img.charCodeAt(head) == 255 & img.charCodeAt(head + 1) == 216) {
						head += 2;
					}
					else {
						var length = img.charCodeAt(head + 2) * 256 + img.charCodeAt(head + 3);
						var endPoint = head + length + 2;

						if (img.charCodeAt(head) == 255 & img.charCodeAt(head + 1) == 225) {
							var segment = img.slice(head, endPoint);
							var bigEndian = segment.charCodeAt(10) == 77;
							if (bigEndian) {
								var count = segment.charCodeAt(18) * 256 + segment.charCodeAt(19);
							} else {
								var count = segment.charCodeAt(18) + segment.charCodeAt(19) * 256;
							}
							for (i=0;i<count;i++){
								var field = segment.slice(20 + 12 * i, 32 + 12 * i);
								if ((bigEndian && field.charCodeAt(1) == 18) || (!bigEndian && field.charCodeAt(0) == 18)) {
									orientation = bigEndian ? field.charCodeAt(9) : field.charCodeAt(8);
								}
							}
							break;
						}
						head = endPoint;
					}
					if (head > img.length){break;}
					}
				return orientation;

			}
		}

		// iPhoneのサブサンプリングを検出
		function detectSubsampling(img) {
			var iw = img.naturalWidth, ih = img.naturalHeight;
			if (iw * ih > 1024 * 1024) {
				var canvas = $('<canvas>');
				canvas[0].width = canvas[0].height = 1;
				var ctx = canvas[0].getContext('2d');
				ctx.drawImage(img, -iw + 1, 0);
				return ctx.getImageData(0, 0, 1, 1).data[3] === 0;
			} else {
				return false;
			}
		}

		// iPhoneの縦画像でひしゃげて表示される問題
		function detectVerticalSquash(img, iw, ih) {
			var canvas = $('<canvas>');
			canvas[0].width = 1;
			canvas[0].height = ih;
			var ctx = canvas[0].getContext('2d');
			ctx.drawImage(img, 0, 0);
			var data = ctx.getImageData(0, 0, 1, ih).data;
			var sy = 0;
			var ey = ih;
			var py = ih;
			while (py > sy) {
				var alpha = data[(py - 1) * 4 + 3];

				if (alpha === 0) {
					ey = py;
				} else {
					sy = py;
				}
				py = (ey + sy) >> 1;
			}

			var ratio = (py / ih);
			return (ratio===0)?1:ratio;
		}

		function transformCoordinate(canvas, width, height, orientation) {
			if (orientation > 4) {
				canvas[0].width = height;
				canvas[0].height = width;
			} else {
				canvas[0].width = width;
				canvas[0].height = height;
			}

			var ctx = canvas[0].getContext('2d');

			switch (orientation) {
				case 2:
					// horizontal flip
					ctx.translate(width, 0);
					ctx.scale(-1, 1);
					break;
				case 3:
					// 180 rotate left
					ctx.translate(width, height);
					ctx.rotate(Math.PI);
					break;
				case 4:
					// vertical flip
					ctx.translate(0, height);
					ctx.scale(1, -1);
					break;
				case 5:
					// vertical flip + 90 rotate right
					ctx.rotate(0.5 * Math.PI);
					ctx.scale(1, -1);
					break;
				case 6:
					// 90 rotate right
					ctx.rotate(0.5 * Math.PI);
					ctx.translate(0, -height);
					break;
				case 7:
					// horizontal flip + 90 rotate right
					ctx.rotate(0.5 * Math.PI);
					ctx.translate(width, -height);
					ctx.scale(-1, 1);
					break;
				case 8:
					// 90 rotate left
					ctx.rotate(-0.5 * Math.PI);
					ctx.translate(-width, 0);
					break;
				default:
					break;
			}
		}

		function dataURLtoArrayBuffer(data) {
			var byteString = atob(data.split(',')[1]);
			var ab = new ArrayBuffer(byteString.length);
			var ia = new Uint8Array(ab);

			for (var i = 0; i < byteString.length; i++) {
				ia[i] = byteString.charCodeAt(i);
			}
			return ab;   //20180129
		}

		function dataURLtoBlob(data) {
			var mimeString = data.split(',')[0].split(':')[1].split(';')[0];
			var ab = dataURLtoArrayBuffer(data);
			var bb = (window.BlobBuilder || window.WebKitBlobBuilder || window.MozBlobBuilder);
			if (bb) {
				bb = new (window.BlobBuilder || window.WebKitBlobBuilder || window.MozBlobBuilder)();
				bb.append(ab);
				return bb.getBlob(mimeString);
			} else {
				bb = new Blob([ab], {
					'type': (mimeString)
				});

				return bb;
			}
		}

		function detectVerticalSquash22(img) {
			var iw = img.naturalWidth, ih = img.naturalHeight;
			var canvas = document.createElement('canvas');
			canvas.width = 1;
			canvas.height = ih;
			var ctx = canvas.getContext('2d');
			ctx.drawImage(img, 0, 0);
			var data = ctx.getImageData(0, 0, 1, ih).data;
			// search image edge pixel position in case it is squashed vertically.
			var sy = 0;
			var ey = ih;
			var py = ih;
			while (py > sy) {
				var alpha = data[(py - 1) * 4 + 3];
				if (alpha === 0) {
					ey = py;
				} else {
					sy = py;
				}
				py = (ey + sy) >> 1;
			}
			var ratio = (py / ih);
			return (ratio===0)?1:ratio;
		}

		function drawImageIOSFix(ctx, img, sx, sy, sw, sh, dx, dy, dw, dh) {
			var vertSquashRatio = detectVerticalSquash22(img);
			if (sw > img.width) sw = img.width;
			if (sh > img.height) sh = img.height;
				ctx.drawImage(img, sx, sy, sw, sh, dx, dy, dw, dh / vertSquashRatio);
			}
		});
	</script>


	<script type="text/javascript">

		function JavadataURLtoArrayBuffer(data) {
			var byteString = atob(data.split(',')[1]);
			var ab = new ArrayBuffer(byteString.length);
			var ia = new Uint8Array(ab);

			for (var i = 0; i < byteString.length; i++) {
				ia[i] = byteString.charCodeAt(i);
				}
				return ab;   //20180129
			}

			function JavadataURLtoBlob(data) {
				var mimeString = data.split(',')[0].split(':')[1].split(';')[0];
				var ab = JavadataURLtoArrayBuffer(data);
				var bb = (window.BlobBuilder || window.WebKitBlobBuilder || window.MozBlobBuilder);

				if (bb) {
					bb = new (window.BlobBuilder || window.WebKitBlobBuilder || window.MozBlobBuilder)();
					bb.append(ab);
					return bb.getBlob(mimeString);
				} else {

					bb = new Blob([ab], {
						'type': (mimeString)
					});

					return bb;
				}
			}
		}  //20180129

	</script>
