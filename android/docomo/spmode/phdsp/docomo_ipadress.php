<?php
//sp mode 決済サーバ以外のアドレスからのアクセスを除外します。

//spモード コンテンツ決済 ドコモ側サーバIPアドレス
//202. 212. 4. 172


function chk_docomo_ipadress () {

	$ChkipAddressErr=0;

	// IPアドレスを取得して変数にセットする
	$ChkipAddress = $_SERVER["REMOTE_ADDR"];


//2016年1月15日 第2.3版 3.1 
//（仕様変更）ドコモのIPアドレスについて、「202.212.4.172」→ 「211.14.127.60」に変更。 

//	if ($ChkipAddress == "202.212.4.172"){
	if ($ChkipAddress == "211.14.127.60"){
	//OK

	}else{
	//エラー
		$ChkipAddressErr = 1;
	}

	return $ChkipAddressErr;
}




?>