<?php
//sc=anetm_to02
//エラー
// post http://www.anetm.com/android/docomo/docomo_m_anetm_to02.php?SC=anetm_to02&sTerkn=DatasTerkn&sSpcd=DatasSpcd&sSpoppr=DatasSpspp&sCdno=DatasCdno

	//一括したデータ記述
	$Fnam2="MB_apache_err".$Trkymd.".txt";

	$pointer2=fopen("$PCMOJPATH/tmp/$Fnam2", "a");
	flock($pointer2, LOCK_EX);
	fputs($pointer2, "$Trkymd $Trktim :$ipAddress $AppErrno"."\n");
	fflush($pointer2);
	fclose($pointer2);



?>
