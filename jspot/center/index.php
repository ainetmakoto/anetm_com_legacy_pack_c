<?PHP

//ホテル（本部画面）

	//日付と時刻の取得
	$Hizuke = date ("H:i:s Y/m/d w");

	$year = substr($Hizuke,9,4);
	$mon = substr($Hizuke,14,2);
	$mday = substr($Hizuke,17,2);
	$hour = substr($Hizuke,0,2);
	$min = substr($Hizuke,3,2);
	$sec = substr($Hizuke,6,2);
	$wday = substr($Hizuke,20,1);
	//GETリンクの語尾
	$linkdelimiter = $sec.$hour.$year.$mon.$mday.$min;

	header("Location:https://www.anetm.com/jspot/mmCenter.php?SC=dsp_centerhelplist&".$linkdelimiter);  

	exit();  
?>
