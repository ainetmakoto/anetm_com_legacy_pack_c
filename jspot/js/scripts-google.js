
function getLatLng(place) {

  var latlngstr = '';


  // ジオコーダのコンストラクタ
  var geocoder = new google.maps.Geocoder();

  // geocodeリクエストを実行。
  // 第１引数はGeocoderRequest。住所⇒緯度経度座標の変換時はaddressプロパティを入れればOK。
  // 第２引数はコールバック関数。
  geocoder.geocode({
    address: place
  }, function(results, status) {
    if (status == google.maps.GeocoderStatus.OK) {

      // 結果の表示範囲。結果が１つとは限らないので、LatLngBoundsで用意。
      var bounds = new google.maps.LatLngBounds();

      for (var i in results) {
        if (results[i].geometry) {

          // 緯度経度を取得
          //var latlng = results[i].geometry.location;

	  latlngstr = results[i].geometry.location;

//         alert("rtf:" + latlngstr);

	document.Form.Custgpslat.value = results[i].geometry.location.lat();
	document.Form.Custgpslon.value = results[i].geometry.location.lng();



	  break;

        }
      }


    } else if (status == google.maps.GeocoderStatus.ERROR) {
      alert("通信エラーが発生したため中断しました。");
    } else if (status == google.maps.GeocoderStatus.INVALID_REQUEST) {
      alert("リクエストに問題が発生しました。");
    } else if (status == google.maps.GeocoderStatus.OVER_QUERY_LIMIT) {
      alert("Googleの無料サービスの範囲を超えたアクセス数です。しばらく時間をおいてください。");
    } else if (status == google.maps.GeocoderStatus.REQUEST_DENIED) {
      alert("このページではジオコーダの利用が許可されていません。");
    } else if (status == google.maps.GeocoderStatus.UNKNOWN_ERROR) {
      alert("Googleサービスが一時利用できません。");
    } else if (status == google.maps.GeocoderStatus.ZERO_RESULTS) {
      alert("見つかりません");
    } else {
      alert("このブラウザからはアクセスできません。");
    }
  });

//  alert("rt:" + latlngstr);
}


function getlatlonadr()
{
	//var adr = document.Form.Custgpslat.value + " " + document.Form.Custgpslon.value;
	var adr = document.Form.Custgpsadr.value;
	if (adr){
		getLatLng(adr);
	}
}

