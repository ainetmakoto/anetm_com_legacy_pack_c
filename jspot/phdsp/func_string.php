<?PHP

//予約データ
function get_1030svstimekbn($svstimekbn){

	$svstimekbnnam = "";
	if ($svstimekbn === "10"){
		$svstimekbnnam = "休憩";
	}else if ($svstimekbn === "20"){
		$svstimekbnnam = "宿泊";
	}else{
		$svstimekbnnam = "";
	}

	return $svstimekbnnam;
}

//予約データ
function get_1020sts($sts){

	$stsnam = "";
	if ($sts === "10"){
		$stsnam = "受付確定";
	}else if ($sts === "15"){
		$stsnam = "お客様延長中";
	}else if ($sts === "17"){
		$stsnam = "お客様延長中２";
	}else if ($sts === "20"){
		$stsnam = "遅刻確認中";
	}else if ($sts === "22"){
		$stsnam = "遅刻確認中２";
	}else if ($sts === "30"){
		$stsnam = "手動キャンセル";
	}else if ($sts === "31"){
		$stsnam = "お客様キャンセル";
	}else if ($sts === "32"){
		$stsnam = "延長自動キャンセル";
	}else if ($sts === "33"){
		$stsnam = "延長なし自動キャンセル";
	}else if ($sts === "40"){
		$stsnam = "自動キャンセル";
	}else if ($sts === "50"){
		$stsnam = "チェックイン完了";
	}else if ($sts === "60"){
		$stsnam = "";
	}else if ($sts === "65"){
		$stsnam = "";
	}else{
		$stsnam = "";
	}

	return $stsnam;
}

/*
//通知データ
function get_9010sts($sts){

	$stsnam = "";
	if ($sts === "10"){
		$stsnam = "可否確認";
	}else if ($sts === "20"){
		$stsnam = "確定通知";
	}else if ($sts === "30"){
		$stsnam = "中止通知";
	}else if ($sts === "40"){
		$stsnam = "お知らせ";
	}else{
		$stsnam = "";
	}

	return $stsnam;
}

//通知データ詳細
function get_9010stsdtl($sts , $hp6010 , $myhp2){

	$stsnam = "";
	if ($hp6010 === $myhp2){
		$stsnam = "★確定★";
	}else{
		//$stsnam = "☆中止☆";
		$stsnam = "☆他の方で確定☆";

	}

	if ($sts === "10"){
		//"可否確認";
		$stsnam = "";
	}else if ($sts === "20"){
		//"確定通知";
	}else if ($sts === "30"){
		//"中止通知";
	}else if ($sts === "40"){
		//"お知らせ";
		$stsnam = "";
	}else{
		$stsnam = "";
	}

	return $stsnam;
}


//要介護レベル
function get_3011yokaigolv($yokaigolv){

	$yokaigolvnam = "";
	if ($yokaigolv === "100"){
		$yokaigolvnam = "";
	}else if ($yokaigolv === "101"){
		$yokaigolvnam = "要支援（１）";
	}else if ($yokaigolv === "102"){
		$yokaigolvnam = "要支援（２）";
	}else if ($yokaigolv === "201"){
		$yokaigolvnam = "要介護（１）";
	}else if ($yokaigolv === "202"){
		$yokaigolvnam = "要介護（２）";
	}else if ($yokaigolv === "203"){
		$yokaigolvnam = "要介護（３）";
	}else if ($yokaigolv === "204"){
		$yokaigolvnam = "要介護（４）";
	}else if ($yokaigolv === "205"){
		$yokaigolvnam = "要介護（５）";
	}else{
		$yokaigolvnam = "";
	}

	return $yokaigolvnam;
}


//予約データ
function get_2011sts($sts){

	$stsnam = "";
	if ($sts === "0"){
		$stsnam = "受付運用中";
	}else if ($sts === "10"){
		$stsnam = "受付運用中";
	}else if ($sts === "15"){
		$stsnam = "受付戻運用中";
	}else if ($sts === "20"){
		$stsnam = "募集通知";
	}else if ($sts === "30"){
		$stsnam = "中止";
	}else if ($sts === "31"){
		$stsnam = "受付中止";
	}else if ($sts === "32"){
		$stsnam = "募集中止";
	}else if ($sts === "33"){
		$stsnam = "未訪中止";
	}else if ($sts === "40"){
		$stsnam = "人選確定";
	}else if ($sts === "50"){
		$stsnam = "ギャラリー運用中";
	}else if ($sts === "51"){
		$stsnam = "ギャラリー戻運用中";
	}else if ($sts === "60"){
		$stsnam = "利用完了";
	}else if ($sts === "65"){
		$stsnam = "利用超過";
	}else{
		$stsnam = "";
	}

	return $stsnam;
}
*/

?>