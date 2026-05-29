<?php
//sp mode 決済サーバ以外のアドレスからのアクセスを除外します。

//spモード コンテンツ決済 ドコモ側サーバIPアドレス
//202. 212. 4. 172


function chk_docomo_ipadress () {

	$ChkipAddressErr=0;

	// IPアドレスを取得して変数にセットする
	$ChkipAddress = $_SERVER["REMOTE_ADDR"];


	if ($ChkipAddress == "202.212.4.172"){
	//OK

	}else{
	//エラー
		$ChkipAddressErr = 1;
	}

	return $ChkipAddressErr;
}




?>